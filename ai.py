import google.generativeai as genai

API_KEY = "AIzaSyDXOv9oorl2GPVhSnAkrU9v1RY3diLtYBw"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")


def ask_ai(prompt):
    try:
        return model.generate_content(prompt).text
    except:
        return "AI cevap veremedi"