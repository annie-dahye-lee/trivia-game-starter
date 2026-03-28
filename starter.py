import random
import requests
import streamlit as st

# --------------------------------------------------
# Page setup
# --------------------------------------------------
st.set_page_config(page_title="Trivia Game", page_icon="🎯", layout="centered")

# --------------------------------------------------
# The Trivia API endpoint
# --------------------------------------------------
TRIVIA_API_URL = "https://the-trivia-api.com/v2/questions"

# --------------------------------------------------
# Hardcoded categories for the dropdown
# These are category slugs (easy to read for humans) used by The Trivia API
# --------------------------------------------------
CATEGORY_OPTIONS = {
    "Arts & Literature": "arts_and_literature",
    "Film & TV": "film_and_tv",
    "Food & Drink": "food_and_drink",
    "General Knowledge": "general_knowledge",
    "Geography": "geography",
    "History": "history",
    "Music": "music",
    "Science": "science",
    "Society & Culture": "society_and_culture",
    "Sport & Leisure": "sport_and_leisure",
}

DIFFICULTY_OPTIONS = ["easy", "medium", "hard"]


# --------------------------------------------------
# Helper function: get questions from API
# --------------------------------------------------
def get_questions(category_slug: str, difficulty: str, amount: int = 10) -> list[dict]:
    """Fetch multiple-choice questions from The Trivia API."""
    pass


# --------------------------------------------------
# Session state setup
# --------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "menu"

if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_q" not in st.session_state:
    st.session_state.current_q = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "answered" not in st.session_state:
    st.session_state.answered = False

if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None

if "selected_option" not in st.session_state:
    st.session_state.selected_option = None

if "selected_category_name" not in st.session_state:
    st.session_state.selected_category_name = list(CATEGORY_OPTIONS.keys())[0]

if "selected_category_slug" not in st.session_state:
    st.session_state.selected_category_slug = CATEGORY_OPTIONS[
        st.session_state.selected_category_name
    ]

if "selected_difficulty" not in st.session_state:
    st.session_state.selected_difficulty = "medium"


# --------------------------------------------------
# Game logic functions
# --------------------------------------------------
def start_game() -> None:
    """Fetch questions and switch to game screen."""
    pass


def submit_answer() -> None:
    """Check the current selected answer."""
    pass


def next_question() -> None:
    """Move to the next question."""
    pass


def back_to_menu() -> None:
    """Return to main menu and reset game data."""
    pass


def replay_same_settings() -> None:
    """Start a fresh game with the same category and difficulty."""
    pass


# --------------------------------------------------
# Main menu screen
# --------------------------------------------------
if st.session_state.page == "menu":
    st.title("🎯 <Your Name>'s Trivia Game")
    st.write("Any description you want for your game!")

# --------------------------------------------------
# Game screen
# --------------------------------------------------

# --------------------------------------------------
# Game over screen
# --------------------------------------------------
