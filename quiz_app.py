score = 0

print("Welcome to the Quiz!")
print("Let's start")

print("First Question")
q1 = input("1. What is the Capital of India? ")
if q1.lower() == "delhi":
    print("Correct")
    score += 1
else:
    print("Wrong")
print("Your score:", score)

print("\nSecond Question")
q2 = input("2. How many states are there in India? ")
if q2 == "28":
    print("Correct")
    score += 1
else:
    print("Wrong")
print("Your score:", score)

print("\nThird Question")
q3 = input("3. How many Union territories are there in India? ")
if q3 == "8":
    print("Correct")
    score += 1
else:
    print("Wrong")

print(f"\nYou got {score} out of 3 questions correct!")
percentage = (score / 3) * 100
print(f"Your score: {percentage}%")
print("Quiz done")
