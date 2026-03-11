from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

# historical clean data
baseline_docs = [
    "Customer payment completed successfully",
    "Invoice amount due within 30 days",
    "Total payment amount is 1200 dollars"
]

# new incoming data
new_docs = [
    "Custorner payrnent cornpleted",
    "Invoice arnount due within 30 days",
    "Random unrelated text about sports"
]

baseline_embeddings = model.encode(baseline_docs)
new_embeddings = model.encode(new_docs)

similarity = cosine_similarity(new_embeddings, baseline_embeddings)

for i, score in enumerate(similarity.max(axis=1)):
    print(new_docs[i], " -> similarity:", score)

    if score < 0.6:
        print("Potential data anomaly detected")