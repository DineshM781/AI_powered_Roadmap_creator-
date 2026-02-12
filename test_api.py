import google.generativeai as genai
import os

API_KEY = "API_KEY" 
genai.configure(api_key=API_KEY)

try:
    models = genai.list_models()
    print("✅ Successfully connected to Gemini API!")
    print("Available models:")
    for m in models:
        if "generateContent" in m.supported_generation_methods:
            print(f" - {m.name}")
except Exception as e:
    print(f"❌ Connection failed: {e}")