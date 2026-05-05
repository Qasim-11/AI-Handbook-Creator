import os

from PyPDF2 import PdfReader


def count_pdf_slides(slides_dir):
    if not os.path.isdir(slides_dir):
        raise FileNotFoundError(f"Directory not found: {slides_dir}")

    pdf_files = sorted(name for name in os.listdir(slides_dir) if name.lower().endswith(".pdf"))
    total_pages = 0
    per_file = []
    for name in pdf_files:
        path = os.path.join(slides_dir, name)
        reader = PdfReader(path)
        page_count = len(reader.pages)
        total_pages += page_count
        per_file.append((name, page_count))

    return total_pages, per_file


def main():
    slides_dir = os.path.join(os.path.dirname(__file__), "slides")
    total_pages, per_file = count_pdf_slides(slides_dir)

    print(f"Total slides in '{slides_dir}': {total_pages}")
    for name, page_count in per_file:
        print(f"- {name}: {page_count}")


if __name__ == "__main__":
    main()
