#Create a program that will make the user guess the secret phrase "bringcoffee". The game won't end until the user guesses phrase, but along the way you will help the user.

#Until the user guesses the secret number...

#Obtain a guess
#If they have the right number of letters
#Tell them how many letters they have correct, but in a case-insensitive way
#If they have the wrong numbers of characters, tell them if they have too many or too few

#After they win...

#Congratulate them
#Tell them how many guesses it took
print("Guess the secret phrase")
secret = "bringcoffe"
C = "BRINGCOFFE"
user_input = ''
count = 0
while user_input != secret and user_input != C:
    user_input = input("Guess: ")
    count += 1
    if len(user_input) > 10:
        print("Too many characters")
    elif len(user_input) < 10:
        print("Too few characters")
    elif len(user_input) == 10 and user_input != C and user_input != secret:
        same = 0
        for letter in secret:
            if letter in user_input.lower():
                same += 1
        print("correct letters:",str(same))
print("Correct!")
print("Number of Guesses:",count)



