import tempfile
import os

async def save_file(file):
    if not file.filename.endswith(".pdf"):
        raise ValueError("Only PDF files allowed")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        return tmp.name


def delete_file(path):
    if os.path.exists(path):
        os.remove(path)