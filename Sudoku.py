import random
import time

import streamlit as st

SIZE = 9
MAX_LIVES = 3


# ---------------------------------------------------------------- generator
def candidates(grid, r, c):
    """Numbers that can legally go in cell (r, c)."""
    used = set(grid[r]) | {grid[i][c] for i in range(SIZE)}
    br, bc = 3 * (r // 3), 3 * (c // 3)
    used |= {grid[i][j] for i in range(br, br + 3) for j in range(bc, bc + 3)}
    return [n for n in range(1, SIZE + 1) if n not in used]


def fill_grid(grid):
    """Fill the grid completely using randomised backtracking."""
    for r in range(SIZE):
        for c in range(SIZE):
            if grid[r][c] == 0:
                options = candidates(grid, r, c)
                random.shuffle(options)
                for n in options:
                    grid[r][c] = n
                    if fill_grid(grid):
                        return True
                grid[r][c] = 0
                return False
    return True


def count_solutions(grid, limit=2):
    """Count solutions (stops at `limit`) so puzzles keep a unique answer."""
    best, best_opts = None, None
    for r in range(SIZE):
        for c in range(SIZE):
            if grid[r][c] == 0:
                opts = candidates(grid, r, c)
                if best_opts is None or len(opts) < len(best_opts):
                    best, best_opts = (r, c), opts
                if not opts:
                    return 0
    if best is None:
        return 1
    r, c = best
    total = 0
    for n in best_opts:
        grid[r][c] = n
        total += count_solutions(grid, limit - total)
        if total >= limit:
            break
    grid[r][c] = 0
    return total


def make_puzzle(solution, clues):
    """Remove numbers one at a time, keeping the solution unique."""
    puzzle = [row[:] for row in solution]
    cells = [(r, c) for r in range(SIZE) for c in range(SIZE)]
    random.shuffle(cells)
    filled = SIZE * SIZE
    for r, c in cells:
        if filled <= clues:
            break
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        if count_solutions([row[:] for row in puzzle]) != 1:
            puzzle[r][c] = backup
        else:
            filled -= 1
    return puzzle


def new_game(clues):
    solution = [[0] * SIZE for _ in range(SIZE)]
    fill_grid(solution)
    st.session_state.solution = solution
    st.session_state.puzzle = make_puzzle(solution, clues)
    st.session_state.game_id = st.session_state.get("game_id", 0) + 1
    st.session_state.start = time.time()
    st.session_state.end = None
    st.session_state.message = None
    st.session_state.lives = MAX_LIVES
    st.session_state.locked = set()


# ------------------------------------------------------------------- UI
st.set_page_config(page_title="Sudoku", page_icon="🧩", layout="centered")
st.markdown(
    "<style>div[data-testid='stTextInput'] input{text-align:center;"
    "font-size:1.3rem;font-weight:600;padding:0.25rem}"
    "div[data-testid='stTextInput'] input:disabled{opacity:1;"
    "-webkit-text-fill-color:inherit}</style>",
    unsafe_allow_html=True,
)
st.title("🧩 Sudoku")

with st.sidebar:
    st.header("New game")
    clues = st.slider("Numbers given at start", 25, 60, 40,
                      help="Fewer numbers = harder puzzle")
    label = "Hard" if clues <= 32 else "Medium" if clues <= 45 else "Easy"
    st.caption(f"Difficulty: **{label}**")
    if st.button("🔄 Start new game", use_container_width=True):
        with st.spinner("Generating puzzle..."):
            new_game(clues)

if "puzzle" not in st.session_state:
    with st.spinner("Generating puzzle..."):
        new_game(clues)

puzzle, solution, gid = (st.session_state.puzzle, st.session_state.solution,
                         st.session_state.game_id)
locked = st.session_state.locked


def process_inputs():
    """Check every newly typed number: lock it if right, cost a life if wrong.
    Runs BEFORE the widgets are drawn so wrong cells can be cleared."""
    if st.session_state.end is not None:
        return
    for r in range(SIZE):
        for c in range(SIZE):
            if puzzle[r][c] or (r, c) in locked:
                continue
            key = f"cell_{gid}_{r}_{c}"
            v = st.session_state.get(key, "").strip()
            if not v:
                continue
            if v == str(solution[r][c]):
                locked.add((r, c))
                st.session_state.message = None
            else:
                st.session_state[key] = ""  # clear the cell
                if v in "123456789" and len(v) == 1:
                    st.session_state.lives -= 1
                    st.session_state.message = (
                        "error", f"❌ {v} is wrong for row {r + 1}, col {c + 1}.")
                    if st.session_state.lives <= 0:
                        st.session_state.end = time.time()
                        st.session_state.message = (
                            "error", "💀 Out of lives - game over!")
                        return
                else:
                    st.session_state.message = (
                        "warning", "Please enter a single digit from 1 to 9.")
    filled = sum(1 for r in range(SIZE) for c in range(SIZE)
                 if puzzle[r][c] or (r, c) in locked)
    if filled == SIZE * SIZE:
        st.session_state.end = time.time()
        st.session_state.message = ("success", "🎉 Solved! Nice work.")
        st.balloons()


process_inputs()
lives = st.session_state.lives
over = st.session_state.end is not None


@st.fragment(run_every=1)
def timer():
    end = st.session_state.end
    elapsed = int((end or time.time()) - st.session_state.start)
    m, s = divmod(elapsed, 60)
    st.metric("⏱️ Time" + (" (stopped)" if end else ""), f"{m:02d}:{s:02d}")


top_l, top_r = st.columns(2)
with top_l:
    timer()
with top_r:
    st.metric("Lives", "❤️" * lives + "🖤" * (MAX_LIVES - lives))

if st.session_state.message:
    kind, text = st.session_state.message
    getattr(st, kind)(text)
else:
    st.caption("Type a number and press Enter (or click away) to submit it.")

# thin spacer columns separate the 3x3 boxes
widths = [1, 1, 1, 0.25, 1, 1, 1, 0.25, 1, 1, 1]
for r in range(SIZE):
    if r in (3, 6):
        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    cols = st.columns(widths, gap="small")
    for c in range(SIZE):
        fixed = puzzle[r][c] != 0 or (r, c) in locked
        cols[c + c // 3].text_input(
            f"r{r}c{c}",
            value=str(solution[r][c]) if fixed else "",
            max_chars=1,
            disabled=fixed or over,
            key=f"cell_{gid}_{r}_{c}",
            label_visibility="collapsed",
        )

with st.expander("Give up?"):
    if st.checkbox("Show the solution"):
        st.dataframe(solution, hide_index=True)