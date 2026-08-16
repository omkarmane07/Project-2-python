import random
def guess_the_number():
  guesses=0
  You=-1
  computer = random.randint(0,100)
  while(computer!=You):
   guesses+=1
   You = int(input("GUESS THE NUMBER: "))
   if (You>computer):
     print("LOWER NUMBER PLEASE")
   else:
    print("HIGHER NUMBER PLEASE")
  print(f"CONGRATULATION!! \nYOU GUESSED THE NUMBER {computer} IS CORRECT IN {guesses} ATTEMPT")
  

guess_the_number()      
