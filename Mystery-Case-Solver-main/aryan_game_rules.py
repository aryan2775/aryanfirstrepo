"""Aryan Sinha — score tracking, validation, and accusation rules."""

class GameRules:
    MINIMUM_CLUES = 3
    CLUE_POINTS = 10
    FIRST_INTERVIEW_POINTS = 5
    CORRECT_ACCUSATION_POINTS = 30

    def __init__(self):
        self.score = 0

    def clue_collected(self):
        self.score += self.CLUE_POINTS

    def first_interview_completed(self):
        self.score += self.FIRST_INTERVIEW_POINTS

    def validate_accusation(self, selected_name, case, clue_count):
        if not selected_name:
            return False, "Select a suspect first."
        if clue_count < self.MINIMUM_CLUES:
            return False, "Collect at least three clues before accusing."
        valid_names = [suspect.name for suspect in case["suspects"]]
        if selected_name not in valid_names:
            return False, "Select a suspect from this case."
        return True, selected_name == case["culprit"]

    def finish_accusation(self, selected_name, case):
        correct = selected_name == case["culprit"]
        if correct:
            self.score += self.CORRECT_ACCUSATION_POINTS
        return correct

    def reset(self):
        self.score = 0
