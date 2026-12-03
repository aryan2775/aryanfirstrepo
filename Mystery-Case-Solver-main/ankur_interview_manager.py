"""Ankur Sharma — interview questions, answers, and interview tracking."""

class InterviewManager:
    QUESTIONS = [
        "Where were you around the incident time?",
        "Did you have a disagreement with anyone?",
        "Do you know anything about the missing item?"
    ]

    def __init__(self):
        self.questioned = []

    def get_statement(self, suspect):
        return suspect.statement

    def answer_question(self, case, suspect, question_index):
        if suspect.name not in [person.name for person in case["suspects"]]:
            return None, "This person is not a suspect in the selected case."
        if question_index not in range(len(self.QUESTIONS)):
            return None, "Choose a valid interview question."
        first_interview = suspect.name not in self.questioned
        if first_interview:
            self.questioned.append(suspect.name)
        answer = case["answers"][suspect.name][question_index]
        return answer, first_interview

    def reset(self):
        self.questioned.clear()
