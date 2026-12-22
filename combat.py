# ============================================================
# combat.py - one fight between the party and the monsters of one room.
# Tasks: 1 (creatures and hit check) and 3 (fight in a room)
# Owner: Anna
#
# No turtle in this file. Imports random and heroes only.
# The data shapes (creature, party, room) are explained at the top of data.py.
# The class abilities are explained at the top of heroes.py.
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
# COMBAT RULES
# 1. Rounds: all living players act, then all living monsters.
# 2. Hit: d20 + hit bonus >= target ac.
#    Roll 20 always hits, roll 1 always misses.
# 3. Fixed damage. hp never goes below 0. At 0 hp the creature is out.
# 4. Targets: players hit the monster with the lowest hp.
#    Monsters hit a random living player.
# 5. Fight until one side is fully dead -> "win" or "wipe".
#    Stop after MAX_ROUNDS = 100.
# 6. Party hp carries over to the next room. No healing,
#    except the paladin's Lay on Hands.
# 7. Exact hit chance: (21 - (ac - atk)) / 20,
#    but never below 0.05 or above 0.95.
# ============================================================

import random

import heroes

MAX_ROUNDS = 100


# Task 1 — Owner: Anna
# Make one creature (used for any creature that is not made in heroes.py).
# TODO (Anna): the keys must match the DATA block in data.py: name, cls, hp,
#              max_hp, ac, atk, dmg, heal_used.
def make_creature(name, cls, hp, ac, atk, dmg):
    """Input: name (text), cls (text), hp, ac, atk, dmg (numbers).
    Output: a creature dictionary with all 8 keys; max_hp is the same as hp.
    Changes: nothing."""
    creature = {
        "name": name,
        "cls": cls,
        "hp": hp,
        "max_hp": hp,
        "ac": ac,
        "atk": atk,
        "dmg": dmg,
        "heal_used": False
    }
    return creature


# Task 1 — Owner: Anna
# Roll a 20-sided die. This is the ONLY function in this file that uses random.
def roll_d20():
    """Rolls a d20 dice."""
    return random.randint(1, 20)


# Task 1 — Owner: Anna
# Check if one attack hits (rule 2).
# roll is a parameter, so tests can use fixed numbers instead of random.
# TODO (Anna): the agreed signature is is_hit(roll, atk, bonus, ac). roll must be
#              a parameter, not a call to roll_d20, so tests can pass fixed
#              numbers. tests.py calls it with 4 arguments.
def is_hit(roll, atk, bonus, ac):
    """Input: roll (1-20), atk (attack bonus), bonus (class bonus, e.g. archer +2), ac.
    Output: True if the attack hits, else False.
    Changes: nothing."""
    if roll == 20:
        return True
    elif roll == 1:
        return False
    elif roll + atk + bonus >= ac:
        return True
    else:
        return False


# Task 3 — Owner: Anna
# Pick who gets attacked (rule 4).
# side is who attacks: "players" or "monsters". targets are the other side.
# TODO (Anna): check these cases — the first target is dead; random index must be
#              0..len-1; a dead player must never be chosen; return None if
#              nobody is alive.
def choose_target(side, targets):
    """Input: side ("players" or "monsters"), targets (list of creatures).
    Output: one living creature from targets, or None if all are dead."""
    alive_targets = living_targets(targets)
    if alive_targets == []:
        return None
    chosen_target = None
    if side == "players":                           #  players attack monster with least HP (Health points)
        min_hp = alive_targets[0]["hp"]
        chosen_target = alive_targets[0]
        for monster in alive_targets:
            if monster["hp"] < min_hp:
                min_hp = monster["hp"]
                chosen_target = monster
    else:                                           #monsters attack random alive character
        rnd = random.randint(0,len(alive_targets)-1)
        chosen_target = alive_targets[rnd]

    return chosen_target


def living_targets(targets):
    """Input: targets (list of creatures)
    Output: a list of living creatures in targets."""
    alive = []
    for creature in targets:
        if creature["hp"] > 0:
            alive.append(creature)
    
    return alive




# Task 3 — Owner: Anna
# How much damage one attack deals (rules 2 and 3).
def attack_damage(attacker, target, roll, extra_damage):
    """Input: attacker and target (creatures), roll (1-20), extra_damage (e.g. sneak attack).
    Output: how much damage this attack deals (a number, 0 on a miss).
    Changes: nothing."""
    attacker_atk = attacker["atk"]
    attacker_bonus = heroes.hit_bonus(attacker)
    target_ac = target["ac"]
    if is_hit(roll, attacker_atk, attacker_bonus, target_ac): 
        return attacker["dmg"] + extra_damage
    else: 
        return 0

# Task 3 — Owner: Anna
# Take damage away from one creature (rule 3).
def apply_damage(target, amount):
    """Input: target (creature), amount (how much damage, 0 or more).
    Output: nothing (None).
    Changes: target["hp"] goes down by amount, never below 0."""
    target["hp"] = target["hp"] - amount
    if target["hp"] < 0:
        target["hp"] = 0

# Task 3 — Owner: Anna
# The players' part of one round (rule 1).
def players_turn(party, monsters):
    """Input: party (list of players), monsters (list of monsters).
    Output: nothing (None).
    Changes: hp of the monsters."""
    allive = living_targets(party)
    first_hit = True
    ally_alive = len(allive) > 1
    for player in allive:   
        target = choose_target("monsters", monsters)
        if target == None:
            return None
        roll = roll_d20()
        extra_damage = heroes.sneak_damage(player, first_hit, ally_alive)
        dmg = attack_damage(player, target, roll, extra_damage)
        for i in range(heroes.attacks_per_round(player)):           
            apply_damage(target, dmg)
        first_hit = False




# Task 3 — Owner: Anna
# The monsters' part of one round (rule 1).
def monsters_turn(monsters, party):
    """Input: monsters (list of monsters), party (list of players).
    Output: nothing (None).
    Changes: hp of the players."""
    # TODO: 1. Go over the monsters and skip monsters with hp 0.
    #       2. Pick a player with choose_target("monsters", party).
    #          If it is None, all players are dead: stop.
    #       3. Roll with roll_d20() and get the damage with attack_damage
    #          (extra_damage is 0 for monsters).
    #       4. Give the damage to the player with apply_damage.
    return None


# Task 3 — Owner: Anna
# Fight one room until one side is dead (rules 5 and 6).
def fight_room(party, room):
    """Input: party (list of players), room (room dictionary).
    Output: "win" if all monsters died, "wipe" if all players died.
    Changes: hp of the party and of room["monsters"], heal_used of the paladin."""
    # TODO: 1. Give Lay on Hands back with heroes.reset_heal(party).
    #       2. Repeat for at most MAX_ROUNDS rounds:
    #          a. players_turn. If all monsters are dead, return "win".
    #          b. monsters_turn. If all players are dead, return "wipe".
    #          c. For each paladin in the party, call
    #             heroes.use_lay_on_hands(paladin, party). It checks by itself if
    #             the paladin is alive and has not used it. Do not change hp or
    #             heal_used here.
    #       3. After MAX_ROUNDS rounds, return "wipe".
    return ""
