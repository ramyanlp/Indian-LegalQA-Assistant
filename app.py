import streamlit as st

#st.set_page_config(page_title="Legal QA Assistant")

#st.title("Indian Legal QA Assistant")

#st.success("Streamlit is working!")

#st.write("Welcome! Ask your Indian legal questions here.")
import streamlit as st
import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer

st.set_page_config(page_title="Indian Legal QA Assistant")

st.title("Indian Legal QA Assistant")

# Load dataset
st.write("Loading legal dataset...")
legal_df = pd.read_pickle("legal_data.pkl")
st.success(f"Dataset loaded: {len(legal_df)} records")

# Load FAISS index
st.write("Loading FAISS index...")
index = faiss.read_index("legal_index.faiss")
st.success(f"Index loaded: {index.ntotal} questions")

# Load E5 model
st.write("Loading E5 model...")
embedding_model = SentenceTransformer("e5_legal_model")
st.success("E5 model loaded successfully!")

st.write("Your legal question retrieval system is ready.")

st.divider()

st.subheader("Ask a Legal Question")

user_query = st.text_input(
    "Enter your legal question:"
)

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
            results = legal_df.iloc[indices[0]].copy()
            results["similarity"] = scores[0]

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