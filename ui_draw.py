# ============================================================
# ui_draw.py - draw the setup screen and the results screen with turtle.
# Task: 7 (turtle screens)
# Owner: Anna
#
# Imports turtle only. It only reads the data it gets.
#
# Notes:
# - Call turtle.tracer(0) before drawing and turtle.update() after.
#   Then the whole screen shows at once instead of slowly.
# - Drawing NEVER changes the data (party, dungeon, lists of numbers).
# - Turtle coordinates: (0, 0) is the center of the window.
# ============================================================

import turtle

WINDOW_W = 1000
WINDOW_H = 750

GREEN = "#2e8b57"       # safe room
GOLD = "#daa520"        # medium room
RED = "#b22222"         # dangerous room
BACKGROUND = "#f1e4c3"  # parchment
DARK = "#1f3d2b"        # dark green: text and lines


# Task 7 — Owner: Anna
# Draw a filled rectangle.
def draw_rect(x, y, w, h, color):
    """Input: x, y (bottom-left corner), w, h (size), color (text like GREEN).
    Output: nothing (None).
    Changes: draws on the screen."""
    # TODO: Draw a filled rectangle with its bottom-left corner at (x, y).
    return None


# Task 7 — Owner: Anna
# Draw a button with a label in the middle.
def draw_button(x, y, w, h, label):
    """Input: x, y (bottom-left corner), w, h (size), label (text).
    Output: a list [x1, y1, x2, y2] - the button's corners.
    Changes: draws on the screen."""
    # TODO: Draw a button with the label in the middle.
    #       Return its corners [x1, y1, x2, y2].
    return []


# Task 7 — Owner: Anna
# Draw one card per player.
def draw_party(party):
    """Input: party (list of players).
    Output: nothing (None).
    Changes: draws on the screen."""
    # TODO: Draw one card per player with name, class, hp, ac, atk and dmg.
    return None


# Task 7 — Owner: Anna
# Draw the setup screen: the party, the rooms and the buttons.
def draw_setup(party, dungeon):
    """Input: party (list of players), dungeon (list of rooms).
    Output: a list of buttons; each button is [x1, y1, x2, y2].
    Changes: clears and draws on the screen."""
    # TODO: Draw the setup screen: the party cards, the rooms with their monsters,
    #       and the buttons "Simulate", "New party", "New dungeon" (in this
    #       order). Return the list of buttons.
    return []


# Task 7 — Owner: Anna
# Draw the results screen.
# Room colors: wipe percent < 10 green, 10-30 gold, > 30 red.
def draw_results(passed, room_percents, player_names, player_percents):
    """Input: passed (pass percent), room_percents (wipe percent per room),
    player_names and player_percents (same order, highest risk first).
    Output: a list of buttons; each button is [x1, y1, x2, y2].
    Changes: clears and draws on the screen."""
    # TODO: Draw the results screen: the pass percent, one box per room colored by
    #       wipe percent (< 10 GREEN, 10-30 GOLD, > 30 RED), a risk bar for each
    #       player, and a "Back" button. Return the list of buttons.
    return []
