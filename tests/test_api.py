# Loyiha: DRF JWT Autentifikatsiya va Profil Boshqaruvi API
# Muallif: Dovilova Gulzoda Akrom qizi (1004-guruh, 10-sinf)
import unittest

SAMPLE_DATA = [
    {
        "title": "Frontend Developer Profil",
        "grade": 10
    },
    {
        "title": "Python Backend Profil",
        "grade": 10
    },
    {
        "title": "AI Engineer Profil",
        "grade": 10
    }
]

def filter_items(items, query=""):
    q = query.strip().lower()
    if not q:
        return items
    return [x for x in items if q in str(x.get("title", "")).lower()]

class TestStudentProfileAPI(unittest.TestCase):
    def test_sample_dataset_not_empty(self):
        self.assertGreaterEqual(len(SAMPLE_DATA), 3)

    def test_search_filter(self):
        first_word = SAMPLE_DATA[0]["title"].split()[0]
        res = filter_items(SAMPLE_DATA, first_word)
        self.assertGreaterEqual(len(res), 1)

    def test_empty_query_returns_all(self):
        self.assertEqual(len(filter_items(SAMPLE_DATA, "")), len(SAMPLE_DATA))

if __name__ == "__main__":
    unittest.main()
