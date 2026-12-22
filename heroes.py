# ============================================================
# heroes.py - the four player classes and their special abilities.
# Tasks: C1 warrior (Anna), C2 archer (Anna), C3 rogue (Tal), C4 paladin (Tal)
#        example_party: C1-C4 together
#
# This file imports NOTHING. No turtle.
# The creature dictionary is explained at the top of data.py.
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
#
# CLASS ABILITIES
# - warrior - Extra Attack: attacks 2 times per round.
# - archer  - Archery: +2 to the hit roll.
# - rogue   - Sneak Attack: +7 damage on the FIRST hit of each round,
#             only if at least one other party member is alive.
# - paladin - Lay on Hands: once per room, at the end of a round, heals the
#             living ally with the lowest hp by 10 (never above max_hp).
#             Resets at the start of each room.
# ============================================================

ARCHERY_BONUS = 2   # archer: added to the hit roll
SNEAK_BONUS = 7     # rogue: extra damage
HEAL_AMOUNT = 10    # paladin: Lay on Hands


# Task C1 — Owner: Anna
# Make a warrior.
def make_warrior(name):
    """Input: name (text).
    Output: a creature dictionary with cls "warrior".
    Changes: nothing."""
    warrior = {
        "name": name, 
        "cls": "warrior",
        "hp": 30, 
        "max_hp": 30, 
        "ac": 16, 
        "atk": 5, 
        "dmg": 9,
        "heal_used": False}
    return warrior


# Task C1 — Owner: Anna
# How many attacks a creature makes in one round (Extra Attack).
def attacks_per_round(creature):
    """Input: creature (dictionary).
    Output: 2 for a warrior, 1 for everyone else.
    Changes: nothing."""
    if creature["cls"] == "warrior":
        return 2
    else:
        return 1


# Task C2 — Owner: Anna
# Make an archer.
def make_archer(name):
    """Input: name (text).
    Output: a creature dictionary with cls "archer".
    Changes: nothing."""
    archer = {
            "name": name, 
            "cls": "archer",
            "hp": 20, 
            "max_hp": 20, 
            "ac": 13, 
            "atk": 6, 
            "dmg": 13,
            "heal_used": False}
    return archer


# Task C2 — Owner: Anna
# Bonus added to the hit roll (Archery).
def hit_bonus(creature):
    """Input: creature (dictionary).
    Output: ARCHERY_BONUS (2) for an archer, 0 for everyone else.
    Changes: nothing."""
    if creature["cls"] == "archer":
        return ARCHERY_BONUS
    else:
        return 0


# Task C3 — Owner: Tal
# Make a rogue.
def make_rogue(name):
    """Input: name (text).
    Output: a creature dictionary with cls "rogue".
    Changes: nothing."""
    # TODO: Return a new rogue with all 8 creature keys. Example stats: hp 22, ac
    #       14, atk 6, dmg 7.
    return {}


# Task C3 — Owner: Tal
# Extra damage from Sneak Attack.
def sneak_damage(creature, first_hit_this_round, ally_alive):
    """Input: creature (dictionary), first_hit_this_round (True/False), ally_alive (True/False).
    Output: SNEAK_BONUS (7) or 0.
    Changes: nothing."""
    # TODO: Return the Sneak Attack damage: 7 for a rogue on its first hit of the
    #       round when another party member is alive, otherwise 0.
    return 0


# Task C4 — Owner: Tal
# Make a paladin.
def make_paladin(name):
    """Input: name (text).
    Output: a creature dictionary with cls "paladin" and heal_used False.
    Changes: nothing."""
    # TODO: Return a new paladin with all 8 creature keys and heal_used False.
    #       Example stats: hp 28, ac 17, atk 5, dmg 9.
    return {}


# Task C4 — Owner: Tal
# Lay on Hands, step 1: who needs healing the most.
def heal_target(party):
    """Input: party (list of players, the paladin is in it too).
    Output: the living ally with the lowest hp who is hurt (hp < max_hp), or None.
    Changes: nothing."""
    # TODO: 1. Start with no target (None).
    #       2. Go over the party. Skip players who are dead (hp 0) or not hurt
    #          (hp equal to max_hp).
    #       3. Remember the player with the lowest hp.
    #       4. Return that player, or None if nobody was found.
    return None


# Task C4 — Owner: Tal
# Lay on Hands, step 2: how much hp the target gets.
def heal_amount(target):
    """Input: target (creature).
    Output: how much hp to heal (a number), never more than the target is missing.
    Changes: nothing."""
    # TODO: 1. Find how much hp is missing: max_hp - hp.
    #       2. Return the smaller number: HEAL_AMOUNT or the missing hp.
    return 0


# Task C4 — Owner: Tal
# Lay on Hands, step 3: give the hp to the target.
def apply_heal(target, amount):
    """Input: target (creature), amount (how much hp, from heal_amount).
    Output: nothing (None).
    Changes: target["hp"] goes up by amount."""
    # TODO: 1. Add amount to target["hp"].
    return None


# Task C4 — Owner: Tal
# Lay on Hands: the whole ability, made from the three functions above.
def use_lay_on_hands(paladin, party):
    """Input: paladin (creature), party (list of players, the paladin is in it too).
    Output: how much hp was healed (0 if nothing happened).
    Changes: one ally's hp goes up, paladin["heal_used"] becomes True."""
    # TODO: 1. If the paladin is dead or heal_used is True, return 0.
    #       2. Find who to heal with heal_target(party). If it is None, return 0
    #          (heal_used stays False).
    #       3. Get the amount with heal_amount(target).
    #       4. Heal with apply_heal(target, amount).
    #       5. Set paladin["heal_used"] to True.
    #       6. Return the amount.
    return 0


# Task C4 — Owner: Tal
# Give Lay on Hands back. Call this at the start of every room.
def reset_heal(party):
    """Input: party (list of players).
    Output: nothing (None).
    Changes: "heal_used" becomes False for every creature in party."""
    # TODO: Make Lay on Hands available again for everyone in the party.
    return None


# Task C1-C4 — Owner: together
# A ready party to start with.
def example_party():
    """Input: nothing.
    Output: a list [warrior, archer, rogue, paladin].
    Changes: nothing."""
    # TODO: Return a ready party: a warrior, an archer, a rogue and a paladin, in
    #       this order.
    return []
