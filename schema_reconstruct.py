from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


model = SentenceTransformer("all-MiniLM-L6-v2")

fields = ["customer_id", "custId", "id", "customerName", "name"]
canonical_fields = ["customer_id", "customer_name"]

# Create embeddings
emb_fields = model.encode(fields)
emb_canon = model.encode(canonical_fields)

# Compute similarity matrix
similarity = cosine_similarity(emb_fields, emb_canon)

print("Similarity Matrix:\n", similarity)
print("\nField Mapping:")

# Map each field to closest canonical field
for i, field in enumerate(fields):
    best_match_index = np.argmax(similarity[i])
    best_field = canonical_fields[best_match_index]
    score = similarity[i][best_match_index]

    print(f"{field}  -->  {best_field}  (score={score:.3f})")