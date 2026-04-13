from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.9,
    max_output_tokens=1000,   # ✅ correct param
    google_api_key=os.getenv("GOOGLE_API_KEY")  # ✅ safe way
)

result = model.invoke("What is the capital of India?")
print(result.content)