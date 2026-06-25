import random

word_list = [
    "ocean",
    "lantern",
    "falcon",
    "meadow",
    "crystal",
    "thunder",
    "velvet",
    "compass",
    "harvest",
    "whisper"
]

#randomly choose a word from the word_list and assigning it to a variable called chosen_word, and printing it

chosen_word = random.choice(word_list)
print(chosen_word)

#asking the user to guess a latter and assign their answer to a variable called guess, make it lower case

guess = input("Guess a letter:").lower()

#check if the letter the user guessed is one of the letters in the chosen_word. Print right if it is, else print wrong

for letter in chosen_word:
    if letter == guess:
        print("Right")
    else:
        print("Wrong")