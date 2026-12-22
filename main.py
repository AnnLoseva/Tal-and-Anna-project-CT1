# ============================================================
# Dungeon Ledger - D&D dungeon difficulty calculator
# Anna ____, Tal ____
#
# main.py - starts the program and switches between the screens.
# Task: 8 (integration)
# Owner: together
#
# How to run:
#   python main.py
#   The program starts with an example party and dungeon. Click "Simulate"
#   to see how dangerous each room is, or "New party" / "New dungeon" to type your own.
#
# Imports: main -> ui_input, ui_draw, simulation, data, heroes (never the other way).
# ============================================================

import turtle

import data
import heroes
import simulation
import ui_draw
import ui_input

N_RUNS = 1000  # how many times the dungeon is played

# Global variables are allowed ONLY here: turtle calls on_click(x, y) by itself
# and cannot get a return value. No other file uses global.
screen_name = "setup"  # "setup" or "results"
party = []             # list of players
dungeon = []           # list of rooms
buttons = []           # buttons on the screen now; each is [x1, y1, x2, y2]


# Task 8 — Owner: together
# Check if a click is inside a button.
def is_inside(x, y, button):
    """Input: x, y (click position), button ([x1, y1, x2, y2]).
    Output: True if the click is inside the button, else False.
    Changes: nothing."""
    # TODO: Return True if the point (x, y) is inside the button [x1, y1, x2, y2].
    return False


# Task 8 — Owner: together
# What happens when the user clicks.
def on_click(x, y):
    """Input: x, y (click position).
    Output: nothing (None).
    Changes: the global variables and the screen."""
    # TODO: Find which button was clicked and do its job: "Simulate" runs the
    #       simulation and shows the results with the difficulty label; "New
    #       party" / "New dungeon" ask for new input and redraw the setup screen;
    #       "Back" goes back to the setup screen. Keep the global variables up to
    #       date.
    return None


# Task 8 — Owner: together
# Run the whole program.
def main():
    """Input: nothing.
    Output: nothing (None).
    Changes: opens the window, fills the global variables."""
    # TODO: Start the program: open the window, start with example_party() and
    #       example_dungeon(), draw the setup screen and wait for clicks.
    return None


main()
