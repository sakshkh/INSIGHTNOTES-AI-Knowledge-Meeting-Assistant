# AI Assistant Project

This project is an AI assistant that combines meeting transcription, summarization, and document insights. It utilizes various advanced technologies and libraries to provide a seamless experience for users looking to extract valuable information from meetings and documents.

## Features

- **Meeting Transcription**: Utilizes the Faster-Whisper model to transcribe audio recordings into text.
- **Text Summarization**: Employs the Hugging Face BART model to summarize lengthy texts into concise summaries.
- **Document Insights**: Extracts meaningful insights from documents, helping users to quickly understand key points.
- **Data Embeddings**: Interfaces with Hugging Face embeddings to generate vector representations of text data.
- **Vector Database**: Manages interactions with a vector database for efficient storage and retrieval of embeddings.
- **Integration with LangChain**: Provides utilities for integrating various language processing tasks.
- **Google Gemini API**: Interfaces with the Google Gemini API for additional data processing capabilities.

## Project Structure

```
ai-assistant-project
├── src
│   ├── main.py                  # Entry point of the application
│   ├── transcription
│   │   └── faster_whisper.py    # Handles audio transcription
│   ├── summarization
│   │   └── bart_summarizer.py   # Utilizes BART for text summarization
│   ├── insights
│   │   └── document_insights.py  # Extracts insights from documents
│   ├── embeddings
│   │   └── hf_embeddings.py      # Interfaces with Hugging Face embeddings
│   ├── vector_db
│   │   └── vector_db_client.py    # Manages vector database interactions
│   ├── langchain
│   │   └── langchain_utils.py     # Utilities for LangChain integration
│   ├── gemini
│   │   └── gemini_api.py         # Interfaces with Google Gemini API
│   ├── api
│   │   └── routes.py             # Defines API routes
│   └── utils
│       └── helpers.py            # Utility functions
├── requirements.txt              # Project dependencies
├── README.md                     # Project documentation
└── .env                          # Environment variables
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ai-assistant-project
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up your environment variables in the `.env` file.

5. Run the application:
   ```
   python src/main.py
   ```

## Usage Examples

- To transcribe an audio file, send a POST request to the transcription endpoint.
- To summarize a document, send a POST request to the summarization endpoint.
- To extract insights from a document, send a POST request to the insights endpoint.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.