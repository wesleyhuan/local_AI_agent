from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

file_path = "realistic_restaurant_reviews.csv"

df = pd.read_csv(file_path)
embedding = OllamaEmbeddings(model = "mxbai-embed-large")

db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)

if add_documents:
    documents = []
    ids = []

    for index, row in df.iterrows():
        document = Document(
            page_content=row['Title'] + " "  + row['Review'],
            metadata={"rating": row['Rating'], "date": row['Date']}
        )
        ids.append(str(index))
        documents.append(document)

vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embedding
)

if add_documents:
    vector_store.add_documents(documents=documents, ids=ids)

retriever = vector_store.as_retriever(
    search_type="similarity", 
    search_kwargs={"k": 5}
)