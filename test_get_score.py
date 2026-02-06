"""
Unit tests for get_score function.

Tests cover all possible use cases including edge cases.
"""

import unittest
from main import get_score


class TestGetScoreBasicFunctionality(unittest.TestCase):
    """Tests for basic functionality of get_score."""
    
    def setUp(self):
        """Set up test data for each test."""
        self.game_stamps = [
            {"offset": 0, "score": {"home": 0, "away": 0}},
            {"offset": 5, "score": {"home": 1, "away": 0}},
            {"offset": 10, "score": {"home": 1, "away": 1}},
            {"offset": 15, "score": {"home": 2, "away": 1}},
            {"offset": 20, "score": {"home": 2, "away": 2}},
        ]
    
    def test_exact_offset_returns_correct_score(self):
        """Test that exact offset match returns correct score."""
        home, away = get_score(self.game_stamps, 10)
        self.assertEqual((home, away), (1, 1))
    
    def test_exact_offset_at_game_start(self):
        """Test that offset 0 returns initial score."""
        home, away = get_score(self.game_stamps, 0)
        self.assertEqual((home, away), (0, 0))
    
    def test_exact_offset_at_last_stamp(self):
        """Test that last offset returns final score."""
        home, away = get_score(self.game_stamps, 20)
        self.assertEqual((home, away), (2, 2))


class TestGetScoreOffsetBetweenStamps(unittest.TestCase):
    """Tests for offsets that fall between stamps."""
    
    def setUp(self):
        """Set up test data for each test."""
        self.game_stamps = [
            {"offset": 0, "score": {"home": 0, "away": 0}},
            {"offset": 5, "score": {"home": 1, "away": 0}},
            {"offset": 10, "score": {"home": 1, "away": 1}},
            {"offset": 15, "score": {"home": 2, "away": 1}},
            {"offset": 20, "score": {"home": 2, "away": 2}},
        ]
    
    def test_offset_between_stamps_returns_previous_score(self):
        """Test that offset between stamps returns previous stamp score."""
        home, away = get_score(self.game_stamps, 12)
        self.assertEqual((home, away), (1, 1))
    
    def test_offset_just_after_stamp(self):
        """Test offset immediately after a stamp."""
        home, away = get_score(self.game_stamps, 6)
        self.assertEqual((home, away), (1, 0))
    
    def test_offset_just_before_stamp(self):
        """Test offset immediately before a stamp."""
        home, away = get_score(self.game_stamps, 9)
        self.assertEqual((home, away), (1, 0))


class TestGetScoreEdgeCases(unittest.TestCase):
    """Tests for edge cases and boundary conditions."""
    
    def setUp(self):
        """Set up test data for each test."""
        self.game_stamps = [
            {"offset": 0, "score": {"home": 0, "away": 0}},
            {"offset": 5, "score": {"home": 1, "away": 0}},
            {"offset": 10, "score": {"home": 1, "away": 1}},
            {"offset": 15, "score": {"home": 2, "away": 1}},
            {"offset": 20, "score": {"home": 2, "away": 2}},
        ]
    
    def test_negative_offset_returns_zero_score(self):
        """Test that negative offset returns (0, 0)."""
        home, away = get_score(self.game_stamps, -5)
        self.assertEqual((home, away), (0, 0))
    
    def test_offset_after_last_stamp_returns_final_score(self):
        """Test that offset after game end returns final score."""
        home, away = get_score(self.game_stamps, 100)
        self.assertEqual((home, away), (2, 2))
    
    def test_empty_game_stamps_returns_zero_score(self):
        """Test that empty list returns (0, 0)."""
        home, away = get_score([], 10)
        self.assertEqual((home, away), (0, 0))
    
    def test_single_stamp_exact_offset(self):
        """Test single stamp with exact offset."""
        stamps = [{"offset": 0, "score": {"home": 0, "away": 0}}]
        home, away = get_score(stamps, 0)
        self.assertEqual((home, away), (0, 0))
    
    def test_single_stamp_offset_after(self):
        """Test single stamp with offset after."""
        stamps = [{"offset": 0, "score": {"home": 0, "away": 0}}]
        home, away = get_score(stamps, 10)
        self.assertEqual((home, away), (0, 0))


class TestGetScoreReturnType(unittest.TestCase):
    """Tests for correct return type."""
    
    def setUp(self):
        """Set up test data for each test."""
        self.game_stamps = [
            {"offset": 0, "score": {"home": 0, "away": 0}},
            {"offset": 5, "score": {"home": 1, "away": 0}},
        ]
    
    def test_returns_tuple(self):
        """Test that function returns a tuple."""
        result = get_score(self.game_stamps, 5)
        self.assertIsInstance(result, tuple)
    
    def test_returns_two_values(self):
        """Test that function returns exactly two values."""
        result = get_score(self.game_stamps, 5)
        self.assertEqual(len(result), 2)
    
    def test_returns_integers(self):
        """Test that returned values are integers."""
        home, away = get_score(self.game_stamps, 5)
        self.assertIsInstance(home, int)
        self.assertIsInstance(away, int)


class TestGetScoreLargeDataset(unittest.TestCase):
    """Tests for performance with large datasets."""
    
    def test_large_dataset_first_offset(self):
        """Test first offset in large dataset."""
        stamps = [{"offset": i, "score": {"home": i // 10, "away": i // 15}} 
                  for i in range(10000)]
        home, away = get_score(stamps, 0)
        self.assertEqual((home, away), (0, 0))
    
    def test_large_dataset_middle_offset(self):
        """Test middle offset in large dataset."""
        stamps = [{"offset": i, "score": {"home": i // 10, "away": i // 15}} 
                  for i in range(10000)]
        home, away = get_score(stamps, 5000)
        self.assertEqual((home, away), (500, 333))
    
    def test_large_dataset_last_offset(self):
        """Test last offset in large dataset."""
        stamps = [{"offset": i, "score": {"home": i // 10, "away": i // 15}} 
                  for i in range(10000)]
        home, away = get_score(stamps, 9999)
        self.assertEqual((home, away), (999, 666))


if __name__ == '__main__':
    unittest.main(verbosity=2)
