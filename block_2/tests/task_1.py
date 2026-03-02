import unittest

from block_2.task_1 import IsomorphicCalculator


class Tests(unittest.TestCase):

    def test_vectorize_base(self):
        s = 'title'
        res = IsomorphicCalculator.vectorize(s)
        expected_res = [0, 1, 0, 2, 3]
        self.assertEqual(expected_res, res)

    def test_isomorphic_base(self):
        s = 'paper'
        t = 'title'
        res = IsomorphicCalculator.is_isomorphic(s, t)
        self.assertTrue(res)

    def test_different_size(self):
        s = 'paper'
        t = 'rock'
        res = IsomorphicCalculator.is_isomorphic(s, t)
        self.assertFalse(res)

    def test_monoword(self):
        s = 'aaaaaa'
        t = 'uuuuuu'
        res = IsomorphicCalculator.is_isomorphic(s, t)
        self.assertTrue(res)

    def test_empty_words(self):
        s = ''
        t = ''
        res = IsomorphicCalculator.is_isomorphic(s, t)
        self.assertTrue(res)

    def test_isomorphic_start(self):
        s = 'paper'
        t = 'titlelalac'
        res = IsomorphicCalculator.is_isomorphic(s, t)
        self.assertFalse(res)


if __name__ == '__main__':
    unittest.main()
