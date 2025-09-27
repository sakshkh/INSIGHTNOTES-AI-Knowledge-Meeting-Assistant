def load_env(file_path=".env"):
    """Load environment variables from a .env file."""
    from dotenv import load_dotenv
    import os

    load_dotenv(file_path)

def format_response(data, status=200):
    """Format the response for API output."""
    return {
        "status": status,
        "data": data
    }