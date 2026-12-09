import streamlit as st
from pdf_reader import extract_text_from_pdf
from summarizer import summarize, clean_text

st.set_page_config(page_title="PDF Summarizer", page_icon="📝")
st.title("📝 PDF Summarizer")
st.caption("Upload a PDF and get a concise NLP summary.")

uploaded = st.file_uploader("Upload a PDF", type="pdf")
n = st.slider("Summary length (sentences)", 1, 10, 5)

if uploaded:
    try:
        text = clean_text(extract_text_from_pdf(uploaded))
    except ValueError as e:
        st.error(str(e))
        st.stop()

    summary = summarize(text, n)
    original, short = len(text.split()), len(summary.split())

    st.subheader("Summary")
    st.success(summary)
    st.write(f"**{original}** words → **{short}** words ({100 - short * 100 // original}% shorter)")
    st.download_button("Download summary", summary, file_name="summary.txt")

    with st.expander("Show extracted text"):
        st.write(text)