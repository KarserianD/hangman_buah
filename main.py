import random
import ascii_art
import random_word

chosen_fruit = random.choice(random_word.fruit)

print(ascii_art.logo)

lives = 8
placeholder = ""
for i in range(len(chosen_fruit)):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letter = []
wrong_letter = []

while not game_over:
    guess = input("Guess the letter : ").lower()

    display = ""

    if guess in wrong_letter or guess in correct_letter:
        print("You've already guess this letter")
    elif guess not in chosen_fruit:
        lives -= 1
        wrong_letter.append(guess)
        print("That's not the right letter, You lose a life")

    if guess in chosen_fruit:
        if guess not in correct_letter:
            correct_letter.append(guess)

    for i in chosen_fruit:
        if i in correct_letter:
            display += i
        else:
            display += "_"
    print(display)
    print(ascii_art.stages[lives])

    if lives == 0:
        game_over = True
        print("Hangman. You Lose!")
        print(f"The right fruit is {chosen_fruit}")

    if display == chosen_fruit:
        game_over = True
        print(f"You guessed all the letter of {chosen_fruit}, You Win!")
