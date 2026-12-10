import random
import csv
import os

def load_vocabulary():
    words=[]

    file_path= os.path.join("data", "vocabulary.csv")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader=csv.DictReader(file)

            for row in reader:
              words.append(row)
        return words

    except FileNotFoundError:
        print("Vocabulary file not found!")
        return[]

    print("Program Started!")

vocabulary = load_vocabulary()

print("Function Called!")

print("Total words:", len(vocabulary))

for word in vocabulary:
    print(word["word"], "-", word["meaning"])

def show_flashcard(vocabulary):
    if not vocabulary:
        print("No vocabulary available!")
        return
    card= random.choice(vocabulary)

    print("\n============= FLASHCARD =============")
    print("English Word:", card["word"])

    input("\nPress Enter to see the meaning...")

    print("Bengali Meaning:", card["meaning"])
    print("Example:", card["example"])
    print("Difficulty:", card["level"])

if __name__ == "__main__":

    vocabulary = load_vocabulary()

    print("Total words:", len(vocabulary))

    if vocabulary:
        while True:
            show_flashcard(vocabulary)

            choice = input("\nLearn another word? (y/n): ")

            if choice.lower() == "n":
                print("Thank you for learning!")
                break
    else:
        print("No vocabulary available!")

           
            


        
