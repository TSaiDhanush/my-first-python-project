import random
import time
import threading
from IPython.display import display

python_questions = [
    ["Which of these is immutable?", "list", "tuple", "set", "dict", "b"],
    ["Which keyword is used to make a function?", "func", "function", "def", "define", "c"],
    ["What is the output of 10 % 3?", "1", "3", "0", "3.33", "a"],
    ["Which method adds an item at the end of a list?", "add()", "insert()", "extend_one()", "append()", "d"],
    ["What is the output of 'hello'[1]?", "h", "e", "l", "o", "b"],
    ["Which block handles an error?", "catch", "error", "except", "final", "c"],
    ["What does range(3) give?", "0, 1, 2", "1, 2, 3", "0, 1, 2, 3", "1, 2", "a"],
    ["Which data type stores key-value pairs?", "list", "tuple", "dict", "set", "c"],
    ["What does len([1, 2, 3]) return?", "3", "2", "4", "6", "a"],
    ["Which symbol starts a comment in Python?", "//", "#", "--", "/*", "b"],
    ["What is the output of 2 ** 3?", "6", "5", "9", "8", "d"],
    ["Which keyword exits a loop early?", "stop", "exit", "break", "skip", "c"],
    ["What does int('5') + 2 give?", "52", "7", "Error", "5", "b"],
    ["Which function reads input from the user?", "input()", "read()", "scan()", "get()", "a"],
    ["What is the type of 3.14?", "int", "str", "double", "float", "d"],
]

sql_questions = [
    ["Which command is used to get data?", "GET", "SELECT", "SHOW DATA", "OPEN", "b"],
    ["Which clause filters rows?", "ORDER BY", "GROUP BY", "WHERE", "SORT", "c"],
    ["Which command adds a new row?", "INSERT INTO", "ADD ROW", "UPDATE", "CREATE", "a"],
    ["Which keyword sorts the result?", "SORT BY", "ARRANGE BY", "GROUP BY", "ORDER BY", "d"],
    ["Which function gives the average?", "MEAN()", "AVG()", "AVERAGE()", "MID()", "b"],
    ["Which key uniquely identifies a row?", "Foreign key", "Common key", "Primary key", "Index key", "c"],
    ["Which clause filters grouped data?", "HAVING", "WHERE", "LIMIT", "DISTINCT", "a"],
    ["Which command changes existing data?", "CHANGE", "MODIFY ROW", "UPDATE", "INSERT", "c"],
    ["Which command removes rows from a table?", "DELETE", "DROP ROW", "ERASE", "CLEAR", "a"],
    ["Which function counts rows?", "TOTAL()", "COUNT()", "SUM()", "NUMBER()", "b"],
    ["Which keyword removes duplicate results?", "UNIQUE", "DIFFERENT", "SINGLE", "DISTINCT", "d"],
    ["Which join returns only matching rows?", "LEFT JOIN", "FULL JOIN", "INNER JOIN", "CROSS JOIN", "c"],
    ["Which operator matches a pattern?", "MATCH", "LIKE", "SAME", "HAS", "b"],
    ["Which command creates a new table?", "CREATE TABLE", "NEW TABLE", "ADD TABLE", "MAKE TABLE", "a"],
    ["Which condition finds empty values?", "= NULL", "== NULL", "= EMPTY", "IS NULL", "d"],
]

TIME_LIMIT = 15
SCORE_FILE = "scores.txt"


def countdown(box, stop):
    for sec in range(TIME_LIMIT, 0, -1):
        box.update({"text/plain": "Time left: " + str(sec) + " sec"}, raw=True)
        if stop.wait(1):
            return
    box.update({"text/plain": "Time up! Press Enter."}, raw=True)


def shuffle_options(q):
    options = q[1:5]                              # copy, so the original stays unchanged
    correct_text = options["abcd".index(q[5])]    # remember the correct answer
    random.shuffle(options)
    new_letter = "abcd"[options.index(correct_text)]
    return [q[0]] + options + [new_letter]


def ask_question(q, number, total):
    print("\nQuestion " + str(number) + " of " + str(total))
    print(q[0])
    for letter, option in zip("abcd", q[1:5]):
        print("  " + letter + ")", option)

    box = display({"text/plain": ""}, raw=True, display_id=True)
    stop = threading.Event()
    timer = threading.Thread(target=countdown, args=(box, stop))
    start = time.time()
    timer.start()

    ans = input("Your answer: ").strip().lower()
    taken = time.time() - start

    stop.set()
    timer.join()

    if taken > TIME_LIMIT:
        return "late"
    return ans


def start_quiz(name, subject, questions):
    score = 0
    wrong = []
    selected = random.sample(questions, 5)

    for number, q in enumerate(selected, start=1):
        q = shuffle_options(q)
        ans = ask_question(q, number, len(selected))
        correct = q[5]

        if ans == correct:
            print("Correct")
            score += 1
        else:
            if ans == "late":
                print("You ran out of time")
            else:
                print("Wrong")
            wrong.append((number, q))

    print("\n", name, "your score is", score, "out of", len(selected))

    if wrong:
        print("\nRevise these:")
        for number, q in wrong:
            right_option = q["abcd".index(q[5]) + 1]
            print("- Q" + str(number) + ".", q[0], "->", right_option)

    with open(SCORE_FILE, "a") as f:
        f.write(name + "," + subject + "," + str(score) + "\n")


def show_scores():
    try:
        with open(SCORE_FILE) as f:
            records = [line.strip().split(",") for line in f]
    except FileNotFoundError:
        print("No scores yet")
        return

    records.sort(key=lambda r: int(r[2]), reverse=True)

    print("\nTop 5 scores")
    for r in records[:5]:
        print(r[0], "|", r[1], "|", r[2])


def main():
    name = input("Enter your name: ").strip()

    while True:
        print("\n----- QUIZ MENU -----")
        print("1. Python quiz")
        print("2. SQL quiz")
        print("3. View top scores")
        print("4. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            start_quiz(name, "Python", python_questions)
        elif choice == "2":
            start_quiz(name, "SQL", sql_questions)
        elif choice == "3":
            show_scores()
        elif choice == "4":
            print("Bye", name)
            break
        else:
            print("Invalid choice")


main()
