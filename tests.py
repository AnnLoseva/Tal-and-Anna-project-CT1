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
from combat import make_creature, roll_d20, is_hit, hit_chance
from combat import choose_target, attack_damage, apply_damage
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

    # ---- Tests for Task C1 (written by: Tal) ----
    # w = make_warrior("Bob")
    # assert w["cls"] == "warrior" and w["hp"] == w["max_hp"]
    # assert attacks_per_round(w) == 2
    # assert attacks_per_round(make_archer("A")) == 1   # edge: not a warrior

    # ---- Tests for Task C2 (written by: Tal) ----
    # a = make_archer("Ann")
    # assert a["cls"] == "archer"
    # assert hit_bonus(a) == 2
    # assert hit_bonus(make_monster("goblin")) == 0   # edge: monsters get no bonus

    # ---- Tests for Task C3 (written by: Anna) ----
    # r = make_rogue("Rex")
    # assert sneak_damage(r, True, True) == 7
    # assert sneak_damage(r, False, True) == 0         # not the first hit
    # assert sneak_damage(make_rogue("R"), True, False) == 0   # edge: no ally alive, no bonus

    # ---- Tests for Task C4 (written by: Anna) ----
    # p = make_paladin("Pal")
    # w = make_warrior("War")
    # assert heal_target([p, w]) == None        # edge: nobody is hurt
    # assert use_lay_on_hands(p, [p, w]) == 0 and p["heal_used"] == False   # nobody hurt: not used
    # w["hp"] = 5
    # assert heal_target([p, w]) == w
    # assert heal_amount(w) == 10 and w["hp"] == 5   # pure: nothing changed yet
    # apply_heal(w, 10)
    # assert w["hp"] == 15
    # w["hp"] = w["max_hp"] - 3
    # assert heal_amount(w) == 3                # edge: never above max_hp
    # apply_heal(w, heal_amount(w))
    # assert w["hp"] == w["max_hp"]             # edge: exactly max_hp, not more
    # w["hp"] = 5
    # assert use_lay_on_hands(p, [p, w]) == 10 and w["hp"] == 15
    # assert p["heal_used"] == True
    # assert use_lay_on_hands(p, [p, w]) == 0   # edge: second use in the same room
    # reset_heal([p, w])
    # assert p["heal_used"] == False

    # ---- Tests for Task C1-C4 together (written by: Anna and Tal) ----
    # team = example_party()
    # assert len(team) == 4
    # assert team[0]["cls"] == "warrior" and team[3]["cls"] == "paladin"
    # assert team[1]["heal_used"] == False   # edge: every creature has heal_used

    # ---- Tests for Task 1 (written by: Tal) ----
    # c = make_creature("Orc", "monster", 15, 13, 5, 7)
    # assert c["max_hp"] == 15 and c["heal_used"] == False
    # assert roll_d20() >= 1 and roll_d20() <= 20
    # assert is_hit(10, 5, 0, 15) == True     # 15 >= 15, just enough
    # assert is_hit(9, 5, 2, 15) == True      # archer bonus: 9 + 5 + 2 = 16
    # assert is_hit(1, 20, 0, 5) == False     # edge: roll 1 always misses
    # assert hit_chance(5, 15) == 0.55
    # assert hit_chance(0, 30) == 0.05        # edge: never below 0.05

    # ---- Tests for Task 2 (written by: Anna) ----
    # g = make_monster("goblin")
    # assert g["hp"] == 7 and g["cls"] == "monster"
    # assert make_room(1, 50, [])["w"] == 3   # edge: too small becomes 3
    # grid = place_on_grid(make_room(4, 3, [g]), [make_warrior("W")])
    # assert grid[0][0] == "P" and grid[0][3] == "M"
    # assert grid[2] == [".", ".", ".", "."]  # rows are separate lists
    # assert len(example_dungeon()) == 5

    # ---- Tests for Task 3 (written by: Tal) ----
    # weak = make_monster("goblin")
    # weak["hp"] = 2
    # assert choose_target("players", [make_monster("ogre"), weak]) == weak
    # assert choose_target("players", []) == None   # edge: nobody to hit
    # t = make_monster("ogre")                       # 59 hp
    # assert attack_damage(make_warrior("W"), t, 20, 0) == 9 and t["hp"] == 59   # pure: nothing changed yet
    # assert attack_damage(make_rogue("R"), t, 20, 7) == 14   # 7 + 7 sneak
    # apply_damage(t, 9)
    # assert t["hp"] == 50
    # apply_damage(t, 999)
    # assert t["hp"] == 0                                   # edge: never below 0
    # assert attack_damage(make_warrior("W"), t, 1, 0) == 0 # edge: roll 1 always misses
    # assert fight_room(example_party(), make_room(5, 5, [make_monster("goblin")])) == "win"
    # dead = make_warrior("W")
    # dead["hp"] = 0
    # assert fight_room([dead], make_room(5, 5, [make_monster("goblin")])) == "wipe"   # edge

    # ---- Tests for Task 4 (written by: Anna) ----
    # assert is_valid_int(5, 1, 10) == True
    # assert is_valid_int(None, 1, 10) == False   # edge: Cancel was pressed
    # assert is_valid_int(3.5, 1, 10) == False    # not a whole number

    # ---- Tests for Task 5 (written by: Anna) ----
    # team = example_party()
    # c = copy_party(team)
    # c[0]["hp"] = 0
    # assert team[0]["hp"] == team[0]["max_hp"]   # the original did not change
    # d = example_dungeon()
    # d2 = copy_dungeon(d)
    # d2[0]["monsters"][0]["hp"] = 0
    # assert d[0]["monsters"][0]["hp"] > 0        # the original monsters did not change
    # assert run_dungeon(example_party(), []) == -1   # edge: no rooms
    # assert len(simulate(team, d, 20)) == 5
    # assert count_deaths(team, [], 10)[team[0]["name"]] == 0   # no rooms, nobody dies

    # ---- Tests for Task 6 (written by: Anna) ----
    # assert pass_percent([[10, 0, 100], [6, 4, 30]], 10) == 60.0
    # assert wipe_percents([[10, 0, 100], [6, 4, 30]], 10) == [0.0, 40.0]
    # assert sort_by_risk(["A", "B", "C"], [10, 50, 30]) == ["B", "C", "A"]
    # assert sort_by_risk([], []) == []       # edge: no players
    # assert difficulty_label(90) == "Easy"   # edge: exactly 90
    # assert difficulty_label(39) == "Deadly"

    print("All tests passed")


run_tests()
