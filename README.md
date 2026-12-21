# Dungeon Ledger

Dungeon Ledger is a D&D dungeon difficulty calculator. You choose a party of
heroes (warrior, archer, rogue, paladin, each with a special ability) and a
dungeon made of rooms full of monsters. The program plays through the dungeon
many times with simple d20 rules: the party's hp carries over from room to
room, and only the paladin can heal. Then it shows how often each room kills
the party, a difficulty label (Easy, Medium, Hard or Deadly) and which heroes
die most often. Everything is drawn with Python's `turtle`.

## How to run

```bash
python main.py
```

## How to test

```bash
python tests.py
```

## Files

- `heroes.py`: the four classes and their abilities (abilities are at the top)
- `combat.py`: dice, hits and the fight in one room (combat rules are at the top)
- `data.py`: monsters, rooms, example dungeon, grid (data shapes are at the top)
- `simulation.py`: many runs, percents, sorting, difficulty
- `ui_input.py`: turtle dialogs for input
- `ui_draw.py`: turtle drawing
- `main.py`: starts the program and handles clicks
- `tests.py`: assert tests (each person tests the other's code)

## Tasks

| Task | What | File | Owner | Reviewer (day 4) |
|------|------|------|-------|------------------|
| C1 | Warrior | heroes.py | Anna | Tal |
| C2 | Archer | heroes.py | Anna | Tal |
| C3 | Rogue | heroes.py | Tal | Anna |
| C4 | Paladin | heroes.py | Tal | Anna |
| 1 | Creatures and hit check | combat.py | Anna | Tal |
| 2 | Rooms, dungeon, grid | data.py | Tal | Anna |
| 3 | Fight in a room | combat.py | Anna | Tal |
| 4 | Safe input | ui_input.py | Tal | Anna |
| 5 | Dungeon run and simulation | simulation.py | Tal | Anna |
| 6 | Summary and difficulty | simulation.py | Tal | Anna |
| 7 | Turtle screens | ui_draw.py | Anna | Tal |
| 8 | Integration, docs, tests | main.py, tests.py | together | together |
