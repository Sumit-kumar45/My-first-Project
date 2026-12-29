import json
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeBase:
    QUERY_EXPANSIONS = {
        "where": "location address campus situated located directions",
        "located": "location address campus where situated",
        "location": "address campus situated located directions",
        "address": "location campus directions reach",
        "facilities": "amenities infrastructure library laboratory labs classroom computer seminar sports",
        "facility": "amenities infrastructure library laboratory labs classroom computer seminar sports",
        "phone": "telephone contact number call",
        "telephone": "phone contact number call",
        "email": "contact mail enquiry",
        "fees": "fee structure tuition charges payment",
        "fee": "fees structure tuition charges payment",
        "bca": "Bachelor of Computer Application YCMOU",
        "admission": "eligibility apply entrance requirements prospectus",
    }

    def __init__(self, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self.documents = data.get("documents", [])
        corpus = [self._text(doc) for doc in self.documents]
        self.vectorizer = TfidfVectorizer(
            stop_words="english", ngram_range=(1, 2), sublinear_tf=True
        )
        self.matrix = (
            self.vectorizer.fit_transform(corpus)
            if corpus and any(text.strip() for text in corpus)
            else None
        )

    @staticmethod
    def _text(doc):
        return " ".join([
            doc.get("title", ""),
            doc.get("content", ""),
            *(str(item) for item in doc.get("keywords", [])),
        ])

    @classmethod
    def _expand_query(cls, query):
        words = re.findall(r"[a-zA-Z0-9&]+", query.lower())
        additions = [cls.QUERY_EXPANSIONS[w] for w in words if w in cls.QUERY_EXPANSIONS]
        return query + " " + " ".join(additions)

    def search(self, query, limit=6, threshold=0.055):
        if self.matrix is None or not isinstance(query, str) or not query.strip():
            return []
        vector = self.vectorizer.transform([self._expand_query(query)])
        scores = cosine_similarity(vector, self.matrix).ravel()
        ranked = sorted(enumerate(scores), key=lambda item: item[1], reverse=True)
        results = []
        for index, score in ranked:
            if score < threshold:
                continue
            result = dict(self.documents[index])
            result["score"] = float(score)
            results.append(result)
            if len(results) >= limit:
                break
        return results

    @staticmethod
    def fallback_answer(docs):
        if not docs:
            return ("I couldn't find verified information in my college "
                    "knowledge base. Please contact the college directly.")
        return docs[0]["content"]
