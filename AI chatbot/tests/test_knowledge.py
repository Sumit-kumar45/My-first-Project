import unittest

from chatbot.knowledge import KnowledgeBase


class KnowledgeBaseTests(unittest.TestCase):
    def setUp(self):
        self.kb = KnowledgeBase("data/college_knowledge.json")

    def test_courses_query_finds_course_document(self):
        results = self.kb.search("what courses are available", limit=3)
        self.assertTrue(results)
        self.assertEqual(results[0]["id"], "undergraduate_courses")

    def test_unknown_query_returns_no_results(self):
        self.assertEqual(
            self.kb.search("spaceship engine maintenance", limit=3),
            [],
        )

    def test_fallback_handles_unknown(self):
        self.assertIn("couldn't find", self.kb.fallback_answer([]).lower())


if __name__ == "__main__":
    unittest.main()
