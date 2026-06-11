import random

#Secret number between 1 and 50
secret_number = random.random(1,50)

attempts = 0
max_attempts = 5

print("Guess the serect number (1 to 50)")
print("You have five chances!")

while attempts < max_attempts:
    guess = int(input("Enter your guess:  "))
    attempts += 1
    
    if guess == secret_number:
        print("congratulation! you have won")
        
        difference = abs(secret_number - guess)
        
        if difference > 20:
            print("icecold!")
        elif difference > 10:
            print("cold")
        elif difference > 5:
            print("warm")
        else:
            print("hot")
            
    #show remaining lives as hearts
    remaining_lives = max_attempts - attempts
    print("Lives left:",end=" ")
    for i in range (remaining_lives):
        print("wow!",end=" ")
        print()
    else:
        print("\n game over!")
        print("the secret number was : ", secret_number)
        
     