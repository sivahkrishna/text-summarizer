"""Command-line entry point: shows input text and its concise summary."""
import argparse
from summarizer import summarize, clean_text


def main():
    parser = argparse.ArgumentParser(description="NLP Article Summarizer")
    parser.add_argument("-f", "--file", default="data/sample_article.txt", help="path to article (.txt)")
    parser.add_argument("-n", "--sentences", type=int, default=3, help="summary length in sentences")
    args = parser.parse_args()

    with open(args.file, encoding="utf-8") as f:
        text = f.read()

    summary = summarize(text, args.sentences)
    original, short = len(clean_text(text).split()), len(summary.split())

    print("=" * 70, "\nINPUT TEXT\n" + "=" * 70)
    print(clean_text(text))
    print("\n" + "=" * 70, "\nSUMMARY\n" + "=" * 70)
    print(summary)
    print(f"\nOriginal: {original} words | Summary: {short} words | Reduced by {100 - short * 100 // original}%")


if __name__ == "__main__":
    main()
