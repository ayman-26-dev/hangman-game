import random

words = ("apple", "orange", "banana", "coconut")

hangman = {0 : ("  ",
                "  ",
                "  "),
           1 : (" ° ",
                "  ",
                "  "),
           2 : (" ° ",
                " | ",
                "  "),
           3 : (" ° ",
                "/| ",
                "  "),
           4 : (" ° ",
                "/|\\ ",
                "  "),
           5 : (" ° ",
                "/|\\ ",
                "/ "),
           6 : (" ° ",
                "/|\\ ",
                "/ \\ "),}

def display_man(worog_guesses):
    for line in hangman[worog_guesses]:
        print(line)



def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    worog_guesses = 0
    guessess_lettre = set()
    isrinning = True

    while isrinning:
        display_man(worog_guesses)
        display_hint(hint)
        
        
        gessue = input(" gesse the fruit : ").lower()
        if gessue in answer:
            for i in range(len(answer)):
                if answer[i] == gessue:
                    hint[i]= gessue
        
       
        else: 
            worog_guesses += 1
        
        if worog_guesses == len(hangman)-1:
            display_man(worog_guesses)
            print(f'you lose try again or exit the right answer is {answer} ')
            counnt = input("to continue press c").lower()
            if counnt == "c":
                pass
        if "_" not in hint:
            display_man(worog_guesses)
            display_answer(answer)
            print("you win")
            isrinning = False
        

        
        
        

            
if __name__ == "__main__":
    main()

