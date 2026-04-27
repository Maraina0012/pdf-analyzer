from fastapi import APIRouter, UploadFile, File, HTTPException
from services.file_service import save_file, delete_file
from services.processing_service import process_pdf
from services.embedding_service import create_vector_store, retrieve_chunks
from services import llm_service
from services.llm_service import generate_answer

router=APIRouter()

@router.post("/analyze")
async def analyze_pdf(file: UploadFile = File(...), question:str=""):
    if not question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        #  Save file
        file_path = await save_file(file)

        #  Process PDF
        pages = process_pdf(file_path)

        #  Create embeddings
        vector_db = create_vector_store(pages)

        #  Retrieve context
        chunks = retrieve_chunks(vector_db, question)
        context = "\n".join(chunks)

        #  Generate answer
        answer = generate_answer(context, question)

        return {
            "question": question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        delete_file(file_path)
