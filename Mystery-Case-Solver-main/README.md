# Mystery Case Solver

A Python Tkinter desktop investigation game with three fictional mystery cases.

## Run the game
Keep all six Python files in the same folder and run:
```bash
python main.py
```

## Five-member code division

These are real, separate modules imported by `main.py`. The game runs as one application; do not run the individual module files.

1. **Nishant Sharma — `nishant_case_data.py`**
   - `Suspect` class and the three complete case dictionaries.
   - Stores suspects, locations, clues, clue facts, interview answers, timelines and explanations.

2. **Ankur Sharma — `ankur_interview_manager.py`**
   - Interview questions and answer lookup.
   - Checks the selected suspect and tracks which suspects have been interviewed.

3. **Yuvraj Dua — `yuvraj_evidence_manager.py`**
   - Collects clues and prevents duplicate collection.
   - Supplies the collected clues for the evidence board.

4. **Harsh Tyagi — `harsh_timeline_manager.py`**
   - Returns case timeline and explanation.
   - Tracks which investigation scenes have been visited.

5. **Aryan Sinha — `aryan_game_rules.py`**
   - Score values, score updates and reset.
   - Enforces the three-clue minimum and validates final accusations.

`main.py` is the shared Tkinter interface. It imports and uses all five modules.

## Interface improvements
- Clue descriptions and their meaning are shown directly on the scene screen.
- Interview questions remain visible; answers appear inside the game screen.
- Evidence board lists the full text of collected clues.
- No message boxes are used for clue collection or interview answers, so those interactions do not trigger popup alert sounds.
- The main content area is scrollable for smaller screens.

## Notes
The five module files are intended to be imported by `main.py`. Run the complete game using `python main.py`.
