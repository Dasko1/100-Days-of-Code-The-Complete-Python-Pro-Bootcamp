alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'text' and 'shift_amount' as 2 inputs.

# text = 'hello', shift = 2
def encrypt(original_text, shift_amount):


# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

    cipher_text = ""            # Declare an empty set.

    for letter in original_text:
        # This finds that 'h' is 7th value in alphabet list above & add the shift_amount & save to a variable.
        shifted_position = alphabet.index(letter) + shift_amount
        # The right elements get the letter 'j', shift by two and put it into cipher_text.  Proceed to shift next letter.
        cipher_text += alphabet[shifted_position]

    print(f"Here is the encoded result: {cipher_text}")


# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# Yes: I added another alphabet set into the list 'alphabet'!

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

encrypt(original_text=text, shift_amount=shift)


# The next 14 lines are a Caesar Shift cipher I created that works, but differs from the lesson.
    # x = [text]
    # y = list(''.join(x))
    # word_length = len(y)
    # a = 0
    # z = 0
    #
    # while a < word_length:
    #     for i in y:
    #         a += 1
    #         order = alphabet.index(y[z])
    #         z += 1
    #         order += int(shift)
    #         print(alphabet[order], end='')
