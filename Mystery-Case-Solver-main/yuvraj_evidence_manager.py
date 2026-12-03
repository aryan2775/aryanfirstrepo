"""Yuvraj Dua — clue collection, duplicate prevention, and evidence board data."""

class EvidenceManager:
    def __init__(self):
        self.collected_clues = []

    def collect(self, case, clue_index):
        if not isinstance(clue_index, int) or not 0 <= clue_index < len(case["clues"]):
            return False, "Invalid clue selection."
        if clue_index in self.collected_clues:
            return False, "This clue has already been collected."
        self.collected_clues.append(clue_index)
        return True, case["clues"][clue_index]

    def get_evidence(self, case):
        return [case["clues"][index] for index in self.collected_clues]

    def count(self):
        return len(self.collected_clues)

    def reset(self):
        self.collected_clues.clear()
