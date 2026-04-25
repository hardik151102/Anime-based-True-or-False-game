class QuizBrain:

    def __init__(self,list_input):
        self.question_number=0
        self.question_list=list_input
        self.score=0

    def still_has_questions(self,question_bank):
        return len(question_bank)>self.question_number

    def next_method(self):
        current_question=self.question_list[self.question_number]
        self.question_number+=1
        user_answer = input(f"Q{self.question_number}: {current_question.text} (True/False) ")
        self.check_answer(user_answer,current_question.answer)

    def check_answer(self,user_answer,correct_answer):
        if user_answer.lower()==correct_answer.lower():
            print("You nailed it!!")
            self.score+=1
            print(f"Your current score is {self.score}/{self.question_number}")
        else:
            print("aw you got it wrong :c")
        print(f"The correct answer was {correct_answer}")
        print(f"Your current score is {self.score}/{self.question_number}")
        print("\n")