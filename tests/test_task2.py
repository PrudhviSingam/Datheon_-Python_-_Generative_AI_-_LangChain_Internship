import unittest
from task2_rag_assistant.logic import load, DEFAULT
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TestTask2RAG(unittest.TestCase):
    def test_default_knowledge_loads(self):
        docs = load(None)
        self.assertEqual(len(docs), 1)
        self.assertEqual(docs[0][0], DEFAULT.name)
        self.assertIn("Datheon Generative AI Internship", docs[0][1])

    def test_retrieval_similarity(self):
        docs = load(None)
        text = docs[0][1]
        chunks = [text[i:i+750] for i in range(0, len(text), 750)]
        self.assertTrue(len(chunks) >= 1)

        query = "Retrieval-augmented generation"
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = vectorizer.fit_transform(chunks + [query])
        scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).ravel()
        self.assertTrue(any(s > 0 for s in scores))


if __name__ == "__main__":
    unittest.main()
