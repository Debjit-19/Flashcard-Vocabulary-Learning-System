import sqlite3
import os

def create_table():

    folder="Database_Folder"
    os.makedirs(folder, exist_ok=True)

    connection=sqlite3.connect(os.path.join(folder, "vocabulary.db"))

    cursor=connection.cursor()

    cursor.execute(""" CREATE TABLE IF NOT EXISTS quiz_results (id INTEGER PRIMARY KEY AUTOINCREMENT, score INTEGER NOT NULL,total_questions INTEGER NOT NULL,quiz_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")

    connection.commit()
    connection.close()

def save_quiz_result(score, total_questions):
        connection = sqlite3.connect(os.path.join("Database_Folder", "vocabulary.db"))
        cursor= connection.cursor()

        cursor.execute("INSERT INTO quiz_results (score, total_questions) VALUES (?,?)",(score,total_questions))
        connection.commit()
        connection.close()

def get_quiz_results():
      connection = sqlite3.connect(os.path.join("Database_Folder", "vocabulary.db"))
      cursor= connection.cursor()
      cursor.execute("SELECT * FROM quiz_results")
      results= cursor.fetchall()
      connection.close()
      return results
if __name__ == "__main__":

    create_table()

    