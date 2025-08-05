
# 🕵️ Smart Document Auditor

Smart Document Auditor is an AI-powered tool built for businesses to automatically review and audit documents such as **invoices**, **contracts**, and **policy documents**. It uses OCR and LLMs to extract and analyze text, identifying potential risks, missing clauses, data inconsistencies, or policy violations.


## 🚀 Features

- 📄 Upload any PDF (text or scanned image)
- 🔍 Extract text using `PDFMiner` and `Tesseract OCR`
- 🧠 Audit the document using OpenAI-powered LLMs
- ⚠️ Highlight potential risks and irregularities
- 📥 Download audit reports in **TXT** and **PDF** formats

---

## 🛠️ Tech Stack

| Layer          | Tools / Libraries                            |
|----------------|----------------------------------------------|
| 💬 LLM         | OpenAI GPT (via LangChain)                   |
| 🖼️ OCR         | Tesseract OCR                                |
| 📄 PDF Parsing | PDFMiner                                     |
| 🧠 AI Workflow | LangChain LLMChain + PromptTemplate          |
| 🌐 UI          | Streamlit                                    |
| 🔐 Secrets     | dotenv for API Key Management                |

---

## 📁 Project Structure

```

📦smart-document-auditor/
├── main.py                    # Streamlit App
├── audit\_engine.py           # LLM Prompt & Response Logic
├── pdf\_utils.py              # OCR + Text Extraction Logic
├── generate\_invoice.py       # Test PDF Generator
├── .env                      # Your OpenAI API Key (excluded from git)
├── requirements.txt
└── README.md

````

---

## ✅ How It Works

1. Upload any `.pdf` document via the UI.
2. Text is extracted using:
   - `PDFMiner` for text-based PDFs
   - `Tesseract OCR` for image-based PDFs
3. Text is passed to an OpenAI LLM through LangChain to:
   - Detect missing clauses
   - Flag mismatched data
   - Identify risk patterns
4. Results are displayed and exportable as `.txt` or `.pdf`.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/smart-document-auditor.git
cd smart-document-auditor
````

### 2. Install Requirements

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract

* **Windows**: Download installer from [https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)
* Add installation path (e.g., `E:\Tesseract-OCR`) to your system **Environment Variables** (`PATH`)

### 4. Add OpenAI API Key

Create a `.env` file:

```
OPENAI_API_KEY=your-api-key-here
```

---

## ▶️ Run the App

```bash
streamlit run main.py
```

---

## 📄 Sample Output

* **Risk Summary** (LLM Output)
* **Audit Report** (.txt / .pdf)
* **Extracted Clauses** (optional)

---

## ✨ Optional Enhancements

| Feature               | Tool / Component         |
| --------------------- | ------------------------ |
| Download Report       | `st.download_button()`   |
| Highlight Text Issues | `st.markdown()` + styles |
| Add Clause Templates  | JSON / YAML libraries    |
| Logging / Tracebacks  | LangChain Callbacks      |

---

## 📌 Use Cases

* Legal Tech (Contract Review)
* FinTech (Invoice Validation)
* Regulatory Compliance (Policy Audits)

---

## 🙌 Acknowledgements

* [LangChain](https://github.com/langchain-ai/langchain)
* [Streamlit](https://streamlit.io/)
* [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
* [OpenAI](https://platform.openai.com)

---

## 📬 Contact

> Created by [Your Name](https://www.linkedin.com/in/your-profile)
> For questions or collaboration opportunities, feel free to connect on LinkedIn.

---
