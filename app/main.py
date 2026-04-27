import os
from fastapi import FastAPI
from dotenv import load_dotenv
from app.routers.pdf_router import router as pdf_router


load_dotenv()

app = FastAPI(title="PDF Analyzer")


app.include_router(pdf_router)


