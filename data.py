# ============================================================
# data.py - monsters, rooms, the example dungeon and the grid.
# Task: 2 (rooms, dungeon, grid)
# Owner: Tal
#
# No turtle in this file. It imports nothing.
# ============================================================
#
# DATA (all files use these shapes)
# - creature: dict {"name", "cls", "hp", "max_hp", "ac", "atk", "dmg", "heal_used"}
#             same keys for players and monsters
#             monsters have cls "monster"
#             heal_used is only used by the paladin (False for everyone else)
#             example: {"name": "Goblin", "cls": "monster", "hp": 7, "max_hp": 7,
#                       "ac": 15, "atk": 4, "dmg": 5, "heal_used": False}
# - party:    list of creature dicts
# - room:     dict {"w", "h", "monsters"}
#             (monsters is a list of creature dicts)
# - dungeon:  list of rooms, in order
# - grid:     list of lists, grid[y][x] is ".", "P" or "M"
# - results:  list of lists, results[i] = [wins, wipes, hp_sum] for room i
# - deaths:   dict {player_name: times_died}
# ============================================================

ROOM_MIN = 3   # smallest room side
ROOM_MAX = 10  # biggest room side


# Task 2 — Owner: Tal
# Make one monster of a known kind.
# TODO example stats:
# goblin hp 7 ac 15 atk 4 dmg 5 | wolf hp 11 ac 13 atk 4 dmg 7
# skeleton hp 13 ac 13 atk 4 dmg 5 | ogre hp 59 ac 11 atk 6 dmg 13
def make_monster(kind):
    """Input: kind ("goblin", "wolf", "skeleton" or "ogre").
    Output: a creature dictionary with cls "monster".
    Changes: nothing."""
    # TODO: Return a new monster of this kind with all 8 keys and cls "monster",
    #       with the stats above. An unknown kind gives a goblin.
    return {}


# Task 2 — Owner: Tal
# Make one room.
def make_room(w, h, monsters):
    """Input: w and h (whole numbers 3-10), monsters (list of creatures).
    Output: a room dictionary with keys w, h, monsters.
    Changes: nothing."""
    # TODO: Return a new room. w and h must end up between ROOM_MIN and ROOM_MAX.
    return {}


# Task 2 — Owner: Tal
# Make a grid of the room: players in the left column, monsters in the right.
def place_on_grid(room, party):
    """Input: room (room dictionary), party (list of players).
    Output: grid - a list of room["h"] rows, each row a list of room["w"] texts.
    Changes: nothing."""
    # TODO: Return the room as a grid (h rows, w cells each): players in the left
    #       column, monsters in the right column, one per row from the top, "."
    #       everywhere else. Creatures that do not fit are left out.
    return []


# Task 2 — Owner: Tal
# A ready dungeon to start with.
def example_dungeon():
    """Input: nothing.
    Output: a list of 5 rooms, from easy to hard.
    Changes: nothing."""
    # TODO: Return a list of 5 example rooms, from easy to hard, with the monsters
    #       above.
    return []
