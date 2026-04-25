from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
question_bank=[]

for i in question_data:
    question_text=i["question"]
    question_answer=i["correct_answer"]
    quest=Question(question_text,question_answer)
    question_bank.append(quest)

a=QuizBrain(question_bank)
while a.still_has_questions(question_bank):
    a.next_method()

print(f"You've completed the quiz!! \nYour final score is {a.score} / {a.question_number}")
