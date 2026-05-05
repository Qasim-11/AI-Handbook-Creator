import base64
import os
import markdown
from playwright.sync_api import sync_playwright
import re

def generate_flawless_pdf(markdown_text, output_filename):
    base_css = """
    @page {
        size: A4;
        margin: 0.6in 0.7in 0.7in 0.7in;
        @top-left { content: element(pageHeader); }
        @bottom-right { content: counter(page) " / " counter(pages); }
    }
    body { font-family: 'Lato', 'Stack Sans Text', sans-serif; color: #1a1a1a; margin: 30px 60px 40px; line-height: 1.6;}
    h1, h2, h3 { font-weight: 700; color: #000; }
    
    /* Inline code formatting */
    code {
        background-color: #f4f4f4;
        border-radius: 4px;
        padding: 2px 4px;
        font-family: Consolas, monospace;
    }

    /* Dark mode container for code blocks */
    .codehilite pre {
        background-color: #272822; /* Matches monokai */
        padding: 18px;
        border-radius: 8px;
        font-family: 'Fira Code', Consolas, monospace;
        font-size: 14px;
        white-space: pre-wrap; 
        word-wrap: break-word;
    }

    /* Clear the inline styling if the code is inside a block */
    .codehilite code {
        background-color: transparent;
        padding: 0;
    }

    /* Math Block Styles: Centered, dim yellow-like background */
    .math-block {
        display: block;
        text-align: center;
        background-color: #fffde7; /* Dim yellow */
        padding: 15px;
        margin: 20px 0;
        border-radius: 6px;
        border: 1px solid #fff59d;
    }

    /* Math Inline Styles: No breakline, aligned properly */
    .math-inline {
        display: inline-block;
        vertical-align: baseline;
    }
    
    /* Ensure MathML generated inside doesn't cause line breaks */
    .math-inline math {
        display: inline;
    }

    /* Mermaid diagram styling */
    .mermaid-block {
        display: block;
        text-align: center;
        margin: 20px 0;
    }
    .mermaid-block img {
        max-width: 100%;
        height: auto;
    }

    /* Table styles: internal separators */
    table {
        border-collapse: collapse;
        width: 100%;
        break-inside: avoid;
        page-break-inside: avoid;
    }
    th, td {
        border: 1px solid #605B51;
        padding: 8px 10px;
        text-align: left;
        vertical-align: top;
    }
    thead, tbody, tr {
        break-inside: avoid;
        page-break-inside: avoid;
    }

    /* Definition Styles: Dim blue background, bold, breakline block */
    .definition {
        display: block;
        background-color: #BFC9D1; /* Requested dim blue */
        padding: 15px 20px;
        margin: 20px 0;
        border-left: 5px solid #2196f3;
        border-radius: 0 6px 6px 0;
        font-size: 1.05em;
    }

    /* Step list styling for 01/02/03 sequences */
    .steps {
        list-style: none;
        padding-left: 0;
        margin: 10px 0 20px;
    }
    .steps li {
        margin: 6px 0;
        padding-left: 2.4em;
        position: relative;
    }
    .steps li .step-num {
        position: absolute;
        left: 0;
        font-weight: 700;
        color: #1a1a1a;
    }

    /* Keep sections together when possible */
    .section {
        break-inside: avoid;
        page-break-inside: avoid;
    }
    .section.long {
        break-inside: auto;
        page-break-inside: auto;
    }
    .subsection {
        break-inside: avoid;
        page-break-inside: avoid;
    }
    .subsection.long {
        break-inside: auto;
        page-break-inside: auto;
    }
    .section-head {
        break-inside: avoid;
        page-break-inside: avoid;
    }

    /* Running header with icon */
    .page-header {
        position: running(pageHeader);
        height: 56px;
    }
    .page-header img {
        width: 44px;
        height: auto;
        display: block;
    }
    """
    # 1. Keep your custom Definition block parser
    def render_definition(match):
        definition_body = match.group(1).strip()
        rendered = markdown.markdown(definition_body)
        if rendered.startswith('<p>') and rendered.endswith('</p>'):
            rendered = rendered[3:-4]
        return f'<div class="definition">Definition: {rendered}</div>'

    markdown_text = re.sub(
        r'^\*\*Definition:\*\*\s*(.+)$',
        render_definition,
        markdown_text,
        flags=re.MULTILINE
    )

    # 1.25 Render 01/02/03 step sequences as HTML lists (preserve inline markdown)
    def render_steps(match):
        block = match.group(0)
        lines = [line for line in block.splitlines() if line.strip()]
        items = []
        for line in lines:
            step_match = re.match(r'^(\d{2})\.\s+(.*)$', line)
            if not step_match:
                continue
            step_num = step_match.group(1)
            step_body = step_match.group(2).strip()
            rendered = markdown.markdown(step_body)
            if rendered.startswith('<p>') and rendered.endswith('</p>'):
                rendered = rendered[3:-4]
            items.append(f'<li><span class="step-num">{step_num}.</span> {rendered}</li>')
        return f'<ol class="steps">{"".join(items)}</ol>'

    markdown_text = re.sub(
        r'(?:^\d{2}\. .+(?:\n|$))+',
        render_steps,
        markdown_text,
        flags=re.MULTILINE
    )

    # 1.5 Auto-number subpoints inside major sections (e.g., 06 -> 6.1, 6.2)
    def normalize_subpoints(text):
        lines = text.splitlines()
        current_section = None
        for i, line in enumerate(lines):
            section_match = re.match(r'^(#+)\s+(\d{2})\.\s+(.*)$', line)
            if section_match and section_match.group(1) == '##':
                current_section = int(section_match.group(2))
                continue

            if current_section is None:
                continue

            sub_match = re.match(r'^(#+)\s+(\d{2})\.\s+(.*)$', line)
            if sub_match and sub_match.group(1) == '###':
                sub_num = int(sub_match.group(2))
                title = sub_match.group(3)
                lines[i] = f"### {current_section}.{sub_num}. {title}"

        return "\n".join(lines)

    markdown_text = normalize_subpoints(markdown_text)

    # 2. Standard Markdown conversion
    html_content = markdown.markdown(markdown_text, extensions=['tables', 'fenced_code'])

    # 2.5 Runtime script for section wrapping, code highlighting, and Mermaid rendering
    base_script = """
    // Wrap each H2 section to avoid random page breaks inside it.
    (function () {
        const pageHeightPx = 1122 - 192; // A4 @96dpi minus 1in top/bottom
        const bodyChildren = Array.from(document.body.children);
        let currentSection = null;
        let currentSubsection = null;
        let pendingH2 = null;
        let headingGroup = null;

        bodyChildren.forEach((node) => {
            if (node.tagName === 'H2') {
                currentSection = document.createElement('div');
                currentSection.className = 'section';
                node.parentNode.insertBefore(currentSection, node);
                pendingH2 = node;
                headingGroup = document.createElement('div');
                headingGroup.className = 'section-head';
                currentSection.appendChild(headingGroup);
                headingGroup.appendChild(node);
                currentSubsection = null;
            } else if (node.tagName === 'H3') {
                currentSubsection = document.createElement('div');
                currentSubsection.className = 'subsection';
                node.parentNode.insertBefore(currentSubsection, node);
                currentSubsection.appendChild(node);
                if (currentSection) {
                    currentSection.appendChild(currentSubsection);
                }
            } else if (currentSection && node.tagName !== 'SCRIPT') {
                if (pendingH2) {
                    headingGroup.appendChild(node);
                    pendingH2 = null;
                    return;
                }
                if (currentSubsection) {
                    currentSubsection.appendChild(node);
                } else {
                    currentSection.appendChild(node);
                }
            }
        });

        // If a section is taller than a page, allow it to break.
        document.querySelectorAll('.section').forEach((section) => {
            const height = section.getBoundingClientRect().height;
            if (height > pageHeightPx) {
                section.classList.add('long');
            }
        });

        // If a subsection is taller than a page, allow it to break.
        document.querySelectorAll('.subsection').forEach((section) => {
            const height = section.getBoundingClientRect().height;
            if (height > pageHeightPx) {
                section.classList.add('long');
            }
        });
    })();

    // 1. Colorize standard code blocks
    hljs.highlightAll();

    // 2. Convert markdown Mermaid blocks into divs so Mermaid can read them
    document.querySelectorAll('code.language-mermaid').forEach(el => {
        let div = document.createElement('div');
        div.className = 'mermaid';
        div.style.textAlign = 'center';
        div.style.margin = '20px 0';
        div.textContent = el.textContent;
        el.parentElement.replaceWith(div);
    });

    // 3. Draw the diagrams
    mermaid.initialize({ startOnLoad: true });
    """

    # 3. Build a real webpage string
    # We load MathJax (LaTeX), Highlight.js (Code), and Mermaid.js (Diagrams)
    icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
    with open(icon_path, "rb") as icon_file:
        icon_b64 = base64.b64encode(icon_file.read()).decode("ascii")
    icon_data_uri = f"data:image/png;base64,{icon_b64}"
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap" rel="stylesheet">
        
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/monokai.min.css">
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
        
        <script>
            MathJax = {{ tex: {{ inlineMath: [['$', '$']], displayMath: [['$$', '$$']] }} }};
        </script>
        <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
        
        <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>

        <style>
        {base_css}
        </style>
    </head>
    <body>
        <div class="page-header">
            <img src="{icon_data_uri}" alt="University icon">
        </div>
        {html_content}
        
        <script>
        {base_script}
        </script>
    </body>
    </html>
    """

    # 4. Have headless Chrome print it to PDF
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # 'networkidle' tells Chrome to wait until MathJax and Mermaid finish drawing!
        page.set_content(full_html, wait_until="networkidle")
        
        # Save perfect vector PDF
        page.pdf(path=output_filename, format="A4", print_background=True, margin={"top": "1in", "bottom": "1in"})
        browser.close()
    
    print(f"Done. Perfect vector PDF saved to {output_filename}")

# Usage:
with open('drafts/ch4.md', 'r', encoding='utf-8') as file:
    text = file.read()
generate_flawless_pdf(text, 'generated/ch4.pdf')