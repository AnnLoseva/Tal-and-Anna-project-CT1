# ============================================================
# tests.py - assert tests for the logic functions (no turtle windows).
# Task: 8 (tests)
# Owner: together - each person tests the OTHER person's code:
#   Tal tests C1, C2, 1, 3 (Anna's code)
#   Anna tests C3, C4, 2, 4, 5, 6 (Tal's code)
#
# How to use:
#   1. When a function works, remove the # in front of its asserts.
#   2. Add your own asserts too.
#   3. Run: python tests.py
#   4. If an assert is wrong, Python stops and shows the line number.
# The asserts marked "edge" test a special case.
# Some asserts use the example stats from heroes.py and data.py.
# If you change those stats, change the numbers here too.
#
# Not tested here:
# - Task 7 (drawing): check it by looking at the screen.
# - is_inside (Task 8) is in main.py. We do not import main.py, because
#   its last line starts the whole program. Check it by clicking.
# ============================================================

from heroes import make_warrior, attacks_per_round, make_archer, hit_bonus
from heroes import make_rogue, sneak_damage, make_paladin
from heroes import heal_target, heal_amount, apply_heal, use_lay_on_hands
from heroes import reset_heal, example_party
from combat import make_creature, roll_d20, is_hit
from combat import living_targets, choose_target, attack_damage, apply_damage
from combat import players_turn, monsters_turn, fight_room
from data import make_monster, make_room, place_on_grid, example_dungeon
from simulation import copy_party, copy_dungeon, run_dungeon, simulate, count_deaths
from simulation import pass_percent, wipe_percents, sort_by_risk, difficulty_label
from ui_input import is_valid_int


# Task 8 — Owner: together
# Run every test section.
def run_tests():
    """Input: nothing.
    Output: nothing (None).
    Changes: nothing (stops with an error if an assert fails)."""
    print("Running tests...")

    
run_tests()
