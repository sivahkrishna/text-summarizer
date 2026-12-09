from summarizer import summarize, split_sentences


def test_summary_is_shorter():
    text = open("data/sample_article.txt", encoding="utf-8").read()
    assert len(summarize(text, 2)) < len(text)


def test_sentence_count():
    text = "This is one sentence here. This is another sentence here. And a third sentence here."
    assert len(split_sentences(text)) == 3
