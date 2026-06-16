import random

##Questions and answers for the quiz
Questions = ["Is the sky blue?",
             "What is the capital of France?",
             "How many legs does a spider have?",
             "What is the largest planet in our solar system?",
             "Who wrote 'Romeo and Juliet'?"];
Answers = ["Yes",
           "Paris",
           "8",
           "Jupiter",
           "William Shakespeare"];
user_responses = [];

incorrect_responses = [];

##Shuffle the questions and answers together to ensure they remain paired
combined = list(zip(Questions, Answers))
random.shuffle(combined)
Questions, Answers = zip(*combined)
##Score variable to keep track of the user's score
score = 0;

##Loop through the questions and get the user's answers get score
for i in range(len(Questions)):
    print(Questions[i]);
    user_answer = input(">Your answer: ");
    if user_answer.lower() == Answers[i].lower():  ##Make user answer case-insensitive
        print("Correct!");
        print("");
        score += 1;
    else:
        print(f"Incorrect! The correct answer was: {Answers[i]}");
        print("");
        incorrect_responses.append(i);
    user_responses.append(user_answer);

##Calculate the percentage 
percentage = (score / len(Questions)) * 100;

##Determine the grade based on the percentage
if percentage in range(0,50):
    grade = "Fail";
elif percentage in range(50,70):
    grade = "Pass";
elif percentage in range(70,90):
    grade = "Merit";
elif percentage in range(90,101):
    grade = "Distinction";

##Create a report card
percentage_sign = "%";
report_card = f"""
╔══════════════════════════════════════╗
║              Report Card             ║
╠══════════════════════════════════════╣
║ Score: {score}/{len(Questions):<28}║
║ Percentage: {percentage:.1f}{percentage_sign:<21}║
║ Grade: {grade:<30}║
╚══════════════════════════════════════╝
"""

##Print the report card
print(report_card);

##Track and display which questions the user got wrong, with the correct answers, at the end.
incorrect = len(Questions) - score;

print(f"You got {incorrect} questions wrong. Here are the questions you missed:");
print("");
for index in incorrect_responses:
    print(f"{Questions[index]} - Correct answer: {Answers[index]}");
    print(f"Your answer: {user_responses[index]}");
    print("");