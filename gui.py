import tkinter as tk
from tkinter import messagebox
import random

from flashcard import load_vocabulary
from database import create_table, create_table, save_quiz_result, get_quiz_results

vocabulary = load_vocabulary()
create_table()

root = tk.Tk()
root.title("Vocabulary Learning System")
root.geometry("500x450")

current_card= None

quiz_questions=[]
quiz_index=0
quiz_score=0
quiz_window=None
options_button=[]

def start_quiz_gui():
    global quiz_questions, quiz_index, quiz_score, quiz_window

    if len(vocabulary)<4:
        messagebox.showerror("Error", "At least 4 words are needed for quiz!")
        return

    quiz_questions= random.sample(vocabulary, min(5, len(vocabulary)))

    quiz_index=0
    quiz_score=0

    quiz_window=tk.Toplevel(root)
    quiz_window.title("Vocabulary Quiz")
    quiz_window.geometry("450x400")

    show_quiz_question()

def show_quiz_question():
    global option_buttons

    for widget in quiz_window.winfo_children():
        widget.destroy()

    question=quiz_questions[quiz_index]

    tk.Label( quiz_window, text=f"Question {quiz_index + 1} of {len(quiz_questions)}", font=("Arial",14,"bold")).pack(pady=15)

    tk.Label(quiz_window, text=question["word"],font=("Arial",20,"bold")).pack(pady=15)

    tk.Label(quiz_window, text="Choose the correct Bengali meaning:", font=("Arial", 12)).pack(pady=10)

    other_words = [
        word for word in vocabulary
        if word!=question
    ]

    options=random.sample(other_words, 3)
    options.append(question)
    random.shuffle(options)

    option_buttons=[]

    for option in options:
        button=tk.Button(
            quiz_window,
            text=option["meaning"],
            width=25,
            command=lambda selected=option: check_quiz_answer(selected)
        )
        button.pack(pady=5)
        option_buttons.append(button)

def check_quiz_answer(selected):
    global quiz_score

    question= quiz_questions[quiz_index]

    for button in option_buttons:
        button.config(state="disabled")

    if selected["meaning"] == question["meaning"]:
        quiz_score+=1
        result_text="Correct Answer!"
    else:
        result_text="Wrong Answer! Correct: " + question["meaning"]

    tk.Label(
        quiz_window,
        text=result_text,
        font=("Arial",12,"bold")
    ).pack(pady=10)

    tk.Button(
        quiz_window,
        text="Next Question",
        command=next_quiz_question
    ).pack(pady=10)

def next_quiz_question():
    global quiz_index

    quiz_index+=1

    if quiz_index<len(quiz_questions):
        show_quiz_question()
    else:
        total=len(quiz_questions)

        save_quiz_result(quiz_score, total)

        messagebox.showinfo(
            "Quiz Complete",
            f"Your Score: {quiz_score}/{total}\n"
            "Your result has been saved!"
        )
        quiz_window.destroy()



def show_flashcard():
    global current_card

    if not vocabulary:
        messagebox.showerror("Error", "No vocabulary found!")
        return

    current_card = random.choice(vocabulary)

    word_label.config(text=current_card["word"])
    meaning_label.config(text="")
    example_label.config(text="")

def show_meaning():
    if current_card is None:
        messagebox.showinfo("Information", "Click Next Word first!")
        return
    meaning_label.config(text="Meaning: " + current_card["meaning"])
    example_label.config(text="Example: " + current_card["example"])

def show_progress():
    results= get_quiz_results()

    if not results:
        messagebox.showinfo("Progress", "No quiz history found!")
        return

    total= len(results)
    total_score= sum(result[1] for result in results)
    best_score= max(result[1] for result in results)
    average= total_score/total

    messagebox.showinfo("Learning Progress", f"Total Quizzes:{total}\nBest Score: {best_score}\nAverage Score: {average:.2f}")

title_label= tk.Label(root, text="Vocabulary Learning System", font=("Arial", 18, "bold"))
title_label.pack(pady=20)

word_label= tk.Label(root, text="Click Next Word to start", font=("Arial", 20))
word_label.pack(pady=20)


tk.Button(
    root,
    text="Next Word",
    command=show_flashcard
).pack(pady=10)


meaning_label= tk.Label(root, text="", font=("Arial",14))
meaning_label.pack(pady=10)

example_label= tk.Label(root, text="", font=("Arial",11))
example_label.pack(pady=10)

tk.Button(root, text="Show Meaning", command= show_meaning).pack(pady=10)
tk.Button(root, text="View Progress", command= show_progress).pack(pady=10)
tk.Button(
    root,
    text="Start Quiz",
    command=start_quiz_gui
).pack(pady=10)

tk.Button(root, text="Exit", command= root.destroy).pack(pady=10)

root.mainloop()