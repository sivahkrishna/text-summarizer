"""CLI: summarize a .txt or .pdf file."""
import argparse
from summarizer import summarize, clean_text
from pdf_reader import extract_text_from_pdf


def load_text(path: str) -> str:
    if path.lower().endswith(".pdf"):
        return extract_text_from_pdf(path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="NLP Summarizer (TXT/PDF)")
    parser.add_argument("-f", "--file", default="data/sample_article.txt", help=".txt or .pdf path")
    parser.add_argument("-n", "--sentences", type=int, default=5, help="summary length")
    parser.add_argument("-o", "--output", help="save summary to this file")
    args = parser.parse_args()

    text = clean_text(load_text(args.file))
    summary = summarize(text, args.sentences)

    print("=" * 70, "\nINPUT TEXT (preview)\n" + "=" * 70)
    print(text[:1000] + ("..." if len(text) > 1000 else ""))
    print("\n" + "=" * 70, "\nSUMMARY\n" + "=" * 70)
    print(summary)

    original, short = len(text.split()), len(summary.split())
    print(f"\nOriginal: {original} words | Summary: {short} words | Reduced by {100 - short * 100 // original}%")

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(summary)
        print(f"Saved to {args.output}")


if __name__ == "__main__":
    main()