# Snake Game with Pygame

A feature-rich Snake game built with Pygame, featuring sound effects, animations, score tracking, timer, and a persistent leaderboard using SQLite database.

## Features

- 🎮 **Classic Snake Gameplay**: Control the snake using arrow keys
- 🎨 **Smooth Animations**: Pulsing food effects, particle explosions, and gradient snake
- 🎵 **Sound System**: Background music and sound effects support (extensible)
- ⏱️ **Timer**: Track your survival time
- 🏆 **Score System**: Earn points by eating food
- 📊 **Leaderboard**: Persistent high scores stored in SQLite database
- 🎯 **Visual Effects**: Particle systems for food collection and game over
- 🖥️ **Cross-Platform**: Runs on Windows, macOS, and Linux
- ⏸️ **Pause Feature**: Pause and resume gameplay

## Screenshots

The game includes:
- Main menu with animated snake decoration
- Game screen with grid, score, and timer
- Particle effects when eating food or game over
- Name input screen for saving scores
- Leaderboard showing top 10 scores with dates

## Requirements

- Python 3.7 or higher
- Pygame 2.5.2

## Installation Instructions

1. **Install Python**:
   - Download Python from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"
   - Verify installation by opening Command Prompt and typing:
     ```cmd
     python --version
     ```

2. **Clone or Download the Repository**:
   ```cmd
   git clone https://github.com/likhithreddy584/Snake-Game-PyGame-.git
   cd Snake-Game-PyGame-
   ```
   
   Or download and extract the ZIP file from GitHub.

3. **Install Dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

4. **Run the Game**:
   ```cmd
   python snake_game.py
   ```

## How to Play

### Controls

- **Arrow Keys**: Move the snake (Up, Down, Left, Right)
- **P**: Pause/Unpause the game
- **ESC**: Return to menu
- **SPACE**: Start game or play again

### Menu Navigation

- **SPACE**: Start new game
- **L**: View leaderboard
- **Q**: Quit game

### Gameplay

1. Control the snake to eat the red food items
2. Each food item gives you 10 points
3. The snake grows longer with each food eaten
4. Avoid hitting the walls or your own body
5. Try to survive as long as possible and get a high score!

### Saving Your Score

1. When you get a game over, press **ENTER** to save your score
2. Type your name (up to 20 characters)
3. Press **ENTER** to submit and view the leaderboard
4. Your score, time, and date will be saved to the database

## Game Features in Detail

### Animations
- **Pulsing Food**: The food item pulses to attract attention
- **Particle Effects**: Colorful particles appear when eating food or on game over
- **Gradient Snake**: The snake has a gradient color from head to tail
- **Animated Menu**: The main menu features a moving snake decoration

### Score System
- Earn **10 points** for each food item eaten
- Your score is displayed in the top-left corner during gameplay
- Final score is shown on the game over screen

### Timer
- Timer starts when you begin playing
- Displayed in the top-right corner
- Tracks your survival time in seconds
- Saved along with your score in the leaderboard

### Leaderboard
- Stores top scores permanently in an SQLite database
- Shows top 10 scores ranked by score (then by time)
- Displays player name, score, time survived, and date played
- Top 3 scores are highlighted in yellow
- Database file: `leaderboard.db` (created automatically)

### Database Schema

The leaderboard uses SQLite with the following schema:

```sql
CREATE TABLE leaderboard (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_name TEXT NOT NULL,
    score INTEGER NOT NULL,
    game_time REAL NOT NULL,
    date_played TEXT NOT NULL
);
```

## File Structure

```
Pygame-1/
├── snake_game.py       # Main game file
├── database.py         # Database management for leaderboard
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── .gitignore         # Git ignore file
└── leaderboard.db     # SQLite database (created on first run)
```

## Customization

You can easily customize the game by modifying constants in `snake_game.py`:

- **WINDOW_WIDTH, WINDOW_HEIGHT**: Change window size
- **GRID_SIZE**: Adjust grid cell size
- **FPS**: Change game speed (default: 10)
- **Colors**: Modify color tuples for different visual styles

## Sound Issues

- The game includes a sound system framework
- To add actual sounds, place audio files in the project directory
- Uncomment sound loading code in `SoundManager` class

## Adding Sound Files (Optional)

To add actual sound effects and music:

1. Place audio files in the game directory:
   - `eat_sound.wav` - Sound when eating food
   - `game_over.wav` - Sound on game over
   - `background.mp3` - Background music

2. Uncomment the sound loading code in the `SoundManager` class in `snake_game.py`

3. The game will automatically play these sounds when events occur