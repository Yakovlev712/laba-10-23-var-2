def caesar_cipher(text, shift):
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    result = ""

    for letter in text:
        if letter in lowercase:
            letter_index = lowercase.index(letter)
            new_index = (letter_index + shift) % 26
            result += lowercase[new_index]

        elif letter in uppercase:
            letter_index = uppercase.index(letter)
            new_index = (letter_index + shift) % 26
            result += uppercase[new_index]

        else:
            result += letter

    return result
