 Semantic PDF Explorer

 Objective

This project is an AI-powered tool that lets users search inside a PDF using semantic understanding rather than just keyword matching.

---

     How It Works

1. **Text Extraction**

   * Extracts text from the PDF using `pypdf`.

2. **Chunking**

   * Splits the text into smaller chunks of 300 words each.

3. **Zero-Shot Classification**

   * Uses the Hugging Face model `facebook/bart-large-mnli`.
   * Compares each chunk with the user query.

4. **Filtering**

   * Displays chunks with a high relevance score.

---

## Tech Stack

* Python
* Hugging Face Transformers
* PyTorch
* PyPDF

---

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

---

## Example

**Input Query:**


machine learning


**Output:**


Result 1 (Confidence: 0.65)
--------------------------
Machine learning is a subset of AI...


---

## Features

* Semantic search instead of keyword-based
* Confidence scoring
* Works on any PDF

---

## Future Improvements

* Add Streamlit UI
* Use embeddings for faster search
* Highlight relevant text

---

## Author

Mihir Sharma