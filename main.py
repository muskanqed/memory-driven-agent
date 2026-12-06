
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Access environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")
mem0_api_key = os.getenv("MEM0_API_KEY")

print("Environment setup successful!")

print("OpenAI API Key configured:", bool(openai_api_key))
print("Mem0 API Key configured:", bool(mem0_api_key))
