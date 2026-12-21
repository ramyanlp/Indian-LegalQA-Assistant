Indian Legal Question Answering Assistant

An AI-powered legal question retrieval application built using **E5-small-v2, FAISS, Sentence Transformers, and Streamlit**. The system retrieves semantically similar questions from an Indian legal question-answering dataset and displays their corresponding answers and case information.

1. Project Overview

Finding relevant information from large legal datasets can be challenging because users may express the same legal question in different ways.

This project uses semantic search to identify questions with similar meanings rather than relying only on keyword matching.

Users can enter a legal question through a Streamlit interface. The application retrieves the five most similar questions from the dataset and displays their corresponding answers, case names, judgment dates, and similarity scores.

2. Objectives

- Develop a semantic search system for Indian legal questions.
- Generate text embeddings using a pre-trained Transformer model.
- Implement efficient similarity search using FAISS.
- Retrieve relevant legal question-answer pairs.
- Develop an interactive interface using Streamlit.
3. Technologies Used

| Component | Technology |
|---|---|
| Programming language | Python |
| Embedding model | E5-small-v2 |
| Model library | Sentence Transformers |
| Vector search | FAISS |
| Data processing | Pandas, NumPy |
| User interface | Streamlit |

4. Dataset

Dataset: IndicLegalQA Dataset

The dataset contains approximately 10,000 Indian legal question-answer records.

The records include:
- Case name
- Judgment date
- Legal question
- Answer
- Reference PDF identifier

After preprocessing and duplicate removal, 9,972 records were retained for the retrieval system.

Data usage: The dataset is used for research and development purposes. Please refer to the original dataset source and its licence for access and redistribution conditions.

The dataset files are not included in this repository.

5. System Architecture

The application follows a semantic retrieval pipeline.

1. Data preprocessing: Load and clean the legal question-answer dataset.
2. Embedding generation: Use E5-small-v2 to generate 384-dimensional embeddings for the dataset questions.
3. Vector indexing: Store the normalized embeddings in a FAISS IndexFlatIP index.
4. Query processing: Convert the user's question into an embedding using the E5 query prefix.
5. Similarity search: Retrieve the top five semantically similar questions using FAISS.
6. Result retrieval: Retrieve the corresponding answers and case information from the original dataset.
7. Presentation: Display the retrieved records through a Streamlit interface.

6. Project Structure

Indian_Legal_QA_Assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── legal_data.pkl
├── legal_index.faiss
└── e5_legal_model/


The dataset, FAISS index, and saved model are local project assets and should not be publicly redistributed without checking their applicable licences and permissions.

7. Installation and Setup

Step 1: Clone the repository

git clone <your-github-repository-url>
cd Indian_Legal_QA_Assistant

Step 2: Create a virtual environment

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Add the required project assets

Place the following files and model folder in the project directory:

- legal_data.pkl
- legal_index.faiss
- e5_legal_model/

Obtain the dataset and model assets from their permitted sources or recreate them using the project pipeline.

Step 5: Run the application

streamlit run app.py


Open the local URL displayed in the terminal, usually:


http://localhost:8501

8. Application Features

- User-friendly legal question input.
- Semantic question retrieval.
- Top-five similar question search.
- Display of corresponding legal answers.
- Case names and judgment dates.
- Similarity scores for retrieved records.

9. Limitations

- The application retrieves existing question-answer pairs; it does not generate new legal answers.
- The current retrieval corpus consists of QA records rather than the complete text of court judgments.
- Similarity scores indicate semantic similarity, not legal correctness or factual reliability.
- Retrieved answers should be checked against the original legal sources before being relied upon.
- The system is a prototype for information retrieval and is not a substitute for professional legal advice.

10. Future Enhancements

- Retrieval evaluation using Precision@K and Recall@K.
- Improved relevance ranking and retrieval quality.
- Integration of original court judgment documents.
- Retrieval-Augmented Generation (RAG) for context-grounded answer generation.
- Support for multilingual Indian legal queries.
- Improved user interface and deployment.

11. Author

Developed as a practical NLP project exploring Transformer-based semantic retrieval for Indian legal question answering.

---

Keywords: Natural Language Processing, Legal NLP, Transformers, E5, Sentence Embeddings, Semantic Search, FAISS, Information Retrieval, Indian Legal QA, Streamlit.