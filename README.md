# Learning Hub AI 🎓🤖

Learning Hub AI is an advanced academic ecosystem powered by Generative AI, designed to transform static PDF educational materials into interactive and engaging learning experiences. The platform allows students to "talk" to their textbooks, providing precise, source-verified answers grounded strictly in the provided curriculum.

---

## 🚀 Key Features

* Intelligent Text Extraction: Seamlessly parses and processes complex PDF documents using PyPDF2.
* Advanced AI Reasoning: Integrated with Azure OpenAI (GPT-4o) to provide high-context academic responses and insights.
* Interactive UI: A modern, user-friendly web interface built with Streamlit for a smooth student experience.
* Secure Credential Management: Utilizes python-dotenv for enterprise-grade security of API keys and endpoints.
* Zero-Hallucination Grounding: Ensures academic integrity by restricting AI responses to the context of the uploaded academic source.

---

## 🛠️ Tech Stack

This project is built using a modern AI development stack:
* Language: Python 3
* Frontend: Streamlit
* PDF Processing: PyPDF2
* AI Engine: Azure OpenAI Service (GPT-4o)
* Environment Management: Dotenv (Python-dotenv)

---

## 📂 Project Structure

Based on the development environment:
`text
├── app.py                # Main application entry point (Streamlit UI)
├── logic.py              # Core logic & Azure OpenAI integration
├── requirements.txt      # List of required Python dependencies
├── .env                  #  API keys and endpoints 
├── .gitignore            # Git instructions to ignore sensitive files
└── README.md             # Project documentation