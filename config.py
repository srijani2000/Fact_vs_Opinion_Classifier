import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Get API key from environment variable or .env file
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # If no API key found, show helpful error message
    if not GEMINI_API_KEY:
        print("⚠️  WARNING: No Gemini API key found!")
        print("Please set your API key using one of these methods:")
        print("1. Environment variable: set GEMINI_API_KEY=your_key_here")
        print("2. Create .env file: Copy env_template.txt to .env and add your key")
        print("3. Direct assignment: Edit config.py and set GEMINI_API_KEY = 'your_key_here'")
        GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY_HERE'
    
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
