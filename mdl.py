import google.generativeai as genai
genai.configure(api_key="Gemini_api_key")
print([m.name for m in genai.list_models()])
