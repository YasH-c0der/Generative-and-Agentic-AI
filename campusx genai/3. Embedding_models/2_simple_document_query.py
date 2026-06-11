from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

doc = [
    "My name is Yash agarwal",
    "Yash's age is 22 years old",
    "Yash is a b tech student",
    "Yash likes to play games and sports"
]

query = "what does student like"

doc_vector = embeddings.embed_documents(doc)
query_vector = embeddings.embed_query(query)

index, score = sorted(list(enumerate(cosine_similarity([query_vector], doc_vector)[0])), key=lambda x:x[1])[-1]

print(doc[index])
print("similarity score: ", score)