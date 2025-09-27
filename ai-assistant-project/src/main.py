from transcription.faster_whisper import FasterWhisper
from summarization.bart_summarizer import BartSummarizer
from insights.document_insights import DocumentInsights
from embeddings.hf_embeddings import HFEmbeddings
from vector_db.vector_db_client import VectorDBClient
from langchain.langchain_utils import create_chain
from gemini.gemini_api import GeminiAPI
from api.routes import setup_routes
from utils.helpers import load_env

def main():
    # Load environment variables
    load_env()

    # Initialize components
    transcription_service = FasterWhisper()
    summarization_service = BartSummarizer()
    insights_service = DocumentInsights()
    embeddings_service = HFEmbeddings()
    vector_db_client = VectorDBClient()
    gemini_api = GeminiAPI()

    # Set up API routes
    app = setup_routes(transcription_service, summarization_service, insights_service, embeddings_service, vector_db_client, gemini_api)

    # Start the API server
    app.run(host='0.0.0.0', port=5000)

if __name__ == "__main__":
    main()