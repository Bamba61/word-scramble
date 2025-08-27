import requests
import random

apiurl = "https://random-word-api.herokuapp.com/word?length=5"
response = requests.get(apiurl)
data = response.json() 
theword = random.choice(data)


def sep_let(): ## seperates the letters 
    global let_coll
    let_coll = []
    for i in theword:
        let_coll.append(i)
    
    


def scrmbl():  ## scrambles the letters and makes new word
    new_word = ""
    while len(new_word) != 5:
        new_let = random.choice(let_coll)
        new_word += new_let
    print("Your word is: " + new_word)
        

def main(): ## Keeps track of guesses and tries
    count = 0
    scrmbl()
    while True:
        guess = input("Enter a word: ")
        count += 1
        if len(guess) > len(theword):
            print("Too Many Letters, Try Again.")
        elif len(guess) < len(theword):
            print("Too Little Letters, Try Again.")
        if count == 6:
            print("The word was: " + theword)
            break
    if guess == theword:
        print("Ding!, Ding!, Ding!")
sep_let()
main()


        




