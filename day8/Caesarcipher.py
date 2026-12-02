
# Caesar Cipher
# A Caesar cipher encrypts or decrypts a message by shifting
# each letter of the alphabet by a certain number of positions.

# Create a list containing all the letters of the alphabet.
alphabet = [letter for letter in 'abcdefghijklmnopqrstuvwxyz']


# Ask the user whether they want to encrypt or decrypt the message.
direction = input(
    "Type 'encode' to encrypt, type 'decode' to decrypt:\n"
)

# Ask the user to enter the message.
# Convert the message to lowercase so it matches our alphabet list.
text = input("Type your message:\n").lower()

# Ask the user how many positions the letters should be shifted.
shift = int(input("Type the shift number:\n"))


# Create a function called encrypt().
# It takes three arguments:
# 1. original_text: The message entered by the user.
# 2. shift_amount: The number of positions to shift letters.
# 3. cipher_direction: Whether to encode or decode the message.

def encrypt(original_text, shift_amount, cipher_direction):

    # Create an empty string to store the encrypted or decrypted message.
    cipher_text = ""

    # If the user chooses to decode, reverse the shift.
    # For example, a shift of 3 becomes -3.
    if cipher_direction == "decode":
        shift_amount *= -1

    # Keep the shift within the range of the alphabet.
    # This allows large shift numbers, such as 30 or 52, to work.
    shift_amount = shift_amount % 26

    # Loop through each character in the original message.
    for letter in original_text:

        # Check whether the character is an alphabet letter.
        # This prevents errors with spaces, numbers, and punctuation.
        if letter in alphabet:

            # Find the position (index) of the current letter.
            # Add the shift amount to calculate the new position.
            shifted_index = alphabet.index(letter) + shift_amount

            # Use % 26 to make the alphabet wrap around.
            # For example, shifting z by 1 gives a.
            new_letter = alphabet[shifted_index % 26]

            # Add the shifted letter to the final message.
            cipher_text += new_letter

        else:
            # If the character is not a letter,
            # keep it unchanged (spaces, punctuation, numbers).
            cipher_text += letter

    # Display the final encrypted or decrypted message.
    print(f"The {cipher_direction}d text is {cipher_text}")


# Call the encrypt() function.
# Pass the user's message, shift number, and direction as arguments.
encrypt(
    original_text=text,
    shift_amount=shift,
    cipher_direction=direction
)
