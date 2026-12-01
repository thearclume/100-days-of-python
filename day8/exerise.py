# Create a function called life_in_weeks() that takes your current age as input and calculates how many weeks you have left if you live until 90 years old.
# The output should be in this format:
# You have x weeks left.

def life_in_weeks(age):
    weeks_left = (90 - age) * 52
    print(f"You have {weeks_left} weeks left.")

# Call the function
life_in_weeks(12)