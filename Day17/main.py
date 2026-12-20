from question_model import Question_Model
from data import question_data
from quiz_brain import QuizBrain
length_dit = len(question_data)
question_bank = []
for i in question_data:
        question = i["text"]
        answer = i["answer"]
        new_question = Question_Model(question, answer)
        question_bank.append(new_question)
# for i in question_bank:
    # print(i.text, i.answer)

quiz = QuizBrain(question_bank)
quiz.next_question()

while quiz.still_has_questions():
        quiz.next_question()

