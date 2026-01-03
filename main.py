from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(
    model="llama3.1",
    temperature=0.7
    )

template = """
You are a expert in answering questions about a restaurant

Here is the some relevant reviews : {reviews}
Based on the reviews, answer the following question : {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("----------------------------------------------------\n")
    question = input("Enter your question:(or 'exit' to quit): ")
    if question.lower() == 'exit':
        break
    retrieved_docs = retriever.invoke(question)
    response = chain.invoke({"reviews": retrieved_docs, "question": question})
    print("Response:", response)