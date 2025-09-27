from fastapi import APIRouter
from transcription.faster_whisper import FasterWhisper
from summarization.bart_summarizer import BartSummarizer
from insights.document_insights import DocumentInsights
from embeddings.hf_embeddings import HFEmbeddings
from vector_db.vector_db_client import VectorDBClient

router = APIRouter()

transcriber = FasterWhisper()
summarizer = BartSummarizer()
insight_extractor = DocumentInsights()
embedding_generator = HFEmbeddings()
vector_db_client = VectorDBClient()

@router.post("/transcribe")
async def transcribe_audio(file: UploadFile):
    transcription = transcriber.transcribe_audio(file)
    return {"transcription": transcription}

@router.post("/summarize")
async def summarize_text(text: str):
    summary = summarizer.summarize_text(text)
    return {"summary": summary}

@router.post("/insights")
async def extract_insights(document: str):
    insights = insight_extractor.extract_insights(document)
    return {"insights": insights}

@router.post("/embeddings")
async def generate_embeddings(text: str):
    embeddings = embedding_generator.generate_embeddings(text)
    return {"embeddings": embeddings}

@router.post("/vector")
async def manage_vector(action: str, vector: list):
    if action == "insert":
        vector_db_client.insert_vector(vector)
        return {"message": "Vector inserted successfully"}
    elif action == "query":
        result = vector_db_client.query_vector(vector)
        return {"result": result}
    elif action == "delete":
        vector_db_client.delete_vector(vector)
        return {"message": "Vector deleted successfully"}
    else:
        return {"error": "Invalid action"}