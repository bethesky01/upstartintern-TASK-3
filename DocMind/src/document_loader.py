import importlib

fitz = importlib.import_module("fitz")


def load_document(file_bytes: bytes, filename: str) -> list[dict]:
    """
    Extract text from a PDF or TXT file.

    Returns dictionaries containing source, page, and text.
    """
    if not isinstance(file_bytes, bytes):
        raise TypeError("file_bytes must be bytes.")

    filename = filename.strip()
    extension = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
    documents = []

    if extension == "pdf":
        try:
            pdf = fitz.open(stream=file_bytes, filetype="pdf")
        except Exception as error:
            raise ValueError(f"Could not read PDF {filename}: {error}") from error

        try:
            for page_number, page in enumerate(pdf, start=1):
                text = page.get_text("text").strip()
                if text:
                    documents.append({
                        "source": filename,
                        "page": page_number,
                        "text": text,
                    })
        finally:
            pdf.close()

    elif extension == "txt":
        text = file_bytes.decode("utf-8-sig", errors="replace").strip()
        if text:
            documents.append({
                "source": filename,
                "page": 1,
                "text": text,
            })

    else:
        raise ValueError(
            "Unsupported file format. Please upload PDF or TXT."
        )

    if not documents:
        raise ValueError(
            f"No readable text found in {filename}. "
            "The PDF may be scanned or empty."
        )

    return documents
