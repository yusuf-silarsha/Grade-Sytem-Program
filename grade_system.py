# grade_system.py

try:
    # Asking the user to input their score or Mark
    mark = float(input("Enter your score (0-100): "))  
except ValueError:
    print("Invalid input. Please enter a valid number.")
else:
    # Checking if the score is within the valid range
    if 0 <= mark <= 100:
        # Determining the grade based on the Mark
        if mark >= 90:
            Grade = 'A'
        elif mark >= 80:
            Grade = 'B'
        elif mark >= 70:
            Grade = 'C'
        elif mark >= 60:
            Grade = 'D'
        else:
            Grade = 'E'

        # Displaying the grade to the user
        print(f"Your grade is: {Grade}")
    else:
        print("Score must be between 0 and 100.")
        