from database import get_quiz_results, create_table

def show_progress():
    create_table()

    results= get_quiz_results()

    if not results:
        print("No quiz results found!")
        return

    total_quizzes = len(results)
    total_score = 0
    best_score = 0

    print("\n========= LEARNING PROGRESS =========")

    for result in results:

        quiz_id= result[0]
        score= result[1]
        total_questions= result[2]
        quiz_date= result[3]

        total_score+= score

        if score > best_score:
            best_score= score

        print("\nQuiz ID:", quiz_id)
        print("Score:", score, "/", total_questions)
        print("Date:", quiz_date)

        average_score= total_score/total_quizzes

        print("\n========= SUMMARY =========")
        print("Total Quizzes:", total_quizzes)
        print("Best Score:", best_score)
        print("average Score:", round(average_score, 2))


if __name__ == "__main__":
    show_progress()


    



