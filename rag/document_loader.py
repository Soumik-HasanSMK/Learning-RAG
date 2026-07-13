from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


class DocumentLoader:

    def __init__(self, pdf_dir):
        self.pdf_dir = self._resolve_pdf_dir(pdf_dir)

    def _resolve_pdf_dir(self, pdf_dir):
        path = Path(pdf_dir)
        if path.is_absolute():
            return path.resolve()

        project_root = Path(__file__).resolve().parents[1]
        candidates = [
            Path.cwd() / path,
            project_root / path,
        ]

        for candidate in candidates:
            if candidate.exists():
                return candidate.resolve()

        return (project_root / path).resolve()

    def load_documents(self):
        documents = []

        pdf_files = list(self.pdf_dir.glob("*.pdf"))

        print(f"Total PDF files found: {len(pdf_files)}")

        for pdf in pdf_files:
            print(f"loading PDF ....: {pdf.name}")
            loader = PyPDFLoader(str(pdf))
            docs = loader.load()
            documents.extend(docs)

        print(f"total number of pages from all PDFs : {len(documents)}")
        return documents


if __name__ == "__main__":
    loader = DocumentLoader(pdf_dir="documents/pdfs")
    loader.load_documents()
