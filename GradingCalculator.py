# Grading Calculator
print("Welcome to your grading calculator! We'll help equate your numbered score to a letter grade.")
# Accept Input Score
score = int(input("What percent did you score on your assignment?"))

# Calculate what the input score equates to (accounting for invalid inputs as well)
while score > 100 or score < 0:
    print("You've entered a number higher than the maximum score.")
    score = int(input("What percent did you score on your assignment?"))

if score >= 90:
    print("You got an A! Congratulations on your success!")

elif score <= 89 and score >= 80:
    print("You got a B! There are some improvements you can make to get an A next time, but excellent job!")

elif score < 80 and score >= 70:
    print("You got a C.")

elif score < 70 and score >= 64:
    print("You got a D.")

elif score <= 64:
    print("You got an F. You should contact your professor to get feedback on your assignment.")
