from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Retriever:
    def __init__(self, documents):
        self.documents = documents
        self.texts = [d["title"] + " " + d["text"] for d in documents]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.texts)

    def search(self, query: str, top_k: int = 3) -> list[str]:
        vector = self.vectorizer.transform([query])
        scores = cosine_similarity(vector, self.matrix).ravel()
        ranked = sorted(enumerate(scores), key=lambda x: (-x[1], x[0]))
        return [self.documents[i]["id"] for i, score in ranked[:top_k] if score > 0]
