from langchain_huggingface import HuggingFaceEmbeddings
embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents =[
    " New Delhi is the Captial of India",
    "Pm Modi is the Prime Minister of India",
    " India is the land of Sprituality"
]
vector=embedding.embed_documents(documents)
print(str(vector))