import streamlit as st

import pdfplumber
import pandas as pd

from extractor import extract_claims
from verifier import verify_claim

st.set_page_config(
    page_title="Fact-Check Agent",
    layout="wide"
)


st.title("Cog Culture Assessment : Fact Check Agent")
st.subheader("Upload a PDF and verify factual claims using live web data")


uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)



def extract_pdf_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    return text


if uploaded_file:
    with st.spinner("Extracting PDF text..."):
        pdf_text = extract_pdf_text(uploaded_file)

    st.success("PDF processed successfully")

    with st.expander("Preview Extracted Text"):
        st.write(pdf_text[:3000])

    with st.spinner("Identifying claims..."):
        claims = extract_claims(pdf_text)

    st.write(f"### Claims Found: {len(claims)}")

    if not claims:
        st.warning("No factual claims detected")

    else:
        results = []

        progress_bar = st.progress(0)

        for idx, claim in enumerate(claims):
            result = verify_claim(claim)
            results.append(result)

            progress_bar.progress((idx + 1) / len(claims))

        df = pd.DataFrame(results)

        st.write("## Verification Results")

        st.dataframe(df, use_container_width=True)

        st.write("## Detailed Results")

        for result in results:
            st.markdown("---")

            st.write(f"### Claim")
            st.write(result['claim'])

            st.write(f"### Verdict")
            st.write(result['verdict'])

            st.write("### Sources")

            if result['sources']:
                for source in result['sources']:
                    st.write(source)
            else:
                st.write("No sources found")