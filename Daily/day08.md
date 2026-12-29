cat > daily/day08.md <<'EOF'
# DAY 08 - Document Loading and Summarisation

**Date:** 28/12/2026

## What I Learned

Today I learned how to load different types of documents and summarise them using LangChain.

### 1. LangChain Documents
- A Document contains page_content and metadata.
- page_content stores the actual text.
- metadata stores information such as source and page number.

### 2. Document Loaders
- PyPDFLoader loads PDF files.
- TextLoader loads text files.
- WebBaseLoader loads webpage content.

### 3. Stuff Summarisation
- Combines document text into one prompt.
- The LLM generates a summary in one call.
- Best for smaller documents.

### 4. Map-Reduce Summarisation
- Splits large documents into smaller chunks.
- Summarises each chunk separately.
- Combines the smaller summaries into one final summary.
- Useful for longer documents.

## What I Built

- Created studybuddy/loaders.py.
- Added PDF, text and webpage loading.
- Added Stuff summarisation in studybuddy/chains.py.
- Implemented Map-Reduce summarisation.
- Integrated document summarisation into StudyBuddy.
- Created test_summary.py and test_map_reduce.py.

## Documents Used

- data/sample_notes.txt
- data/ML_Unit1_Exam_Prep.pdf
- Wikipedia Large Language Model webpage.

## Testing

- Successfully loaded 12 PDF pages.
- Successfully loaded the text file.
- Successfully loaded webpage content.
- Successfully generated a Stuff summary.
- Successfully generated a Map-Reduce summary using 15 chunks.

## Stuff vs Map-Reduce

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Processing | One prompt | Multiple chunks |
| Best for | Short documents | Long documents |
| API calls | Usually one | Multiple |
| Speed | Faster | Slower |
| Context handling | Limited by context window | Handles larger documents |

## Challenges

- Encountered Groq token-per-minute rate limits during repeated Map-Reduce testing.
- Learned that processing large documents requires careful API usage.
- Successfully generated the final summary on the first full run.

## Final Outcome

I learned how to load different document formats, extract their content and build AI-powered summarisation features.

StudyBuddy can now summarise study materials using Stuff and Map-Reduce methods.
EOF