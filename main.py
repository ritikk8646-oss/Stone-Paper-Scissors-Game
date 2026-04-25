import random

def game():
    return



print("Welcome to Rock, Paper, Scissors!(🪨,📄,✂️)")
0=='🪨'
1=='📄'
2=='✂️'

while True:
    print("0=🪨")
    print("1=🗒️")
    print("2=✂️")
    random_number=random.randint(0,2)
    you_choose=int(input("Tell your choice: "))
    computer_choose = random_number
    print(f'Computer choice : {computer_choose}')
     
   

    if you_choose==computer_choose:
        print("It's a tie!")     
    elif you_choose not in [0,1,2]:
        print("Invalid choice!")  
    elif (you_choose == 0 and computer_choose == 2) or (you_choose == 1 and computer_choose == 0) or (you_choose == 2 and computer_choose == 1):
        print("You win!")
    else:
        print("Computer Wins!")   
    play_again=input("Do you want to continue or not?(Yes or No): ") 
    if play_again.lower()=='no':
        print("Thank you for playing! Hope you enjoyed the game.")
        break
game()
