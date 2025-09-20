import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys (set these in .env file)
    OPENAI_API_KEY = os.getenv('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')
    TAVILY_API_KEY = os.getenv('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')
    
    # Database
    DATABASE_PATH = 'reports.db'
    
    # Search settings
    MAX_SOURCES = 3
    MAX_CONTENT_LENGTH = 5000
    
    # LLM settings
    LLM_MODEL = 'gpt-3.5-turbo'
    MAX_TOKENS = 1000
