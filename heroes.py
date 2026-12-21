# ============================================================
# heroes.py - the four player classes and their special abilities.
# Tasks: C1 warrior (Anna), C2 archer (Anna), C3 rogue (Tal), C4 paladin (Tal)
#        example_party: C1-C4 together
#
# This file imports NOTHING. No turtle.
# The creature dictionary is explained at the top of data.py.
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
    # TODO: Return a new warrior with all 8 creature keys. Example stats: hp 30,
    #       ac 16, atk 5, dmg 9.
    return {}


# Task C1 — Owner: Anna
# How many attacks a creature makes in one round (Extra Attack).
def attacks_per_round(creature):
    """Input: creature (dictionary).
    Output: 2 for a warrior, 1 for everyone else.
    Changes: nothing."""
    # TODO: Return how many attacks this creature makes in one round: 2 for a
    #       warrior, 1 for everyone else.
    return 0


# Task C2 — Owner: Anna
# Make an archer.
def make_archer(name):
    """Input: name (text).
    Output: a creature dictionary with cls "archer".
    Changes: nothing."""
    # TODO: Return a new archer with all 8 creature keys. Example stats: hp 24, ac
    #       14, atk 5, dmg 8.
    return {}


# Task C2 — Owner: Anna
# Bonus added to the hit roll (Archery).
def hit_bonus(creature):
    """Input: creature (dictionary).
    Output: ARCHERY_BONUS (2) for an archer, 0 for everyone else.
    Changes: nothing."""
    # TODO: Return the class bonus to the hit roll: 2 for an archer, 0 for
    #       everyone else.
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
# Lay on Hands: heal the living ally with the lowest hp.
def lay_on_hands(paladin, party):
    """Input: paladin (creature), party (list of players, the paladin is in it too).
    Output: how much hp was healed (0 if nothing happened).
    Changes: one ally's hp goes up, paladin["heal_used"] becomes True."""
    # TODO: Lay on Hands: if the paladin is alive and has not used it in this
    #       room, heal the living ally with the lowest hp by 10 (never above
    #       max_hp) and mark it as used. If nobody is hurt, do not use it. Return
    #       how much hp was healed.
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
