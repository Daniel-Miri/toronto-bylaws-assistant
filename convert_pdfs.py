from pathlib import Path
from pypdf import PdfReader


def convert_pdfs(src_dir: str = "raw_pdfs", out_dir: str = "documents") -> None:
    src = Path(src_dir)
    out = Path(out_dir)
    out.mkdir(exist_ok=True)

    pdfs = sorted(src.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"No PDF files found in {src.resolve()}")

    for pdf_path in pdfs:
        reader = PdfReader(pdf_path)
        pages = [page.extract_text() or "" for page in reader.pages]
        out_name = pdf_path.stem.lower().replace(" ", "-") + ".txt"
        out_path = out / out_name
        out_path.write_text("\n\n".join(pages), encoding="utf-8")
        print(f"Wrote {out_path} ({len(pages)} pages)")


if __name__ == "__main__":
    convert_pdfs()