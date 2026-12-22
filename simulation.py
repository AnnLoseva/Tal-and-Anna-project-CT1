# ============================================================
# simulation.py - play the dungeon many times and make statistics.
# Tasks: 5 (dungeon run and simulation) and 6 (summary and difficulty)
# Owner: Tal
#
# No turtle in this file. Imports combat only.
# The data shapes (party, dungeon, results, deaths) are explained in data.py.
# ============================================================
#
# RULE ABOUT DATA CHANGES
# 1. Calculation functions are PURE: they get data, return a number / True /
#    False / a creature, and change nothing. Most functions must be like this -
#    they are the easy ones to test with assert.
# 2. Only a few small "apply" functions change data, and their docstring says
#    exactly what in "Changes:".
# 3. Functions never use global. Global variables exist ONLY in main.py, because
#    turtle calls on_click(x, y) itself and cannot receive a return value.
# 4. The simulation always plays on copies (copy_party, copy_dungeon), so the
#    original party and dungeon are never changed.
# ============================================================

import combat

# Percent of runs that pass the dungeon.
EASY = 90
MEDIUM = 70
HARD = 40


# Task 5 — Owner: Tal
# Make a fresh copy of a list of creatures, so every run starts with full hp.
def copy_party(party):
    """Input: party (list of creatures).
    Output: a NEW list with NEW dictionaries, same values.
    Changes: nothing."""
    # TODO: Return a copy: a new list with new dictionaries, so changing the copy
    #       does not change the original.
    return []


# Task 5 — Owner: Tal
# Make a fresh copy of the dungeon, so the monsters are back to full hp.
def copy_dungeon(dungeon):
    """Input: dungeon (list of rooms).
    Output: a NEW list with NEW rooms and NEW monsters.
    Changes: nothing."""
    # TODO: Return a copy of the dungeon: new rooms with new monster dictionaries.
    return []


# Task 5 — Owner: Tal
# Play the whole dungeon once.
def run_dungeon(party, dungeon):
    """Input: party (list of players), dungeon (list of rooms).
    Output: index of the room where the party died, or -1 if it cleared all rooms.
    Changes: hp of the party and monsters given to it — always call it with copies."""
    # TODO: Play the rooms in order with the same party. Return the index of the
    #       room where the party wiped, or -1 if it cleared every room.
    return 0


# Time complexity: TODO
# Hint: count how many times fight_room can run, and how many rounds
# each fight can have. Use n (runs), r (rooms) and MAX_ROUNDS.
# Task 5 — Owner: Tal
# Play the dungeon n times and count wins and wipes per room.
def simulate(party, dungeon, n):
    """Input: party (list of players), dungeon (list of rooms), n (number of runs).
    Output: results - results[i] = [wins, wipes, hp_sum] for room i.
    Changes: nothing (every run uses copies)."""
    # TODO: 1. Make results with [0, 0, 0] for each room.
    #       2. Repeat n times: use copy_party and copy_dungeon for every run.
    #       3. In each run, play the rooms in order with combat.fight_room, on the
    #          copies only.
    #       4. On a "win", add 1 to wins and add the party's hp left to hp_sum.
    #       5. On a "wipe", add 1 to wipes and stop this run.
    #       6. Return results.
    return []


# Task 5 — Owner: Tal
# Count how many times each player dies.
def count_deaths(party, dungeon, n):
    """Input: party (list of players), dungeon (list of rooms), n (number of runs).
    Output: deaths - dictionary {player_name: times_died}.
    Changes: nothing (every run uses copies)."""
    # TODO: 1. Make deaths with 0 for each player's name.
    #       2. Repeat n times: use copy_party and copy_dungeon for every run.
    #       3. Play the run with run_dungeon, on the copies only.
    #       4. After the run, add 1 for every player in the copied party with hp 0.
    #       5. Return deaths.
    return {}


# Task 6 — Owner: Tal
# Percent of runs that cleared the whole dungeon.
def pass_percent(results, n):
    """Input: results (from simulate), n (number of runs).
    Output: a number 0-100.
    Changes: nothing."""
    # TODO: Return the percent of runs that cleared the whole dungeon. Decide what
    #       to return when there are no rooms.
    return 0.0


# Task 6 — Owner: Tal
# Percent of runs that wiped in each room.
def wipe_percents(results, n):
    """Input: results (from simulate), n (number of runs).
    Output: list of numbers 0-100, one for each room.
    Changes: nothing."""
    # TODO: Return, for each room, the percent of runs that wiped there.
    return []


# Time complexity: TODO
# Hint: count how many times two percents are compared.
# Use p = number of players.
# Task 6 — Owner: Tal
# Sort the players from most to least at risk.
def sort_by_risk(names, percents):
    """Input: names (list of player names), percents (list of death percents, same order).
    Output: a new list of names, highest percent first.
    Changes: nothing."""
    # TODO: Return the names from the highest percent to the lowest, sorted with
    #       your own selection sort. Do not change the input lists.
    return []


# Task 6 — Owner: Tal
# Name the difficulty from the pass percent.
def difficulty_label(pct):
    """Input: pct (pass percent, 0-100).
    Output: "Easy" (>= 90), "Medium" (70-89), "Hard" (40-69) or "Deadly" (< 40).
    Changes: nothing."""
    # TODO: Return the difficulty label for this pass percent, using EASY, MEDIUM
    #       and HARD.
    return ""
