
from studybuddy.loaders import load_all
from studybuddy.chains import summarise_map_reduce
import time


print("Loading PDF...")

documents = load_all("data")

pdf_documents = [
    doc for doc in documents
    if doc.metadata.get("source", "").lower().endswith(".pdf")
]

if not pdf_documents:
    print("No PDF found in the data folder.")

else:
    text = "\n".join(
        doc.page_content for doc in pdf_documents
    )

    print(f"PDF pages loaded: {len(pdf_documents)}")
    print("Generating Map-Reduce summary...")

    start = time.perf_counter()

    summary = summarise_map_reduce(text)

    end = time.perf_counter()

    print("\n===== MAP-REDUCE SUMMARY =====")
    print(summary)

    print(f"\nTime taken: {end - start:.2f} seconds")
