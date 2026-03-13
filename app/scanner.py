from pathlib import Path

SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}


def scan_documents(folder: str):
    base_path = Path(folder)

    if not base_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    files = []

    for path in base_path.rglob("*"):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            files.append(path)

    return sorted(files)