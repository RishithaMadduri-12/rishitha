score = 0

print("Quiz Game")

q1 = input("1. Capital of India? ")
if q1.lower() == "delhi":
    score += 1

q2 = input("2. 5 + 5 = ? ")
if q2 == "10":
    score += 1

q3 = input("3. Python is a programming language (yes/no)? ")
if q3.lower() == "yes":
    score += 1

print("Your Score:", score)
