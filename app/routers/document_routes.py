from fastapi import APIRouter, UploadFile, File

router = APIRouter()

UPLOAD_FOLDER = "uploaded_docs"

@router.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    path = f"{UPLOAD_FOLDER}/{file.filename}"

    with open(path, "wb") as f:
        content = await file.read()
        f.write(content)

    return {
        "filename": file.filename
    }