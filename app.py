import streamlit as st
import os
import pandas as pd
import faiss

from huggingface_hub import snapshot_download
from sentence_transformers import SentenceTransformer

#st.set_page_config(page_title="Legal QA Assistant")

#st.title("Indian Legal QA Assistant")

#st.success("Streamlit is working!")

#st.write("Welcome! Ask your Indian legal questions here.")
st.set_page_config(page_title="Indian Legal QA Assistant")

st.title("Indian Legal QA Assistant")

@st.cache_resource
def load_assets():

    asset_path = snapshot_download(
        repo_id="RamyaL/indian-legalqa-assets",
        repo_type="dataset",
        allow_patterns=[
            "e5_legal_model/**",
            "legal_data.pkl",
            "legal_index.faiss"
        ]
    )

    legal_df = pd.read_pickle(
        os.path.join(asset_path, "legal_data.pkl")
    )

    index = faiss.read_index(
        os.path.join(asset_path, "legal_index.faiss")
    )

    embedding_model = SentenceTransformer(
        os.path.join(asset_path, "e5_legal_model")
    )

    return legal_df, index, embedding_model


st.write("Loading legal QA resources...")

legal_df, index, embedding_model = load_assets()

st.success(f"Dataset loaded: {len(legal_df)} records")
st.success(f"FAISS index loaded: {index.ntotal} questions")
st.success("E5 model loaded successfully!")

st.write("Your legal question retrieval system is ready.")

st.divider()

st.subheader("Ask a Legal Question")

sample_questions = [
    "What are the legal grounds for filing an appeal?",
    "What is the procedure for obtaining bail?",
    "What are the rights of an accused person?",
    "What is the limitation period for filing a civil suit?",
    "What are the legal provisions relating to property disputes?",
    "What remedies are available in cases of breach of contract?",
    "What is the procedure for filing a writ petition?",
    "Enter my own question"
]

selected_question = st.selectbox(
    "Choose a sample legal question:",
    ["-- Select a question --"] + sample_questions
)

if selected_question == "Enter my own question":
    user_query = st.text_input(
        "Type your legal question:",
        placeholder="Enter your question here..."
    )
elif selected_question != "-- Select a question --":
    user_query = selected_question
else:
    user_query = ""

if st.button("Search"):
    if user_query.strip():

        query_embedding = embedding_model.encode(
            ["query: " + user_query],
            normalize_embeddings=True
        )

        scores, indices = index.search(query_embedding, 5)
        threshold = 0.80

        if scores[0][0] < threshold:
            st.warning("No sufficiently similar legal records found.")
        else:
            # Keep your existing results retrieval and display code here
            valid = indices[0] != -1

            results = legal_df.iloc[indices[0][valid]].copy()
            results["similarity"] = scores[0][valid]

            st.subheader("Retrieved Legal Records")

            for i, row in results.iterrows():
                st.markdown(f"### {row['case_name']}")
                st.write("**Question:**", row["question"])
                st.write("**Answer:**", row["answer"])
                st.write("**Judgment Date:**", row["judgment_date"])
                st.write("**Similarity:**", round(row["similarity"], 4))
                st.divider()

    else:
        st.warning("Please enter a legal question.")
