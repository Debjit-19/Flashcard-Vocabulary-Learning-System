from database import create_table, save_quiz_result
from database import save_quiz_result
import random
from flashcard import load_vocabulary

create_table()

def start_quiz(vocabulary):

    if len(vocabulary)<4:
        print("At least 4 words are needed for quiz!")
        return

    score=0
    total_questions= min(5, len(vocabulary))
    
    questions=random.sample(vocabulary,total_questions)
    print("\n========= VOCABULARY QUIZ =========")
    for i,question in enumerate(questions, start=1):
        correct_answer=question["meaning"]
        options= random.sample(vocabulary,4)
        if question not in options:
            options[0]=question

        random.shuffle(options)

        print(f"\nQuestion {i}: {question['word']}")
        print("Choose the correct Bengali meaning:")

        for number, option in enumerate(options, start=1):
            print(number, "-",option["meaning"])

        try:
            answer=int(input("Enter your answer (1-4): "))

            if 1<= answer <=4:
                selected=options[answer-1]

                if selected["meaning"]==correct_answer:
                    print("Correct answer!")
                    score+=1
                else:
                    print("Invalid choice!")
        except ValueError:
            print("Please enter a number!")

    print("\n========= QUIZ RESULT =========")
    print("Your Score:", score,"/", total_questions)

    save_quiz_result(score, total_questions)

    print("Your result has been saved!")

vocabulary= load_vocabulary()

if vocabulary:
    start_quiz(vocabulary)
else:
    print("No vocabulary available!")
    
           