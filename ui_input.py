# ============================================================
# ui_input.py - ask the user for a party and a dungeon with turtle dialogs.
# Task: 4 (safe input)
# Owner: Tal
#
# Imports turtle, data and heroes.
# The data shapes (creature, party, room, dungeon) are explained in data.py.
# ============================================================

import turtle

import data
import heroes

MAX_PLAYERS = 4
MAX_ROOMS = 5
MAX_MONSTERS = 4


# Task 4 — Owner: Tal
# Check that a value is a whole number between lo and hi.
# No turtle here, so it is easy to test with assert.
def is_valid_int(value, lo, hi):
    """Input: value (a number or None), lo and hi (whole numbers).
    Output: True if value is a whole number from lo to hi, else False.
    Changes: nothing."""
    # TODO: Return True only if value is a whole number from lo to hi. None is not
    #       valid.
    return False


# Task 4 — Owner: Tal
# Ask for a whole number until the user types a good one.
def ask_int(title, prompt, lo, hi):
    """Input: title (window title), prompt (question), lo and hi (allowed range).
    Output: a whole number from lo to hi.
    Changes: nothing (only shows dialog windows)."""
    # TODO: Ask for a number with turtle.numinput until it is valid. If the user
    #       presses Cancel or types a bad value, show a message and ask again.
    #       Return the number as an int.
    return 0


# Task 4 — Owner: Tal
# Ask which class a new player is.
def ask_class():
    """Input: nothing.
    Output: "warrior", "archer", "rogue" or "paladin".
    Changes: nothing (only shows dialog windows)."""
    # TODO: Ask which class the new player is. Return "warrior", "archer", "rogue"
    #       or "paladin".
    return ""


# Task 4 — Owner: Tal
# Ask for the whole party.
def input_party():
    """Input: nothing.
    Output: party (list of player creatures).
    Changes: nothing (only shows dialog windows)."""
    # TODO: Ask how many players there are, and each player's name and class.
    #       Return the party, made with the make_* functions from heroes.py.
    return []


# Task 4 — Owner: Tal
# Ask for all rooms, in order.
def input_dungeon():
    """Input: nothing.
    Output: dungeon (list of rooms).
    Changes: nothing (only shows dialog windows)."""
    # TODO: Ask how many rooms there are, and each room's size and monsters.
    #       Return the dungeon, made with make_room and make_monster from data.py.
    return []
