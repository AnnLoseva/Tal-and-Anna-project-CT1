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
# TODO (Anna): the agreed signature is is_hit(roll, atk, bonus, ac). roll must be
#              a parameter, not a call to roll_d20, so tests can pass fixed
#              numbers. tests.py calls it with 4 arguments.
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
# TODO (Anna): check these cases — the first target is dead; random index must be
#              0..len-1; a dead player must never be chosen; return None if
#              nobody is alive.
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
# How much damage one attack deals (rules 2 and 3).
def attack_damage(attacker, target, roll, extra_damage):
    """Input: attacker and target (creatures), roll (1-20), extra_damage (e.g. sneak attack).
    Output: how much damage this attack deals (a number, 0 on a miss).
    Changes: nothing."""
    # TODO: 1. Get the attacker's class bonus with heroes.hit_bonus(attacker).
    #       2. Check the hit with is_hit(roll, atk, bonus, ac): atk is from the
    #          attacker, ac is from the target.
    #       3. If it missed, return 0.
    #       4. If it hit, return the attacker's dmg + extra_damage.
    #       Do not change target["hp"] here: apply_damage does that.
    return 0


# Task 3 — Owner: Anna
# Take damage away from one creature (rule 3).
def apply_damage(target, amount):
    """Input: target (creature), amount (how much damage, 0 or more).
    Output: nothing (None).
    Changes: target["hp"] goes down by amount, never below 0."""
    # TODO: 1. Subtract amount from target["hp"].
    #       2. If target["hp"] is now below 0, set it to 0.
    return None


# Task 3 — Owner: Anna
# The players' part of one round (rule 1).
def players_turn(party, monsters):
    """Input: party (list of players), monsters (list of monsters).
    Output: nothing (None).
    Changes: hp of the monsters."""
    # TODO: 1. Go over the party and skip players with hp 0.
    #       2. Each player attacks heroes.attacks_per_round(player) times.
    #       3. For each attack, pick a monster with choose_target("players", monsters).
    #          If it is None, all monsters are dead: stop.
    #       4. Get the extra damage with heroes.sneak_damage. It needs to know if
    #          this player has not hit yet this round, and if another player is alive.
    #       5. Roll with roll_d20() and get the damage with attack_damage
    #          (Archery is already inside it).
    #       6. Give the damage to the monster with apply_damage.
    #       7. If the damage was more than 0, this player has used its first hit.
    return None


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
