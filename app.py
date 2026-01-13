import streamlit as st
import random

st.set_page_config(page_title="Number Guessing Game", page_icon="🎯")

st.title("🎯 Number Guessing Game")
st.write("Guess a number between 1 and 100")

# Initialize state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False

guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100,
    step=1
)

col1, col2 = st.columns(2)

with col1:
    guess_btn = st.button("🎯 Guess")

with col2:
    restart_btn = st.button("🔄 Restart")

if guess_btn and not st.session_state.game_over:
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.warning("⬇️ Too Low")
    elif guess > st.session_state.number:
        st.warning("⬆️ Too High")
    else:
        st.success("🎉 You Won!")
        st.info(f"Total Attempts: {st.session_state.attempts}")

        # 🎈 BALLOONS HERE
        st.balloons()

        st.session_state.game_over = True

if restart_btn:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.experimental_rerun()
