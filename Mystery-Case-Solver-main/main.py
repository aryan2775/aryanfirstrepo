"""Mystery Case Solver — main Tkinter interface.

Run this file with: python main.py
Keep all five team modules in the same folder.
"""
import tkinter as tk

from nishant_case_data import CASES
from ankur_interview_manager import InterviewManager
from yuvraj_evidence_manager import EvidenceManager
from harsh_timeline_manager import TimelineManager
from aryan_game_rules import GameRules


BG = "#101820"
PANEL = "#182532"
CARD = "#243545"
LIME = "#b7ef5a"
TEXT = "#e8edf2"
MUTED = "#aebbc6"


class MysteryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mystery Case Solver")
        self.root.geometry("1000x760")
        self.root.minsize(850, 650)
        self.root.configure(bg=BG)

        self.case = None
        self.current_suspect = None
        self.current_answer = ""
        self.notice = ""

        self.interviews = InterviewManager()
        self.evidence = EvidenceManager()
        self.timeline = TimelineManager()
        self.rules = GameRules()

        self._build_header()
        self._build_workspace()
        self._build_footer()
        self.show_case_selection()

    @property
    def score(self):
        return self.rules.score

    def _build_header(self):
        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=24, pady=(15, 8))
        tk.Label(top, text="MYSTERY / INVESTIGATION UNIT",
                 font=("Arial", 11, "bold"), bg=BG, fg=LIME).pack(side="left")
        tk.Label(top, text="BENNETT UNIVERSITY",
                 font=("Arial", 9), bg=BG, fg=MUTED).pack(side="right")

    def _build_workspace(self):
        shell = tk.Frame(self.root, bg=PANEL)
        shell.pack(fill="both", expand=True, padx=22, pady=10)

        self.canvas = tk.Canvas(shell, bg=PANEL, highlightthickness=0)
        scrollbar = tk.Scrollbar(shell, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.content = tk.Frame(self.canvas, bg=PANEL, padx=24, pady=20)
        self.content_window = self.canvas.create_window(
            (0, 0), window=self.content, anchor="nw"
        )
        self.content.bind("<Configure>", self._update_scroll_region)
        self.canvas.bind("<Configure>", self._resize_content)

    def _update_scroll_region(self, _event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _resize_content(self, event):
        self.canvas.itemconfigure(self.content_window, width=event.width)

    def _build_footer(self):
        tk.Label(
            self.root,
            text="3 FICTIONAL CASES  •  COLLECT CLUES  •  QUESTION SUSPECTS  •  SOLVE THE MYSTERY",
            font=("Arial", 8), bg=BG, fg="#788896"
        ).pack(pady=(0, 10))

    def clear(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        self.canvas.yview_moveto(0)

    def heading(self, title, description=""):
        tk.Label(self.content, text=title, font=("Arial", 22, "bold"),
                 bg=PANEL, fg=LIME, anchor="w").pack(fill="x", pady=(0, 7))
        if description:
            tk.Label(self.content, text=description, font=("Arial", 11),
                     bg=PANEL, fg=TEXT, wraplength=850,
                     justify="left").pack(fill="x", anchor="w", pady=(0, 15))

    def section(self, title):
        tk.Label(self.content, text=title, font=("Arial", 12, "bold"),
                 bg=PANEL, fg=LIME, anchor="w").pack(fill="x", pady=(12, 5))

    def text_card(self, title, body, color=CARD):
        card = tk.Frame(self.content, bg=color, padx=14, pady=11)
        card.pack(fill="x", pady=5)
        if title:
            tk.Label(card, text=title, font=("Arial", 11, "bold"),
                     bg=color, fg=LIME, anchor="w").pack(fill="x")
        tk.Label(card, text=body, font=("Arial", 10),
                 bg=color, fg=TEXT, wraplength=820,
                 justify="left", anchor="w").pack(fill="x", pady=(4, 0))

    def button(self, label, command, secondary=False):
        bg = "#35495a" if secondary else LIME
        fg = "white" if secondary else "#17210d"
        tk.Button(self.content, text=label, command=command,
                  font=("Arial", 10, "bold"), bg=bg, fg=fg,
                  activebackground="#d0ff83", activeforeground="#17210d",
                  relief="flat", padx=12, pady=10,
                  cursor="hand2").pack(fill="x", pady=4)

    def show_notice(self, message):
        self.notice = message
        tk.Label(self.content, text=message, font=("Arial", 10, "bold"),
                 bg="#3b3020", fg="#ffe19a", padx=12, pady=9,
                 wraplength=820, justify="left").pack(fill="x", pady=8)

    def show_case_selection(self):
        self.clear()
        self.heading("CHOOSE YOUR CASE",
                     "Choose one mystery to investigate. Each case has its own suspects, clues and solution.")
        for case in CASES:
            self.button(f'CASE {case["number"]}  |  {case["title"]}',
                        lambda selected=case: self.start_case(selected))
        self.text_card("HOW TO PLAY",
                       "Inspect locations to reveal clues, interview suspects using the visible questions, "
                       "review the evidence board and timeline, then make an accusation.")

    def start_case(self, selected_case):
        self.case = selected_case
        self.root.title("Mystery Case Solver | Case " + self.case["number"])
        self.evidence.reset()
        self.interviews.reset()
        self.timeline.reset()
        self.rules.reset()
        self.current_suspect = None
        self.current_answer = ""
        self.show_intro()

    def show_intro(self):
        self.clear()
        self.heading(self.case["title"],
                     self.case["incident"] + ". " + self.case["description"])
        self.text_card("YOUR OBJECTIVE",
                       "Inspect locations, collect evidence, question all five suspects, review the timeline "
                       "and identify who took the " + self.case["object"] + ".")
        self.text_card("CASE RULES",
                       "• Each clue can be collected once.\n"
                       "• Read the visible clue details and compare them with suspect statements.\n"
                       "• Collect at least three clues before making an accusation.\n"
                       "• Clues and first interviews increase your score.")
        self.button("OPEN CASE FILE", self.show_hub)
        self.button("CHOOSE A DIFFERENT CASE", self.show_case_selection, True)

    def show_hub(self):
        self.clear()
        self.heading("INVESTIGATION DESK", "Choose your next action. Your progress is saved.")
        self.text_card("CASE PROGRESS",
                       f'EVIDENCE: {self.evidence.count()}/5     '
                       f'INTERVIEWS: {len(self.interviews.questioned)}/5     POINTS: {self.score}')
        self.button("1. Inspect locations and collect clues", self.show_scenes)
        self.button("2. Interview the suspects", self.show_suspects)
        self.button("3. Review evidence board", self.show_evidence, True)
        self.button("4. Build a timeline", self.show_timeline, True)
        self.button("5. Make final accusation", self.show_accusation)
        self.button("Change case", self.show_case_selection, True)

    def show_scenes(self):
        self.clear()
        self.heading("SCENE INVESTIGATION", "Select a location. The clue descriptions will be shown on screen.")
        for index, scene in enumerate(self.case["scenes"]):
            label = scene[0] + ("  ✓ VISITED" if self.timeline.has_visited(index) else "")
            self.button(label, lambda i=index: self.inspect_scene(i))
        self.button("Back to investigation desk", self.show_hub, True)

    def inspect_scene(self, index):
        self.timeline.mark_scene_visited(index)
        scene = self.case["scenes"][index]
        self.clear()
        self.heading(scene[0].upper(), scene[1])
        for clue_index in scene[2]:
            clue = self.case["clues"][clue_index]
            if clue_index in self.evidence.collected_clues:
                self.text_card("✓ COLLECTED — " + clue["title"],
                               clue["text"] + "\n\nWhat it tells you: " + clue["fact"])
            else:
                self.text_card("AVAILABLE CLUE — " + clue["title"],
                               clue["text"] + "\n\nWhat it may indicate: " + clue["fact"])
                self.button("COLLECT THIS CLUE",
                            lambda n=clue_index, scene_index=index: self.collect_clue(n, scene_index))
        self.button("Return to locations", self.show_scenes, True)
        self.button("Back to investigation desk", self.show_hub, True)

    def collect_clue(self, number, scene_index):
        collected, result = self.evidence.collect(self.case, number)
        if collected:
            self.rules.clue_collected()
            self.inspect_scene(scene_index)
            self.show_notice("Evidence collected: " + result["title"] +
                             "  |  You earned 10 points.")
        else:
            self.inspect_scene(scene_index)
            self.show_notice(str(result))

    def show_suspects(self):
        self.clear()
        self.heading("SUSPECT INTERVIEWS",
                     "Choose a suspect. Their statement and all three questions are displayed on screen.")
        for person in self.case["suspects"]:
            status = "  ✓ INTERVIEWED" if person.name in self.interviews.questioned else ""
            self.button(person.name + status, lambda p=person: self.interview(p))
        self.button("Back to investigation desk", self.show_hub, True)

    def interview(self, person):
        self.current_suspect = person
        self.current_answer = ""
        self.clear()
        self.heading("INTERVIEW: " + person.name,
                     "Role: " + person.role + "     |     Reported location: " + person.location)
        self.text_card("SUSPECT'S STATEMENT", person.statement)
        self.section("ASK A QUESTION")
        for index, question in enumerate(self.interviews.QUESTIONS):
            self.button(f"{index + 1}. {question}",
                        lambda q=index, p=person: self.answer_question(p, q))
        if self.current_answer:
            self.text_card("SUSPECT'S ANSWER", self.current_answer, color="#304638")
        self.button("Back to suspect list", self.show_suspects, True)
        self.button("Back to investigation desk", self.show_hub, True)

    def answer_question(self, person, question):
        answer, first_interview = self.interviews.answer_question(self.case, person, question)
        if answer is None:
            self.interview(person)
            self.show_notice(str(first_interview))
            return
        if first_interview:
            self.rules.first_interview_completed()
        self.current_suspect = person
        self.current_answer = answer
        self.interview_with_answer(person, answer, first_interview)

    def interview_with_answer(self, person, answer, first_interview):
        self.current_suspect = person
        self.clear()
        self.heading("INTERVIEW: " + person.name,
                     "Role: " + person.role + "     |     Reported location: " + person.location)
        self.text_card("SUSPECT'S STATEMENT", person.statement)
        self.section("ASK ANOTHER QUESTION")
        for index, question in enumerate(self.interviews.QUESTIONS):
            self.button(f"{index + 1}. {question}",
                        lambda q=index, p=person: self.answer_question(p, q))
        self.text_card("ANSWER", answer, color="#304638")
        if first_interview:
            self.show_notice("First interview completed: +5 points.")
        self.button("Back to suspect list", self.show_suspects, True)
        self.button("Back to investigation desk", self.show_hub, True)

    def show_evidence(self):
        self.clear()
        self.heading("EVIDENCE BOARD", "All collected clues and their details are listed below.")
        evidence = self.evidence.get_evidence(self.case)
        if not evidence:
            self.text_card("NO EVIDENCE YET", "Inspect the locations and collect clues first.")
        else:
            for number, clue in enumerate(evidence, 1):
                self.text_card(f"EVIDENCE {number}: {clue['title']}",
                               clue["text"] + "\n\nWhat it tells you: " + clue["fact"])
        self.button("Back to investigation desk", self.show_hub, True)

    def show_timeline(self):
        self.clear()
        self.heading("CASE TIMELINE",
                     "Read the events in time order and compare them with suspect statements.")
        for number, event in enumerate(self.timeline.get_events(self.case), 1):
            self.text_card(f"EVENT {number}", event)
        self.text_card("THINK ABOUT IT",
                       "Which suspect's statement conflicts with the timing or evidence?")
        self.button("Back to investigation desk", self.show_hub, True)

    def show_accusation(self):
        self.clear()
        self.heading("FINAL ACCUSATION",
                     "Who do you believe took the " + self.case["object"] + "?")
        if self.evidence.count() < self.rules.MINIMUM_CLUES:
            self.show_notice(f"You have {self.evidence.count()} clue(s). Collect at least three clues first.")
            self.button("Return to investigation desk", self.show_hub)
            return
        self.choice = tk.StringVar(value="")
        for person in self.case["suspects"]:
            tk.Radiobutton(self.content, text=person.name, variable=self.choice,
                           value=person.name, font=("Arial", 11),
                           bg=PANEL, fg="white", selectcolor=CARD,
                           activebackground=PANEL, activeforeground=LIME).pack(anchor="w", pady=5)
        self.button("SUBMIT ACCUSATION", self.check_accusation)
        self.button("Back to investigation desk", self.show_hub, True)

    def check_accusation(self):
        selected = self.choice.get()
        valid, result = self.rules.validate_accusation(selected, self.case, self.evidence.count())
        if not valid:
            self.show_notice(result)
            return
        self.clear()
        correct = self.rules.finish_accusation(selected, self.case)
        if correct:
            title = "CASE SOLVED"
            result_text = "Correct. The evidence identifies " + self.case["culprit"] + "."
        else:
            title = "WRONG ACCUSATION"
            result_text = "The responsible person is " + self.case["culprit"] + ". Review the explanation below."
        self.heading(title, result_text)
        for number, point in enumerate(self.timeline.get_explanation(self.case), 1):
            self.text_card(f"HOW THE EVIDENCE CONNECTS — {number}", point)
        self.text_card("FINAL SCORE", str(self.score))
        self.button("PLAY THIS CASE AGAIN", lambda: self.start_case(self.case))
        self.button("CHOOSE ANOTHER CASE", self.show_case_selection, True)
        self.button("CLOSE GAME", self.root.destroy, True)


if __name__ == "__main__":
    window = tk.Tk()
    game = MysteryGame(window)
    window.mainloop()
