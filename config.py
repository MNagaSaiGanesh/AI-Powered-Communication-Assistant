import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Email Configuration
    EMAIL_SERVER = os.getenv('EMAIL_SERVER', 'imap.gmail.com')
    EMAIL_PORT = int(os.getenv('EMAIL_PORT', 993))
    EMAIL_USERNAME = os.getenv('EMAIL_USERNAME', '')
    EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', '')
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    
    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///email_assistant.db')
    
    # Filter Keywords
    SUPPORT_KEYWORDS = ['support', 'query', 'request', 'help', 'urgent', 'critical', 'issue', 'problem']
    
    # Priority Keywords
    URGENT_KEYWORDS = ['urgent', 'critical', 'immediately', 'asap', 'emergency', 'down', 'blocked', 'cannot access']
    
    # Sentiment Analysis
    POSITIVE_WORDS = ['thank', 'great', 'excellent', 'good', 'happy', 'satisfied', 'pleased']
    NEGATIVE_WORDS = ['angry', 'frustrated', 'disappointed', 'terrible', 'awful', 'bad', 'hate', 'upset']
