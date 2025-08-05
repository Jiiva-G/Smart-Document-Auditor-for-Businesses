# main.py
import os
import streamlit as st
from pdf_utils import extract_text_from_pdf, extract_text_from_image_pdf
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from audit_engine import audit_document

# Helper function to create PDF
def create_audit_pdf(content, file_path):
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()
    elements = [Paragraph(content, styles["Normal"])]
    doc.build(elements)

# Default audit summary (used before audit runs)
sample_audit_summary = "Audit not yet performed. Upload and run audit first."
audit_result = ""

st.title("🕵️ Smart Document Auditor")

# Tabs for better layout
tab1, tab2 = st.tabs(["📄 Upload & Analyze", "📥 Download Report"])

# ---- Tab 1: Upload and Analyze ---- #
with tab1:
    uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

    if uploaded_file:
        st.info("🔍 Extracting text from PDF...")

        try:
            text = extract_text_from_pdf(uploaded_file)
            if len(text.strip()) < 50:
                text = extract_text_from_image_pdf(uploaded_file)
        except Exception as e:
            st.error(f"Failed to extract text from PDF: {str(e)}")
            st.stop()

        st.success("✅ Text extracted!")
        st.text_area("📄 Extracted Text", text, height=300)

        if st.button("🔎 Run Document Audit"):
            st.info("Running AI Audit...")
            audit_result = audit_document(text)
            sample_audit_summary = audit_result
            st.success("✅ Audit Completed!")
            st.write(audit_result)

# ---- Tab 2: Download Report ---- #
with tab2:
    st.markdown("### 📥 Export Audit Report")

    # Text version
    st.download_button(
        label="📄 Download .txt Report",
        data=sample_audit_summary,
        file_name="audit_report.txt",
        mime="text/plain"
    )

    # PDF version
    pdf_path = "audit_report.pdf"
    create_audit_pdf(sample_audit_summary, pdf_path)

    with open(pdf_path, "rb") as file:
        st.download_button(
            label="📄 Download .pdf Report",
            data=file.read(),
            file_name="audit_report.pdf",
            mime="application/pdf"
        )

    if os.path.exists(pdf_path):
        os.remove(pdf_path)