## Data structure in python 

'''
list=[1,3,45,6,3,]
list.append([3,4,5,34])
print(list) 
'''
'''
list=[1,2,4,5]
list.insert(9)
print(list)
'''
'''
list=[3,5,6,88,43,9]
list.remove(5)
print(list)
'''
'''
list1=[34,39,74,9,4]
list2=[29,39,8]
list1.extend(list2)
print(list1)
'''


'''
import re
#Check if the string starts with "The" and ends with "Spain":
txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)
if (x):
    print(" oh Yeh ! We have a match!")
else:
    print("No match")
'''
'''
import re
#Check if the string starts with "The" and ends with "Spain":
txt = "The rain Spain"
x = re.search("^The.+Spain$", txt)
if (x):
    print("oh yehhh! We have a match!")
else:
    print("No match")
'''
### guess the number

'''
import random

def guess_the_number():
    print("Welcome to 'Guess the Number'!")
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")

    # Generate a random number between 1 and 100
    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            # Get the player's guess
            guess = int(input(" Konsa sa number ho sakta hai: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Jo bhi sochna aukaat mee 1 se 100 tak.")
            elif guess < number_to_guess:
                print("Bada Kam soch raha hai.")
            elif guess > number_to_guess:
                print(" tu thoda sa , chal thod kam soch .")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    guess_the_number()

'''
  















