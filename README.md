# data_reconstruction_ai

This repository contains practical examples demonstrating how **AI techniques can be used to reconstruct and improve the quality of messy or unstructured enterprise data** before it is used in analytics, machine learning, or LLM-based applications.

In real-world systems, data often arrives in **inconsistent formats, noisy text, incomplete records, or fragmented schemas**. These issues can significantly degrade the performance of downstream systems such as **Retrieval-Augmented Generation (RAG), Genai app pipelines**.

The examples in this repository show how modern AI techniques—such as **embeddings and language models**—can help detect, reconstruct, and normalize such data.

---


## Examples in This Repository

This repository demonstrates several practical reconstruction scenarios.

### 1. Log Reconstruction

Convert messy or inconsistent logs into structured JSON that can be consumed by downstream systems or LLM pipelines.

### 2. Schema Reconstruction
Automatically map inconsistent field names from different systems to a unified schema using embeddings.

### 3. Semantic Data Quality Detection
Semantic Data Quality Detection

### 4. OCR Text Recovery
Repair corrupted or noisy text extracted from scanned documents.

### 5. Schema Discovery from Raw Logs
Automatically infer structured schema from heterogeneous logs produced by multiple systems.

## Technologies Used

This repository uses open-source tools commonly used in modern AI data pipelines:
- Python
- Sentence Transformers
- Hugging Face Transformers
- Scikit-learn
- NumPy
