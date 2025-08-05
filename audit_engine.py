# audit_engine.py
import os
from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Load environment variables from .env
load_dotenv()

# Now use the API key securely
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(openai_api_key=api_key, temperature=0)

template = """
You are a smart document auditor. Check this document and report:
- Missing clauses (e.g. payment terms, termination)
- Risky terms
- Any unusual data

Document:
{document_text}

Respond in this format:
- Risks:
- Missing Clauses:
- Observations:
"""

prompt = PromptTemplate(input_variables=["document_text"], template=template)
llm = ChatOpenAI(temperature=0.2)

def audit_document(text):
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(document_text=text)
