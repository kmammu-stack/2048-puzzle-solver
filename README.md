# 🎮 2048 Puzzle Solver AI Agent 🤖

A Python implementation of the classic 2048 game featuring an autonomous AI player that solves the puzzle in real-time and a manual playable mode.

---

## 💻 Tech Stack

* **Language:** Python 3.x
* **Data Processing:** `numpy` (used for fast matrix rotations and board tracking)
* **OS Interface:** `msvcrt` (built-in Windows library for instant, single-key control detection)
* **Math/Randomization:** `random` & `time` (for tile spawning and controlling animation speeds)

---

## 🧠 The AI Algorithm: How It Works

The AI uses a **1-Step Look-Ahead Greedy Search** (Hill Climbing) strategy:

1. **Simulation:** Every turn, the AI simulates all 4 possible moves (Up, Down, Left, Right) on a invisible background board.
2. **Evaluation:** It scores each simulated board using two main rules:
   * **The Snake Matrix:** It gets higher points for keeping big numbers locked in the top-left corner.
   * **Empty Space Bonus:** It gets an extra **+500 point bonus** for every empty square it leaves open (to keep the board from getting clogged).
3. **Execution:** It immediately picks the move that calculates the highest score and executes it on your screen.

---

## 🕹️ Controls Guide

Run the game using `python code.py` and choose your mode:

### 👤 Manual User Mode
* **`W`** = Move Up
* **`A`** = Move Left
* **`S`** = Move Down
* **`D`** = Move Right
* **`Q`** = Instantly Quit Game

### 🤖 AI Autoplay Mode
* **`F`** = Make AI run Faster
* **`S`** = Make AI run Slower
* **`P`** = Pause / Resume the AI

---

---

## 📥 How to Clone & Run This Project

Want to try it out on your own machine? Follow these simple steps:

### 1. Clone the Repository
Open your terminal (or Command Prompt / PowerShell) and run:
```bash
git clone [https://github.com/kmammu-stack/2048-puzzle-solver.git](https://github.com/kmammu-stack/2048-puzzle-solver.git)
