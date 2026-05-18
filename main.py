from random_word import RandomWords
import random
word = [0]

r = RandomWords()

# Return a single random word


guess_word = r.get_random_word()
print(guess_word)


def replace_letter(strs, let, ind):
    if ind < len(strs):
        temp = list(strs)
        temp[ind] = let
        return "".join(temp)
    return strs


print("###### Welcome to  Word Guessing Game #######")
print(f"Guess the letter of the word which has length {len(guess_word)} ")

tempstr = list(guess_word)

user_guess_space = " ".join(tempstr)
print("This is test str length", len(user_guess_space))

guess_word_temp = guess_word


tempstr = []
for i in user_guess_space:
    if (i >= 'a' and i <= 'z') or (i >= 'A' and i <= 'Z'):
        tempstr.append('_')
    else:
        tempstr.append(i)
guess_str = "".join(tempstr)
print("this is tempstr -> >>>> ", len(guess_str))


ans = user_guess_space
total_times = 0

while True:
    total_times += 1

    user_guess = input("Guess the letter: ")

    if user_guess in user_guess_space:
        show_ind = user_guess_space.index(user_guess)
        guess_str = replace_letter(guess_str, user_guess, show_ind)

        print("current state -> ", guess_str)
        user_guess_space = replace_letter(user_guess_space, "*", show_ind)

    else:
        print("Opps You have enter Wrong letter try again!!!")
        print("current state -> ", guess_str)
        print()

    if guess_str == ans:
        print(
            f"Hurray You have Guessed the word correctly in {total_times} !!!!!")
        break
