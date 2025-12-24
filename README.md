# Snake Game (Python Turtle)

A classic Snake game built using Python’s Turtle graphics and Object-Oriented Programming (OOP). The snake grows as it eats food, tracks the current score, and stores the highest score across game sessions.

---

## Game Features

- Snake starts with a short length and grows as it eats food  
- Food appears at random locations after being eaten  
- Scoreboard displays:
  - Current score
  - All-time high score (stored persistently)
- Snake resets on collision while preserving the high score  
- Keyboard controls using WASD keys  
- Built using clean object-oriented design  

---

##  Object-Oriented Design

The project is structured using three main classes:

### Snake Class
- Manages the snake’s body segments  
- Controls movement and direction  
- Extends the snake when food is eaten  
- Resets the snake after collision  

### Food Class
- Generates food at random positions  
- Refreshes food location after it is eaten  
- Uses Turtle shapes for visualization  

### Scoreboard Class
- Tracks the current score  
- Saves and loads the highest score  
- Updates the score display in real time  
- Resets current score without deleting the high score  

---

##  Controls

| Key | Action |
|----|--------|
| W | Move Up |
| A | Move Left |
| S | Move Down |
| D | Move Right |

---

## Technologies Used

- Python  
- Turtle Graphics  
- Object-Oriented Programming (OOP)  

---

## ▶ How to Run the Game

1. Clone the repository
```bash
git clone https://github.com/your-username/snake-game.git
```
2. Navigate into the project directory
```bash
cd snake-game
```

3. Run the game
```bash
python main.py
```