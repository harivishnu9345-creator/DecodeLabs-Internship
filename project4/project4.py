ans_q1 = "Paris"
ans_q2 = "Tiger"
ans_q3 = "Tokyo"
arr = []
score = 0
q1 = input("What is the capital of France? ")
if q1.lower().strip() == ans_q1.lower():
    score += 1
else:
    score += 0
arr.append("Q1: What is the capital of France? \nYour answer: " + q1 + "\nCorrect answer: " + ans_q1)
q2 = input("what is the national animal of India? ")
if q2.lower().strip() == ans_q2.lower():
    score += 1

else:
    score +=0
arr.append("Q2: what is the national animal of India? \nYour answer: " + q2 + "\nCorrect answer: " + ans_q2 + "\n score:" + str(score))
q3 = input("What is the capital of Japan? ")
if q3.lower().strip() == ans_q3.lower():
    score += 1
else:
    score+=0
    
arr.append("Q3: What is the capital of Japan? \nYour answer: " + q3 + "\nCorrect answer: " + ans_q3 + "\n score:" + str(score))
print("Your score is: " + str(score) + "/3")
for question in arr:
    print("Details:")
    print(question)
