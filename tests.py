import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from main import analyze, save_scores, load_scores


class TestScores(unittest.TestCase):
    def test_normal(self):
        r = analyze([50, 80])
        self.assertEqual((r['average'], r['min'], r['max'], r['passed']),
                         (65, 50, 80, 2))

    def test_boundary(self):
        r = analyze([0])
        self.assertEqual((r['average'], r['min'], r['max'], r['passed']),
                         (0, 0, 0, 0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze([101])

    def test_empty(self):
        r = analyze([])
        self.assertEqual((r['average'], r['min'], r['max'], r['passed']),
                         (None, None, None, 0))

    def test_categories(self):
        self.assertEqual(list(analyze([0, 49, 50, 69, 70, 89, 90, 100])
                              ['categories'].values()), [2, 2, 2, 2])

    def test_file(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'scores.json'
            save_scores([50, 80], path)
            self.assertEqual(load_scores(path), [50, 80])
            with self.assertRaises(ValueError):
                save_scores([101], path)
            self.assertEqual(load_scores(path), [50, 80])


if __name__ == '__main__':
    unittest.main(verbosity=2)
