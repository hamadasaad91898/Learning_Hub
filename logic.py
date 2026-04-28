import os
from openai import AzureOpenAI
from PyPDF2 import PdfReader
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),  
    api_version="2024-02-01",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def get_pdf_text(pdf_file):
    """قراءة وتحويل الـ PDF لنص"""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content: text += content
    return text

def azure_ai_call(prompt, text):
    """مناداة موديل Azure للدردشة والتلخيص والأسئلة"""
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
        messages=[
            {"role": "system", "content": "You are a helpful educational AI. Provide accurate info based on the provided text."},
            {"role": "user", "content": f"{prompt}\n\nContext:\n{text[:6000]}"}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content

def generate_smart_study_plan(text, language):
    """وظيفة بناء الخطة الدراسية حيث يحدد الـ AI المدة الزمنية"""
    prompt = f"""
    Analyze the text and create a comprehensive study plan.
    1. Determine the number of days needed (e.g., 2 days, 4 days) based on complexity.
    2. Outline daily topics and goals.
    3. End with one key advice for the student.
    Format clearly in Markdown. Language: {language}.
    """
    return azure_ai_call(prompt, text)