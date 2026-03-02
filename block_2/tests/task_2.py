import unittest

from block_2.task_2 import NumberFinder


class Tests(unittest.TestCase):

    def test_base(self):
        nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]

        res = NumberFinder.find(nums)
        self.assertEqual(7, res)
    def test_lost_last(self):
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        res = NumberFinder.find(nums)
        self.assertEqual(11, res)

    def test_lost_first(self):
        nums = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        res = NumberFinder.find(nums)
        self.assertEqual(1, res)

    def test_min_size_avg(self):
        nums = [1,3]
        res = NumberFinder.find(nums)
        self.assertEqual(2, res)
    def test_min_size_max(self):
        nums = [1, 2]
        res = NumberFinder.find(nums)
        self.assertEqual(3, res)
    def test_min_size_min(self):
        nums = [ 2, 3]
        res = NumberFinder.find(nums)
        self.assertEqual(1, res)
    def test_pair_lost_min(self):
        nums = [2]
        res = NumberFinder.find(nums)
        self.assertEqual(1, res)
    def test_pair_lost_max(self):
        nums = [1]
        res = NumberFinder.find(nums)
        self.assertEqual(2, res)
if __name__ == '__main__':
    unittest.main()