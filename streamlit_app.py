import os
import tempfile
import requests
import streamlit as st

API_URL = "http://api:8000"

st.set_page_config(
    page_title="Trupreneurs DocQA",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Trupreneurs DocQA")

if "job_id" not in st.session_state:
    st.session_state.job_id = None


st.subheader("Upload PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF",
    type=["pdf"]
)

if uploaded_file:

    if st.button("Process Document"):

        os.makedirs(
            "sample_docs",
            exist_ok=True
        )

        file_path = os.path.join(
            "sample_docs",
            uploaded_file.name
        )

        with open(
            file_path,
            "wb"
        ) as file:

            file.write(
                uploaded_file.getbuffer()
            )

        response = requests.post(
            f"{API_URL}/ingest",
            json={
                "file_path": file_path
            }
        )

        if response.status_code == 200:

            job_id = response.json()["job_id"]

            st.session_state.job_id = job_id

            st.success(
                f"Document queued.\nJob ID: {job_id}"
            )

        else:

            st.error(
                response.text
            )


if st.session_state.job_id:

    st.subheader("Processing Status")

    status_response = requests.get(
        f"{API_URL}/status/{st.session_state.job_id}"
    )

    if status_response.status_code == 200:

        status = status_response.json()["status"]

        st.info(
            f"Current Status: {status}"
        )

    st.divider()

    st.subheader("Ask Questions")

    question = st.text_input(
        "Question"
    )

    if st.button("Ask"):

        response = requests.post(
            f"{API_URL}/ask",
            json={
                "job_id": st.session_state.job_id,
                "question": question
            }
        )

        if response.status_code == 200:

            data = response.json()

            st.markdown(
                "### Answer"
            )

            st.write(
                data["answer"]
            )

            st.markdown(
                "### Sources"
            )

            for source in data["sources"]:

                with st.expander(
                    f"Page {source['page']}"
                ):

                    st.write(
                        source["text"]
                    )

        else:

            st.error(
                response.text
            )