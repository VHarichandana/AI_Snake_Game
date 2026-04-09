import streamlit as st
import time
from snake_ai import SnakeGameAI

# =========================
# Streamlit Page Config
# =========================
st.set_page_config(page_title="AI Snake Game", layout="centered")
st.title("AI Snake Game")

# =========================
# Step 1: User Inputs
# =========================
grid_size = st.number_input(
    "Grid size (e.g., 10 for 10x10 grid):",
    min_value=5, max_value=20, value=10, step=1
)
speed = st.slider(
    "AI speed (seconds per move):", 0.1, 1.0, 0.3
)

# =========================
# Session State (for control)
# =========================
if "running" not in st.session_state:
    st.session_state.running = False

if "game" not in st.session_state:
    st.session_state.game = SnakeGameAI(grid_size=grid_size)

# =========================
# Buttons (closer together)
# =========================
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("▶️ Start"):
        st.session_state.game = SnakeGameAI(grid_size=grid_size)
        st.session_state.running = True

with col2:
    if st.button("⏹ Stop"):
        st.session_state.running = False

game = st.session_state.game

# =========================
# Step 3: Display Placeholders
# =========================
grid_placeholder = st.empty()
score_placeholder = st.empty()

# =========================
# Step 4: Helper to Display Grid Graphically
# =========================
def display_grid(game):
    grid_html = "<table style='border-collapse: collapse;'>"
    for y in range(game.grid_size):
        grid_html += "<tr>"
        for x in range(game.grid_size):
            if (x, y) == game.snake[0]:
                color = "green"  # head
            elif (x, y) in game.snake[1:]:
                color = "#00cc44"  # body
            elif (x, y) == game.food:
                color = "red"  # food
            else:
                color = "white"  # empty
            grid_html += f"<td style='width:30px; height:30px; border:1px solid black; background-color:{color};'></td>"
        grid_html += "</tr>"
    grid_html += "</table>"
    return grid_html

# =========================
# Step 5: Game Loop
# =========================
if st.session_state.running:
    running = True
    while running and st.session_state.running:
        running = game.step()
       
        # Update display (with steps)
        grid_placeholder.markdown(
            f"**Step {game.steps}**<br>{display_grid(game)}",
            unsafe_allow_html=True
        )
        score_placeholder.text(f"Score: {game.score}")
       
        time.sleep(speed)

    st.session_state.running = False
    st.success(f"Game Over! Final Score: {game.score}")
else:
    # show initial state (with steps)
    grid_placeholder.markdown(
        f"**Step {game.steps}**<br>{display_grid(game)}",
        unsafe_allow_html=True
    )
    score_placeholder.text(f"Score: {game.score}")