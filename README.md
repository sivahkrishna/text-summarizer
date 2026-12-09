# NLP Text & PDF Summarizer

A Python tool that condenses lengthy articles and PDF documents into concise summaries using **extractive Natural Language Processing**. It works from the command line or from a simple web app with a PDF upload button.

## Features
- **PDF input**: upload a PDF and extract its text automatically
- **TXT input**: summarize plain text articles
- Text cleaning and sentence splitting
- Stopword removal and word-frequency analysis
- Sentence scoring (word weight + position bonus)
- Adjustable summary length
- Streamlit web app with summary download
- CLI with an option to save the summary to a file
- Unit tests with pytest

## How It Works
1. **Extract**: read text from the PDF/TXT file (`pypdf`)
2. **Preprocess**: clean whitespace, split into sentences
3. **Tokenize**: lowercase and remove stopwords
4. **Frequency**: build normalised word weights
5. **Score**: average word weight per sentence + early-sentence bonus
6. **Select**: pick the top-N sentences and keep their original order

## Project Structure
```
text-summarizer/
├── summarizer.py            # core NLP logic (clean, tokenize, score, summarize)
├── pdf_reader.py            # PDF text extraction
├── main.py                  # CLI for .txt and .pdf files
├── app.py                   # Streamlit web app (PDF upload)
├── data/
│   └── sample_article.txt   # sample input
├── tests/
│   └── test_summarizer.py   # unit tests
├── requirements.txt
└── README.md
```

## Installation
```bash
git clone https://github.com/sivahkrishna/text-summarizer.git
cd text-summarizer
pip install -r requirements.txt
```

## Usage

### 1. Command line
```bash
# Default sample article
python main.py

# Summarize a PDF in 5 sentences
python main.py -f data/yourfile.pdf -n 5

# Save the summary to a file
python main.py -f data/yourfile.pdf -n 5 -o data/summary.txt
```

| Argument | Description | Default |
|----------|-------------|---------|
| `-f`, `--file` | Path to `.txt` or `.pdf` file | `data/sample_article.txt` |
| `-n`, `--sentences` | Number of sentences in the summary | `5` |
| `-o`, `--output` | Save summary to this file | none |

### 2. Web app (PDF upload)
```bash
streamlit run app.py
```
Open `http://localhost:8501`, upload a PDF, choose the summary length, and download the result.

## 📸 Demo
```
INPUT TEXT (preview)
Artificial intelligence is transforming the way people live and work...

SUMMARY
There are two main approaches to text summarization. Extractive summarization
selects the most important sentences directly from the source text.

Original: 223 words | Summary: 20 words | Reduced by 92%
```
*(Add your own screenshots of the terminal and web app here.)*

## Run Tests
```bash
pytest
```

## Limitations
- Scanned PDFs (images without a text layer) are not supported without OCR
- Extractive summaries reuse original sentences instead of writing new ones

## Future Improvements
- Abstractive summarization with Hugging Face transformers (BART / T5)
- OCR support for scanned PDFs (Tesseract)
- Summarize from a URL
- Multi-language support

## Tech Stack
Python · Regex · pypdf · Streamlit · pytest

## Author
**Sivakrishna**
GitHub: [@sivahkrishna](https://github.com/sivahkrishna)