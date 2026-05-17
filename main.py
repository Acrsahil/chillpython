words = [
    "ability", "absence", "account", "achieve", "academy", "adapter",
    "adoring", "advance", "adverse", "advisor", "against", "airline",
    "alcohol", "amplify", "another", "apology", "archive", "artwork",

    "balance", "banking", "barrier", "battery", "because", "believe",
    "benefit", "besides", "between", "biology", "brother", "builder",
    "burning",

    "cabinet", "capital", "captain", "careful", "carrier", "caution",
    "central", "century", "channel", "charity", "chicken", "circuit",
    "climate", "closing", "college", "comfort", "company", "connect",
    "contain", "country", "courage", "culture",

    "darling", "dealing", "decimal", "decided", "decline", "default",
    "deliver", "dentist", "desktop", "develop", "diamond", "digital",
    "display",

    "elegant", "element", "elevate", "emotion", "evening", "example",
    "explore",

    "factory", "failure", "feature", "fiction", "freedom",

    "gallant", "gallery", "general", "gesture", "gateway", "glimmer",

    "harvest", "harmony", "history", "housing",

    "journey", "justice",

    "kingdom",

    "library",

    "machine", "natural", "network", "notable",

    "packing", "payment", "reading", "writing"
]

import random

guess_word = words[random.randint(1,101)]


def replace_letter(strs,let,ind):
    if ind < len(strs):
        temp = list(strs)
        temp[ind] = let
        return "".join(temp)
    return strs
    




print("###### Welcome to  Word Guessing Game #######")
print("Guess the letter of the word which has length 7 ")

guess_str = "_ _ _ _ _ _ _"
guess_word_temp = guess_word


user_guess_space = list(guess_word)
user_guess_space = " ".join(user_guess_space)
ans = user_guess_space
total_times = 0

while True:
    total_times+=1

    user_guess = input("Guess the letter: ")

    if user_guess in user_guess_space:
        show_ind = user_guess_space.index(user_guess)
        guess_str = replace_letter(guess_str,user_guess,show_ind)

        print("current state -> ",guess_str)
        user_guess_space = replace_letter(user_guess_space,"*",show_ind)

    else:
        print("Opps You have enter Wrong letter try again!!!")
        print("current state -> ",guess_str)

    if guess_str == ans:
        print(f"Hurray You have Guessed the word correctly in {total_times} !!!!!")
        break



