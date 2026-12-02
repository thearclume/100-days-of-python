# Write a function called calculate_love_score() that calculates the compatibility between two names.
# 1. Count how many times the letters in the word "TRUE" appear in both names combined.
# 2. Count how many times the letters in the word "LOVE" appear in both names combined.
# 3. Combine the two totals to create a two-digit love score.
# 4. Print the love score.
def calculate_love_score(name1, name2):
    combined_names = (name1 + name2).lower()

    true_count = 0
    love_count = 0

    for letter in "true":
        true_count += combined_names.count(letter)

    for letter in "love":
        love_count += combined_names.count(letter)

    love_score = int(str(true_count) + str(love_count))

    print(love_score)


# Call the function
calculate_love_score("Kanye West", "Kim Kardashian")