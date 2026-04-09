# AI SNAKE GAME 

This is a simple AI-based Snake Game built using Python and Streamlit.
The snake automatically moves towards the food using the A* search algorithm.

---

## Overview

In this project, the snake plays on its own without any user control.
It finds the shortest path to the food and moves step by step.

The user can:

* Choose the grid size
* Adjust the speed (seconds per move)
* Start and Stop the game
* View the snake movement and score in real time

---

## Game Preview

![AI Snake Game](./snake_game.png)

### Colors:
- Dark Green → Snake Head
- Light Green → Snake Body
- Red → Food
- White → Empty cells

---

## How it works and Game Rules

* The snake starts at the center of the grid
* Food is generated randomly on the grid
* The AI calculates the shortest path to the food using A*
* The snake moves step by step towards the food

When the snake eats the food:

* Its size increases
* The score increases by 10

The game continues until a termination condition is met.

---

## Heuristic used

Manhattan Distance is used as the heuristic:

```
|x1 - x2| + |y1 - y2|
```

---

## Features

* Automatic snake movement using A* algorithm
* Adjustable grid size (5 to 20)
* Adjustable speed (0.1 to 1 second per move)
* Real-time visualization using Streamlit
* Score tracking
* Snake grows after eating food
* Start and Stop controls

---

## Termination conditions

The game ends when:

* The snake hits the wall
* The snake collides with itself
* No valid path to the food is found
* Maximum step limit is reached

---

## How to run

1. Install dependencies:

```
pip install streamlit
```

2. Run the application:

```
streamlit run app.py
```

---

## Future improvements

* Improve pathfinding to avoid trapping situations
* Consider future snake movement instead of only current state
* Add reinforcement learning approaches
* Add performance metrics

---

## Purpose

This project was built to understand:

* A* search algorithm
* Heuristic-based pathfinding
* Applying algorithms to simple game environments

---
## Author

V Harichandana