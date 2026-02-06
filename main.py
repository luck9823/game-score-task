"""
Game Score Tracker

Module for tracking and retrieving game scores at specific time offsets.
"""

from pprint import pprint
import random
import math

TIMESTAMPS_COUNT = 50000
PROBABILITY_SCORE_CHANGED = 0.0001
PROBABILITY_HOME_SCORE = 0.45
OFFSET_MAX_STEP = 3

INITIAL_STAMP = {
    "offset": 0,
    "score": {
        "home": 0,
        "away": 0
    }
}


def generate_stamp(previous_value):
    """Generate next game stamp based on previous value."""
    score_changed = random.random() > 1 - PROBABILITY_SCORE_CHANGED
    home_score_change = 1 if score_changed and random.random() > 1 - \
        PROBABILITY_HOME_SCORE else 0
    away_score_change = 1 if score_changed and not home_score_change else 0
    offset_change = math.floor(random.random() * OFFSET_MAX_STEP) + 1

    return {
        "offset": previous_value["offset"] + offset_change,
        "score": {
            "home": previous_value["score"]["home"] + home_score_change,
            "away": previous_value["score"]["away"] + away_score_change
        }
    }


def generate_game():
    """Generate complete game with all timestamps."""
    stamps = [INITIAL_STAMP, ]
    current_stamp = INITIAL_STAMP
    for _ in range(TIMESTAMPS_COUNT):
        current_stamp = generate_stamp(current_stamp)
        stamps.append(current_stamp)

    return stamps


def get_score(game_stamps, offset):
    """
    Get the game score at a specific time offset.
    
    Takes list of game's stamps and time offset for which returns 
    the scores for the home and away teams.
    
    Uses binary search for O(log n) time complexity.
    
    Args:
        game_stamps: List of dictionaries with 'offset' and 'score' keys.
        offset: Time offset to get the score for.
    
    Returns:
        Tuple (home_score, away_score) at the given offset.
        
    Note:
        For offsets between stamps, returns the score from the previous stamp.
        For offsets before game start, returns (0, 0).
    """
    # Handle empty list
    if not game_stamps:
        return 0, 0
    
    # Handle offset before game start
    if offset < 0:
        return 0, 0
    
    # Binary search for efficient lookup O(log n)
    left, right = 0, len(game_stamps) - 1
    result = game_stamps[0]
    
    while left <= right:
        mid = (left + right) // 2
        if game_stamps[mid]["offset"] <= offset:
            result = game_stamps[mid]
            left = mid + 1
        else:
            right = mid - 1
    
    return result["score"]["home"], result["score"]["away"]


if __name__ == "__main__":
    # Generate game and demonstrate usage
    game_stamps = generate_game()
    
    print("First 5 stamps:")
    pprint(game_stamps[:5])
    
    print("\nLast 5 stamps:")
    pprint(game_stamps[-5:])
    
    # Test get_score function
    print("\n--- Testing get_score ---")
    print(f"Score at offset 0: {get_score(game_stamps, 0)}")
    print(f"Score at offset 50: {get_score(game_stamps, 50)}")
    print(f"Score at offset 1000: {get_score(game_stamps, 1000)}")
