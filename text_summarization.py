import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist
from heapq import nlargest

# Download required data
nltk.download('punkt')
nltk.download('stopwords')


# -------- EXTRACTIVE SUMMARIZATION --------
def summarize(text, num_sentences=3):
    sentences = sent_tokenize(text)

    if len(sentences) <= num_sentences:
        return text

    stop_words = set(stopwords.words('english'))
    words = word_tokenize(text.lower())

    words = [w for w in words if w.isalnum() and w not in stop_words]
    freq = FreqDist(words)

    scores = {}
    for i, sentence in enumerate(sentences):
        sentence_words = word_tokenize(sentence.lower())
        sentence_words = [w for w in sentence_words if w.isalnum()]

        score = sum(freq[w] for w in sentence_words if w in freq)
        scores[i] = score

    top_sentences_index = sorted(nlargest(num_sentences, scores, key=scores.get))
    summary = [sentences[i] for i in top_sentences_index]

    return " ".join(summary)


# -------- MAIN FUNCTION --------
def main():
    print("\n=== TEXT SUMMARIZATION APP ===")

    text = input("\nEnter your text:\n")

    if not text.strip():
        print("No input provided.")
        return

    summary = summarize(text)

    print("\n=== SUMMARY ===")
    print(summary)


if __name__ == "__main__":
    main()