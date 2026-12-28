import json
import os
from datetime import datetime

CHALLENGE = "#28 – Engage / Student Developer Programs (Microsoft)"
STUDENT = "Aswin Ram D (7376252AL111)"

QUESTIONS = [
    # Section 1: Variables, Data Types & I/O
    {"id": "Q1", "section": "Variables, Data Types & I/O",
     "q": "What is the return type of input() in Python 3?",
     "opts": {"A": "int", "B": "str", "C": "float", "D": "depends on input"},
     "ans": "B", "note": "input() always returns a string in Python 3."},
    {"id": "Q2", "section": "Variables, Data Types & I/O",
     "q": "Which of these is a valid variable name in Python?",
     "opts": {"A": "2nd_var", "B": "my-var", "C": "user_score", "D": "class"},
     "ans": "C", "note": "Identifiers cannot start with a digit, contain hyphens, or be reserved keywords."},
    {"id": "Q3", "section": "Variables, Data Types & I/O",
     "q": "What does bool('') evaluate to in Python?",
     "opts": {"A": "True", "B": "False", "C": "None", "D": "Error"},
     "ans": "B", "note": "An empty string is falsy in Python."},

    # Section 2: Conditions & Loops
    {"id": "Q4", "section": "Conditions & Loops",
     "q": "Which loop is best when you do not know the number of iterations in advance?",
     "opts": {"A": "for", "B": "while", "C": "switch", "D": "range"},
     "ans": "B", "note": "A while loop runs as long as a condition remains True."},
    {"id": "Q5", "section": "Conditions & Loops",
     "q": "What does 'continue' do inside a loop?",
     "opts": {"A": "Exits the loop", "B": "Skips to the next iteration", "C": "Restarts the program", "D": "Does nothing"},
     "ans": "B", "note": "'continue' skips the remaining statements in the current iteration."},
    {"id": "Q6", "section": "Conditions & Loops",
     "q": "What is the output of print(10 % 3)?",
     "opts": {"A": "3", "B": "3.33", "C": "1", "D": "0"},
     "ans": "C", "note": "The modulo operator % returns the remainder (10 mod 3 = 1)."},

    # Section 3: Data Structures & Complexity
    {"id": "Q7", "section": "Data Structures & Complexity",
     "q": "Which data structure follows LIFO (Last-In, First-Out)?",
     "opts": {"A": "Queue", "B": "Stack", "C": "Linked List", "D": "Heap"},
     "ans": "B", "note": "A stack pops the most recently pushed element first."},
    {"id": "Q8", "section": "Data Structures & Complexity",
     "q": "What is the worst-case time complexity of Binary Search on a sorted array?",
     "opts": {"A": "O(n)", "B": "O(log n)", "C": "O(1)", "D": "O(n log n)"},
     "ans": "B", "note": "Binary search halves the search space at each step."},
    {"id": "Q9", "section": "Data Structures & Complexity",
     "q": "Which approach solves 'Two Sum' in O(n) average time?",
     "opts": {"A": "Nested loops", "B": "Hash map / dictionary", "C": "Bubble sort", "D": "Recursion"},
     "ans": "B", "note": "Storing seen values in a hash map allows O(1) complement checks."},

    # Section 4: Problem-Solving Fundamentals
    {"id": "Q10", "section": "Problem-Solving Fundamentals",
     "q": "Which edge case is most important to test for a function computing the average of a list?",
     "opts": {"A": "A list of 5 positive ints", "B": "An empty list []", "C": "A sorted list", "D": "A list of 3 floats"},
     "ans": "B", "note": "An empty list causes ZeroDivisionError unless explicitly handled."},
    {"id": "Q11", "section": "Problem-Solving Fundamentals",
     "q": "Which OOP principle hides internal implementation details and exposes only necessary parts?",
     "opts": {"A": "Inheritance", "B": "Abstraction", "C": "Polymorphism", "D": "Compilation"},
     "ans": "B", "note": "Abstraction simplifies usage by exposing only relevant interfaces."},
    {"id": "Q12", "section": "Problem-Solving Fundamentals",
     "q": "Which HTTP method is normally used to retrieve data from a REST API?",
     "opts": {"A": "POST", "B": "DELETE", "C": "GET", "D": "PUT"},
     "ans": "C", "note": "GET requests fetch resources without modifying server state."},

    # Section 5: Debugging Fundamentals
    {"id": "Q13", "section": "Debugging Fundamentals",
     "q": "What usually causes a 'while count < 5:' loop to run forever?",
     "opts": {"A": "Slow CPU", "B": "Forgetting to update count inside the loop", "C": "Using print()", "D": "Low RAM"},
     "ans": "B", "note": "If the loop variable never changes, the condition stays True indefinitely."},
    {"id": "Q14", "section": "Debugging Fundamentals",
     "q": "Which error occurs when you access index 5 of a list of length 5?",
     "opts": {"A": "KeyError", "B": "ValueError", "C": "IndexError", "D": "TypeError"},
     "ans": "C", "note": "Valid indices for length 5 are 0 through 4."},
    {"id": "Q15", "section": "Debugging Fundamentals",
     "q": "In Git, which command shows modified, staged, and untracked files?",
     "opts": {"A": "git log", "B": "git status", "C": "git push", "D": "git init"},
     "ans": "B", "note": "'git status' displays the current working tree and staging area."}
]

def run_quiz():
    print(f"=== {CHALLENGE} ===")
    print(f"Student : {STUDENT}\n")
    section_scores = {}
    answers = {}
    missed = []
    score = 0

    for item in QUESTIONS:
        sec = item["section"]
        section_scores.setdefault(sec, [0, 0])
        section_scores[sec][1] += 1

        print(f"[{item['id']}] ({sec}) {item['q']}")
        for k, v in item["opts"].items():
            print(f"   {k}) {v}")

        while True:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice in ("A", "B", "C", "D"):
                break
            print("Please enter A, B, C, or D.")

        is_ok = choice == item["ans"]
        answers[item["id"]] = {"chosen": choice, "correct": item["ans"], "ok": is_ok}
        if is_ok:
            score += 1
            section_scores[sec][0] += 1
        else:
            missed.append(f"{item['id']}: chose {choice}, correct {item['ans']} - {item['note']}")
        print()

    pct = round((score / len(QUESTIONS)) * 100, 1)
    ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    os.makedirs("results", exist_ok=True)
    out = {
        "challenge": CHALLENGE,
        "student": STUDENT,
        "timestamp": ts,
        "score": f"{score}/{len(QUESTIONS)}",
        "percentage": pct,
        "sections": {k: f"{v[0]}/{v[1]}" for k, v in section_scores.items()},
        "answers": answers,
        "review_notes": missed,
    }
    with open("results/baseline_result.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print(f"=== {CHALLENGE} ===")
    print(f"Student   : {STUDENT}")
    print(f"Timestamp : {ts}")
    print(f"SCORE     : {score}/{len(QUESTIONS)} ({pct}%)\n")
    print("--- Section Breakdown ---")
    for k, v in section_scores.items():
        print(f"  {k:<32} {v[0]}/{v[1]}")
    print("\n--- Answers ---")
    for i, (qid, info) in enumerate(answers.items(), 1):
        tag = "OK" if info["ok"] else "MISS"
        print(f"  {qid}:{info['chosen']} ({tag})", end="" if i % 5 else "\n")
    if missed:
        print("\n--- Review Notes ---")
        for m in missed:
            print(f"  {m}")
    print("\nSaved to results/baseline_result.json")

if __name__ == "__main__":
    run_quiz()