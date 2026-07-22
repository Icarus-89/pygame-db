# Coin Chase Game

A fast-paced arcade game built with **Pygame** where you collect coins while 
avoiding enemies. Compete for the highest score and climb the leaderboard!

##  Features

- **Arcade Gameplay**: Collect yellow coins to earn points
- **Enemy AI**: Dodge red enemies that hunt you down
- **Health System**: Manage your health bar as enemies reduce it on contact
- **Persistent Leaderboard**: Scores are saved to SQLite database
- **Top 5 Scores**: View the best scores after each game
- **Replay System**: Play multiple rounds without restarting
- **Colorful Graphics**: Simple yet engaging visual design

##  How to Play

1. **Start the Game**: Run `chase_game.py`
2. **Enter Your Name**: Type your player name (max 10 characters)
3. **Collect Coins**: 
   - Use **Arrow Keys** to move your green character
   - Collect yellow coins (+10 points each)
4. **Avoid Enemies**: 
   - Red enemies chase you and drain health on contact
   - Health bar is shown at the top
5. **Game Over**: When health reaches 0, your score is saved
6. **Play Again**: Press SPACE to play another round or Q to quit

## Requirements

- Python 3.10+
- Pygame 2.6.0+
- SQLite3 (included with Python)

##  Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/coin-chase-game.git
cd coin-chase-game
