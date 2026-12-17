import random
random1 = random.randint(1,100)

number = int(input("Guess the Number: "))
guess_counter = 1

while random1 != number: 
    if number < random1:
        new_guess = int(input("Too Low, Guess Again: "))
        guess_counter += 1 
        number = new_guess
    elif number > random1:
        new_guess = int(input("Too High, Guess again: "))
        number = new_guess
        guess_counter += 1 


print("That is the correct number!")
print(f"You guess it in {guess_counter}")