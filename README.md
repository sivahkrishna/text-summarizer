# NLP Text Summarizer

A Python tool that condenses lengthy articles into concise summaries using **extractive Natural Language Processing**.

## Features
- Cleans and splits text into sentences
- Removes stopwords and builds a word-frequency table
- Scores each sentence (frequency + position bonus)
- Returns the top-N sentences in original order
- CLI with custom input file and summary length
- Prints original text, summary, and % reduction

## How It Works
1. **Preprocess**: clean whitespace, split sentences
2. **Tokenize**: lowercase, remove stopwords
3. **Frequency**: normalised word weights
4. **Score**: average word weight per sentence + early-sentence bonus
5. **Select**: pick top-N sentences, keep original order

## Project Structure
```
text-summarizer/
├── summarizer.py      # core NLP logic
├── main.py            # CLI entry point
├── data/sample_article.txt
├── tests/test_summarizer.py
├── requirements.txt
└── README.md
```

## Usage
```bash
git clone https://github.com/sivahkrishna/text-summarizer.git
cd text-summarizer
python main.py                                  # runs on sample article
python main.py -f data/sample_article.txt -n 2  # 2-sentence summary
```

## Tests
```bash
pip install -r requirements.txt
pytest
```

## Future Improvements
- Abstractive summaries with Hugging Face transformers (BART/T5)
- Streamlit web interface
- URL and PDF input

## Author
**Sivakrishna** · [GitHub](https://github.com/sivahkrishna)
