# Sudoku Generator

**Sudoku Generator** is a Python-based application that algorithmically constructs fully solved, valid $9 \times 9$ Sudoku grids. Utilizing a randomized, rule-constrained matrix generation approach, the script ensures that every generated board strictly adheres to the standard rules of Sudoku before building it out.

## 🚀 Features
* **Strict Rule Validation:** Dynamically enforces standard Sudoku constraints—validating that a number is unique across its respective row, column, and $3 \times 3$ sub-grid box before placement.
* **Deadlock Prevention:** Implements smart timeout fallbacks and attempt-counters. If a row configuration becomes mathematically impossible to solve, the row auto-resets rather than locking the script into an infinite loop.
* **Randomized Grids:** Generates a completely unique, randomized solved board every single time the application runs.

## ⚙️ How the Validation Logic Works
The engine validates every randomly selected number using a hierarchy of check functions:
1. `check_row`: Loops through the active row to prevent horizontal duplicates.
2. `check_column`: Scans down the multi-dimensional matrix to ensure vertical uniqueness.
3. `check_box`: Computes coordinate modular math (`x % 3` and `y % 3`) to identify the localized $3 \times 3$ sub-grid and check for localized duplicates.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **GUI Engine:** Tkinter (Imported for future interface integration)
* **Core Libraries:** `random`, `time`

## 📦 Quick Start

To run the generator and output a freshly baked Sudoku matrix directly to your console, run the script using terminal:

```bash
# Clone the repository
git clone [https://github.com/username/SudokuGenerator.git](https://github.com/username/SudokuGenerator.git)

# Navigate to the project directory
cd SudokuGenerator

# Run the script
python SudokuMain.py
