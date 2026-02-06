# Game Score Tracker

A Python solution for tracking and retrieving game scores at specific time offsets.

## Task Description

The function `get_score(game_stamps, offset)` returns the game score at a given time offset from a list of game timestamps.

## Features

- **Binary Search Algorithm**: O(log n) time complexity for efficient lookups
- **Edge Case Handling**: Handles negative offsets, empty lists, and offsets beyond game end
- **Comprehensive Tests**: Unit tests covering all possible use cases

## Files

| File | Description |
|------|-------------|
| `main.py` | Main module with `get_score` function |
| `test_get_score.py` | Unit tests for `get_score` function |

## Usage
```python
from main import get_score, generate_game

# Generate game data
game_stamps = generate_game()

# Get score at specific offset
home, away = get_score(game_stamps, 1000)
print(f"Score: {home} - {away}")
```

## Running Tests
```bash
python -m unittest test_get_score -v
```

## Test Coverage

Tests cover:
- Exact offset matches
- Offsets between stamps
- Negative offsets
- Empty game stamps list
- Offsets after game end
- Large datasets
- Return type validation

## Algorithm

The function uses **binary search** to find the appropriate stamp:

1. If offset is negative → return (0, 0)
2. If list is empty → return (0, 0)
3. Binary search to find the largest offset ≤ requested offset
4. Return the score from that stamp

Time Complexity: **O(log n)**
Space Complexity: **O(1)**

## Author

Fayzulla
