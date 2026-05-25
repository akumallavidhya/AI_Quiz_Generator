import random
import time
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

SCORES_FILE = "scores.txt"
QUESTIONS_FILE = "questions.txt"


def load_questions(selected_level):
    questions = []

    try:
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()

            for line in lines:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    level, question, answer, options = parts

                    if level.lower() == selected_level.lower():

                        questions.append({
                            "question": question,
                            "answer": answer.lower(),
                            "options": options.split(",")
                        })

    except FileNotFoundError:
        print(Fore.RED + "\nquestions.txt file not found.")
        exit()

    return questions


def loading_animation():
    print(Fore.CYAN + "\nInitializing AI Quiz Generator", end="")

    for _ in range(5):
        time.sleep(0.4)
        print(".", end="", flush=True)

    print("\n")


def save_score(username, score, total):

    percentage = (score / total) * 100

    with open(SCORES_FILE, "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now()}|{username}|Score: {score}|Total: {total}|Percentage: {percentage:.2f}\n"
        )


def show_leaderboard():

    print(Fore.MAGENTA + "\n" + "=" * 85)
    print("                               LEADERBOARD")
    print("=" * 85)

    leaderboard = []

    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as file:

            lines = file.readlines()

            for line in lines:

                data = line.strip().split("|")

                if len(data) == 5:

                    date_time = data[0]
                    username = data[1]

                    score = int(data[2].replace("Score: ", ""))
                    total = int(data[3].replace("Total: ", ""))
                    percentage = float(
                        data[4].replace("Percentage: ", "")
                    )

                    leaderboard.append(
                        (username, score, total, percentage, date_time)
                    )

        leaderboard.sort(key=lambda x: x[3], reverse=True)

        print(
            f"{'Rank':<6}"
            f"{'Name':<20}"
            f"{'Score':<12}"
            f"{'Percentage':<15}"
            f"{'Date & Time'}"
        )

        print("-" * 85)

        rank = 1

        for user in leaderboard[:10]:

            print(
                f"{rank:<6}"
                f"{user[0]:<20}"
                f"{str(user[1]) + '/' + str(user[2]):<12}"
                f"{str(round(user[3], 2)) + '%':<15}"
                f"{user[4]}"
            )

            rank += 1

    except FileNotFoundError:
        print("No leaderboard data available yet.")

    print("=" * 85)


def display_result(score, total):

    percentage = (score / total) * 100

    print(Fore.CYAN + "\n" + "=" * 50)
    print("               QUIZ RESULT")
    print("=" * 50)

    print(f"Final Score : {score}/{total}")
    print(f"Percentage  : {percentage:.2f}%")

    if percentage >= 80:
        print(Fore.GREEN + "Performance : Excellent")

    elif percentage >= 60:
        print(Fore.YELLOW + "Performance : Good")

    elif percentage >= 40:
        print(Fore.BLUE + "Performance : Average")

    else:
        print(Fore.RED + "Performance : Needs Improvement")

    print("=" * 50)


def start_quiz():

    loading_animation()

    print(Fore.GREEN + "=" * 60)
    print("              WELCOME TO AI QUIZ GENERATOR")
    print("=" * 60)

    username = input("\nEnter your name: ")

    print("\nSelect Difficulty Level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("\nEnter choice: ")

    if choice == "1":
        level = "easy"

    elif choice == "2":
        level = "medium"

    else:
        level = "hard"

    questions = load_questions(level)

    random.shuffle(questions)

    score = 0
    question_number = 1

    for q in questions:

        print(Fore.CYAN + "\n" + "-" * 50)
        print(f"Question {question_number}")
        print("-" * 50)

        print(Fore.WHITE + q["question"])

        options = q["options"]

        random.shuffle(options)

        option_labels = ["A", "B", "C", "D"]

        answer_map = {}

        for i in range(len(options)):
            print(f"{option_labels[i]}. {options[i]}")
            answer_map[option_labels[i]] = options[i].lower()

        start_time = time.time()

        user_choice = input(
            Fore.YELLOW + "\nEnter option (A/B/C/D): "
        ).upper()

        end_time = time.time()

        total_time = end_time - start_time

        # Timer Feature
        if total_time > 15:
            print(Fore.RED + "Time Up! Question Skipped.")
            question_number += 1
            continue

        if user_choice in answer_map:

            selected_answer = answer_map[user_choice]

            if selected_answer == q["answer"]:
                print(Fore.GREEN + "Correct Answer!")
                score += 1

            else:
                print(Fore.RED + "Wrong Answer!")
                print(
                    Fore.GREEN +
                    f"Correct Answer: {q['answer']}"
                )

        else:
            print(Fore.RED + "Invalid Option!")

        question_number += 1
        time.sleep(1)

    display_result(score, len(questions))

    save_score(username, score, len(questions))

    print(Fore.GREEN + "\nScore saved successfully!")

    show_leaderboard()

    print(Fore.CYAN + "\nThank you for using AI Quiz Generator")


if __name__ == "__main__":
    start_quiz()