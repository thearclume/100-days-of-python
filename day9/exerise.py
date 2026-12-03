# You have access to a database of student_scores in the format of a dictionary. The keys in student_scores are the names of the students, and the values are their exam scores.

# Write a program that converts their scores into grades.

# By the end of your program, you should have a new dictionary called student_grades that contains student names as keys and their assessed grades as values.

# Do not modify the existing student_scores dictionary.

# Scoring criteria:
# - Scores 91–100: Grade = "Outstanding"
# - Scores 81–90: Grade = "Exceeds Expectations"
# - Scores 71–80: Grade = "Acceptable"
# - Scores 70 or lower: Grade = "Fail"



student_scores = {
    "Harry": 81,
    "Ron": 78,
    "Hermione": 99,
    "Draco": 74,
    "Neville": 62,
}

# Create an empty dictionary to store the grades
student_grades = {}

# Loop through each student in the student_scores dictionary
for student in student_scores:

    # Get the student's score
    score = student_scores[student]

    # Assign the appropriate grade based on the score
    if score >= 91:
        student_grades[student] = "Outstanding"

    elif score >= 81:
        student_grades[student] = "Exceeds Expectations"

    elif score >= 71:
        student_grades[student] = "Acceptable"

    else:
        student_grades[student] = "Fail"

# Display the final student grades dictionary
print(student_grades)
