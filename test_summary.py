
from studybuddy.loaders import load_webpage
from studybuddy.chains import summarise_chain
import time


print("Loading webpage...")

documents = load_webpage(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

text = "\n".join(
    doc.page_content for doc in documents
)

print("Generating Stuff summary...")

start = time.perf_counter()

summary = summarise_chain.invoke({
    "text": text[:8000]
})

end = time.perf_counter()

print("\n===== STUFF SUMMARY =====")
print(summary)

print(f"\nTime taken: {end - start:.2f} seconds")
