# 🐍 Snake Game

### Classic Snake Game Using Python & Pygame

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Pygame-Game_Development-00A86B?style=for-the-badge](https://img.shields.io/badge/Pygame-Game_Development-00A86B?style=for-the-badge)"/>
&#x20; \<img src="[https://img.shields.io/badge/Project-2D_Game-8E44AD?style=for-the-badge](https://img.shields.io/badge/Project-2D_Game-8E44AD?style=for-the-badge)"/>
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-success?style=for-the-badge](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)"/>
\</p>

\<p align="center">
&#x20; \<strong>Move • Collect • Grow • Survive\</strong>
\</p>

A classic Snake Game developed using Python and Pygame. Control the snake, collect food items, increase your score, and avoid colliding with the walls or your own body. This project demonstrates fundamental Python programming concepts, game development logic, keyboard event handling, and graphical rendering.

## 🎮 Project Overview

The Snake Game is a 2D arcade-style game where the player controls a continuously moving snake inside a game window.

The main objective is to collect the red food items appearing randomly on the screen. Every time the snake collects food, its length increases and the player's score goes up.

The game continues until the snake hits the screen boundary or collides with its own body.

This project was developed using **Python and Pygame**, a Python library for creating 2D games and multimedia applications.

## ✨ Key Features

- 🐍 **Snake Movement:** Control the snake using keyboard arrow keys.
- 🍎 **Food Collection:** Collect red food items appearing randomly on the screen.
- 📈 **Score Tracking:** Earn one point for every food item collected.
- 📏 **Snake Growth:** The snake becomes longer after collecting food.
- 🚧 **Wall Collision Detection:** The game ends when the snake hits the screen boundary.
- 💥 **Self-Collision Detection:** The game ends when the snake runs into its own body.
- 🎮 **Real-Time Gameplay:** Smooth, continuous movement using the Pygame game loop.
- 🎨 **Simple Graphics:** Black background, green snake, red food, and white score display.

## 🖥️ Game Preview

The game window includes:

| Game Element       | Description                 |
| ------------------ | --------------------------- |
| 🟩 Green Snake     | Player-controlled character |
| 🟥 Red Food        | Collectible item            |
| ⬛ Black Background | Main game area              |
| ⬜ White Text       | Displays the current score  |

### Gameplay Screenshots


## 🕹️ Game Controls

| Keyboard Key   | Action                  |
| -------------- | ----------------------- |
| ⬆️ Up Arrow    | Move the snake upward   |
| ⬇️ Down Arrow  | Move the snake downward |
| ⬅️ Left Arrow  | Move the snake left     |
| ➡️ Right Arrow | Move the snake right    |

**Objective:** Collect as much food as possible, increase your score, and avoid collisions.

## ⚙️ Game Configuration

| Parameter            |      Value | Description                              |
| -------------------- | ---------: | ---------------------------------------- |
| Screen Width         | 800 pixels | Game window width                        |
| Screen Height        | 600 pixels | Game window height                       |
| Block Size           |  20 pixels | Size of each snake segment and food item |
| Snake Speed          |     10 FPS | Game loop frame rate                     |
| Initial Snake Length |   3 blocks | Starting snake size                      |
| Initial Score        |          0 | Starting player score                    |

## 🧠 Game Logic & Implementation

The game is implemented using Python functions and the Pygame library.

### 1. Initialize Pygame

The `pygame.init()` function initializes the Pygame modules required for running the game.

The game window is created with a resolution of 800 × 600 pixels.

### 2. Snake Initialization

The snake starts at the center of the screen with three segments.

Each segment is represented using an `[x, y]` coordinate pair.

```python
snake = [
    [x, y],
    [x - BLOCK_SIZE, y],
    [x - (2 * BLOCK_SIZE), y]
]
```

### 3. Snake Movement

The snake moves continuously using horizontal and vertical movement variables.

- `x_change` controls horizontal movement.
- `y_change` controls vertical movement.

Keyboard events update these variables to change the snake's direction.

### 4. Food Generation

Food is generated at random grid positions using Python's `random` module.

```python
food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
```

The food appears as a red square on the game screen.

### 5. Food Collision Detection

When the snake's head reaches the food position:

- The score increases by one.
- The snake grows by one segment.
- A new food position is generated.

```python
if x == food_x and y == food_y:
    score += 1
```

### 6. Wall Collision Detection

The game checks whether the snake moves outside the screen boundaries.

If the snake crosses the left, right, top, or bottom boundary, the game ends.

### 7. Self-Collision Detection

The game checks whether the snake's head overlaps any of its body segments.

```python
if [x, y] in snake[1:]:
    running = False
```

If a collision occurs, the game stops.

### 8. Score Display

The current score is displayed in the top-left corner of the game window using the Pygame font rendering functionality.

### 9. Game Loop

The main game loop continuously performs the following operations:

1. Capture keyboard and window events.
2. Update snake movement.
3. Check wall collisions.
4. Update the snake's body.
5. Detect food collisions.
6. Update the score.
7. Check self-collisions.
8. Draw the food and snake.
9. Refresh the display.
10. Control the game frame rate.

## 🔄 Game Execution Workflow

```text
             START GAME
                 |
                 ▼
          Initialize Pygame
                 |
                 ▼
          Create Game Window
                 |
                 ▼
          Initialize Snake
                 |
                 ▼
           Generate Food
                 |
                 ▼
           Start Game Loop
                 |
                 ▼
         Capture Keyboard Input
                 |
                 ▼
          Move the Snake
                 |
                 ▼
          Check Wall Collision
                 |
           ┌─────┴─────┐
           │           │
          YES          NO
           │           │
           ▼           ▼
       GAME OVER   Check Food Collision
                       |
                 ┌─────┴─────┐
                 │           │
                YES          NO
                 │           │
                 ▼           ▼
           Increase Score  Remove Tail
           Grow Snake
           Generate Food
                 |
                 ▼
          Check Self-Collision
                 |
                 ▼
           Update Game Screen
                 |
                 ▼
            Continue Loop
```

## 🛠️ Technologies Used

### Programming Language

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white)"/>
\</p>

### Library

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Pygame-00A86B?style=flat-square](https://img.shields.io/badge/Pygame-00A86B?style=flat-square)"/>
\</p>

### Development Environment

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Visual_Studio_Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white](https://img.shields.io/badge/Visual_Studio_Code-007ACC?style=flat-square\&logo=visualstudiocode\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Terminal-Command_Line-000000?style=flat-square&logo=windows-terminal&logoColor=white](https://img.shields.io/badge/Terminal-Command_Line-000000?style=flat-square\&logo=windows-terminal\&logoColor=white)"/>
\</p>

### Python Concepts Applied

- Variables and data types
- Lists and nested lists
- Conditional statements
- Loops
- Functions
- Random number generation
- Event handling
- Coordinate-based movement
- Collision detection
- Game loop implementation

## 📁 Project Structure

```text
Snake-Game/
│
├── snake_game.py
├──output.png 
├── output2.png
└── README.md
```

## 🚀 Installation & Execution

### Prerequisites

- Python 3.x
- Visual Studio Code or another Python IDE
- Pygame library

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Snake-Game
```

### Step 3: Install Pygame

```bash
pip install pygame
```

### Step 4: Run the Game

```bash
python snake_game.py
```

### Step 5: Play the Game

- Use the arrow keys to control the snake.
- Collect the red food items.
- Watch your score increase.
- Avoid the screen boundaries and your own body.

## 🧪 Expected Output

When the program runs successfully:

1. A game window opens with a black background.
2. A green snake appears in the center of the screen.
3. A red food item appears at a random grid position.
4. The snake moves continuously in its current direction.
5. When the snake collects food, its body grows and the score increases.
6. The game ends if the snake hits a wall or its own body.

## 🔮 Future Enhancements

The following features can be added to make the game more advanced:

- Start menu and game instructions screen.
- Game Over screen with final score.
- Restart option without closing the application.
- High-score tracking.
- Increasing difficulty as the score increases.
- Sound effects when collecting food.
- Background music.
- Pause and resume functionality.
- Multiple difficulty levels.
- Improved graphics and animations.
- Prevention of food spawning inside the snake.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Developing a 2D game using Python.
- Working with the Pygame library.
- Handling keyboard events.
- Implementing real-time movement.
- Managing game objects using lists.
- Detecting collisions.
- Generating random positions.
- Updating graphical elements dynamically.
- Understanding game loops and frame-rate control.

## 👩‍💻 Developer

**Abhinaya Kuchi**

B.Tech – Artificial Intelligence & Data Science

\<p>   \<a href="[https://github.com/abhinayakuchi-source](https://github.com/abhinayakuchi-source)">     \<img src="[https://img.shields.io/badge/GitHub-Explore_My_Projects-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-Explore_My_Projects-181717?style=for-the-badge\&logo=github\&logoColor=white)"/>   \</a>   \<a href="[https://www.linkedin.com/in/abhinaya-kuchi/](https://www.linkedin.com/in/abhinaya-kuchi/)">     \<img src="[https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge\&logo=linkedin\&logoColor=white)"/>   \</a>   \<a href="[https://abhinayakuchi-source.github.io/kuchi-abhinaya-portfolio/](https://abhinayakuchi-source.github.io/kuchi-abhinaya-portfolio/)">     \<img src="[https://img.shields.io/badge/Portfolio-Visit-0A66C2?style=for-the-badge&logo=googlechrome&logoColor=white](https://img.shields.io/badge/Portfolio-Visit-0A66C2?style=for-the-badge\&logo=googlechrome\&logoColor=white)"/>   \</a> \</p>

## ⭐ Support

If you like this project, consider giving the repository a ⭐ on GitHub!

\<p align="center">
&#x20; \<strong>🐍 Move • Collect • Grow • Survive!\</strong>
&#x20; \<br/>
&#x20; Built with Python and Pygame.
\</p>
