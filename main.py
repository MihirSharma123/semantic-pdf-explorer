print("STARTING PROGRAM...")
from pypdf import PdfReader
from transformers import pipeline

# Extract text from PDF
def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

# Split text into chunks
def split_text(text, chunk_size=300):
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    
    return chunks

# Load model
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Search function
def search_chunks(query, chunks, threshold=0.3):
    results = []
    
    for chunk in chunks:
        result = classifier(chunk, candidate_labels=[query])
        score = result["scores"][0]
        
        if score > threshold:
            results.append((chunk, score))
    
    return sorted(results, key=lambda x: x[1], reverse=True)
# Main
if __name__ == "__main__":
    pdf_path = "sample.pdf"
    
    print("Extracting text...")
    text = extract_text(pdf_path)
    
    print("Splitting text...")
    chunks = split_text(text)
    
    query = input("Enter your query: ")
    
    print("\nSearching...\n")
    results = search_chunks(query, chunks)
    
    if not results:
        print("No relevant results found.")
    else:
        for i, (chunk, score) in enumerate(results):
            print(f"\nResult {i+1} (Confidence: {score:.2f})")
            print("-" * 50)
            print(chunk[:500])