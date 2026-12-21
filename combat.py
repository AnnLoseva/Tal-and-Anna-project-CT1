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
def make_creature(name, cls, health_points, armor_class, attack, damage):
    """Make creature. 
    Input - Name, Class, Health Points, Armor Class, Attack, Damage.
    Output - Dictionary with creature's stats and alive status"""
    hero = {
        "name": name,
        "cls": cls,
        "health_points": health_points,
        "armor_class": armor_class,
        "attack": attack,
        "damage": damage,
        "alive": True,
        "healUsed": False
    }
    return hero


# Task 1 — Owner: Anna
# Roll a 20-sided die. This is the ONLY function in this file that uses random.
def roll_d20():
    """Rolls a d20 dice."""
    return random.randint(1, 20)


# Task 1 — Owner: Anna
# Check if one attack hits (rule 2).
# roll is a parameter, so tests can use fixed numbers instead of random.
def is_hit(attack_bonus, ac):
    """Checks if attack hits, based on roll and armor class. 
    Input: attack bonus of attacker, armor class of target."""
    if roll_d20 == 20:
        return True
    elif roll_d20 == 1:
        return False
    elif roll_d20 + attack_bonus >= ac:
        return True
    else:
        return False



# Task 1 — Owner: Anna
# Exact chance that one attack hits (rule 7).
def hit_chance(atk, ac):
    """Input: atk (attack bonus), ac (target armor class).
    Output: a number between 0.05 and 0.95.
    Changes: nothing."""
    # TODO: Return the exact hit chance by rule 7, never below 0.05 or above 0.95.
    return 0.0


# Task 3 — Owner: Anna
# Pick who gets attacked (rule 4).
# side is who attacks: "players" or "monsters". targets are the other side.
def choose_target(side, targets):
    """Input: side ("players" or "monsters"), targets (list of creatures).
    Output: one living creature from targets, or None if all are dead."""
    if side == "players":
        if targets[0]["hp"] > 0:
            minHP = targets[0]["hp"]
            chosen_target = targets[0]
        for monster in targets:
            if monster["hp"] > 0:
                if monster["hp"] < minHP:
                    minHP = monster["hp"]
                    chosen_target = monster
    else:
        rnd = random.randint(1,len(targets))
        if targets[rnd]["hp"] > 0:
            chosen_target = targets[rnd]


    return chosen_target







# Task 3 — Owner: Anna
# One attack (rules 2 and 3).
def attack(attacker, target, roll, extra_damage):
    """Input: attacker and target (creatures), roll (1-20), extra_damage (e.g. sneak attack).
    Output: True if the attack hit, False if it missed.
    Changes: on a hit, target["hp"] goes down."""
    # TODO: Make one attack by rules 2 and 3, with the attacker's class hit bonus.
    #       On a hit, the target loses dmg + extra_damage hp (never below 0).
    #       Return True if it hit.
    return False


# Task 3 — Owner: Anna
# The players' part of one round (rule 1).
def players_turn(party, monsters):
    """Input: party (list of players), monsters (list of monsters).
    Output: nothing (None).
    Changes: hp of the monsters."""
    # TODO: Every living player attacks the monsters, with their class abilities:
    #       Extra Attack, Archery and Sneak Attack.
    return None


# Task 3 — Owner: Anna
# The monsters' part of one round (rule 1).
def monsters_turn(monsters, party):
    """Input: monsters (list of monsters), party (list of players).
    Output: nothing (None).
    Changes: hp of the players."""
    # TODO: Every living monster attacks one player (rule 4).
    return None


# Task 3 — Owner: Anna
# Fight one room until one side is dead (rules 5 and 6).
def fight_room(party, room):
    """Input: party (list of players), room (room dictionary).
    Output: "win" if all monsters died, "wipe" if all players died.
    Changes: hp of the party and of room["monsters"], heal_used of the paladin."""
    # TODO: Fight one room by the combat rules. Lay on Hands resets at the start.
    #       Each round: players act, monsters act, then the paladin may use Lay on
    #       Hands. Return "win" or "wipe". Reaching MAX_ROUNDS counts as "wipe".
    return ""
