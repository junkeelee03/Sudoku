# Sudoku Generator

**Sudoku Generator** is a Python-based application that algorithmically constructs fully solved, valid $9 \times 9$ Sudoku grids. Utilizing a randomized, rule-constrained matrix generation approach, the script ensures that every generated board strictly adheres to the standard rules of Sudoku before building it out.

## 🚀 Features
* **Strict Rule Validation:** Dynamically enforces standard Sudoku constraints—validating that a number is unique across its respective row, column, and $3 \times 3$ sub-grid box before placement.
* **Deadlock Prevention:** Implements smart timeout fallbacks and attempt-counters. If a row configuration becomes mathematically impossible to solve, the row auto-resets rather than locking the script into an infinite loop.
* **Randomized Grids:** Generates a completely unique, randomized solved board every single time the application runs.
* **Adjustable difficulty**: choose how many numbers are given at the start (25–60). Fewer numbers means a harder puzzle. The sidebar shows an Easy, Medium or Hard label.
* **Live timer**: an mm:ss clock updates every second and stops when you win or lose.
* **3 lives**: each wrong number costs one life (❤️❤️❤️). At 0 lives the game is over.
* **Instant checking**: numbers are checked as you enter them.
* **Give up option**: an expander reveals the full solution.
* **New game anytime**: one click in the sidebar generates a fresh puzzle at the selected difficulty and resets your lives and timer.

## 🛠️ Tech Stack
| Layer | Technology |
|-------|------------|
| Language | Python 3.9+ |
| UI | [Streamlit](https://streamlit.io) 1.37+ (uses `st.fragment` for the live timer) |
| Standard library | `random`, `time` |
 
**How puzzles are made:**
1. A full valid grid is built with randomised backtracking.
2. Numbers are then removed one at a time. A removal is kept only if a solver confirms the puzzle still has exactly one solution.
3. If removing more numbers would make the puzzle ambiguous, generation stops slightly above your target clue count.

## 📦 Quick Start

To run the generator and output a freshly baked Sudoku matrix directly to your console, run the script using terminal:

```bash
# 1. (optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
 
# 2. install Streamlit
pip install "streamlit>=1.37"
 
# 3. run the app
streamlit run sudoku_app.py
```
 
The app opens in your browser at `http://localhost:8501`.
 
## How to play
 
1. Pick a difficulty with the **Numbers given at start** slider in the sidebar, then click **Start new game**.
2. Click an empty cell and type a digit from 1 to 9.
3. Press **Enter** or click away to submit it.
4. Right answers lock in. Wrong answers cost a life.
5. Fill the whole grid before you run out of lives.
