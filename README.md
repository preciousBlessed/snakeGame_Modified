# 🐍 Snake Game

A classic snake game built with Python Turtle, featuring modern enhancements.

## How to Run

```bash
python3 main.py
```

## Controls

### Movement
| Key | Direction |
|-----|-----------|
| ↑ ↓ ← → | Up, Down, Left, Right |
| Q E Z C | Diagonal (↖ ↗ ↙ ↘) |

### Game
| Key | Action |
|-----|--------|
| P | Pause / Resume |
| R | Restart Game |

## Features

### 🌈 Rainbow Snake
- Snake segments change colors as you grow
- Creates a beautiful rainbow effect

### ⭐ Special Food (Gold)
- 20% chance to spawn
- Worth +2 points
- Larger and golden colored

### 🔴 Poison Food (Red)
- Spawns each time you eat normal food
- Accumulates on screen over time
- Effect: -1 point AND snake shrinks by 1 segment
- Avoid or eat strategically!

### 🧱 Obstacles
- 5 gray walls placed randomly at game start
- Collision = Game Over
- Avoid the center spawn area

### 🔄 Wall Wrap
- Pass through walls and appear on the opposite side
- No wall collision death

### ⚡ Speed Increase
- Speed increases by 5% each time you eat food
- Game becomes progressively harder

### ↗️ 8-Direction Movement
- Move diagonally using Q, E, Z, C keys
- More strategic movement options

### ⏸️ Pause & Restart
- P to pause/resume anytime
- R to restart after game over

## Food Summary

| Color | Effect |
|-------|--------|
| Khaki | +1 point, snake grows |
| Gold | +2 points, snake grows |
| Red | -1 point, snake shrinks |

## Game Over Conditions

- Collide with gray obstacles
- Collide with your own body

## Files

| File | Description |
|------|-------------|
| `main.py` | Main game loop |
| `snake.py` | Snake class with rainbow colors |
| `food.py` | Food & poison food classes |
| `scoreboard.py` | Score display |
| `obstacle.py` | Obstacle system |

---
Have fun! 🎮
