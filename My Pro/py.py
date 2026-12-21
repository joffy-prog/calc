import random

com_choice = random.randint(1,2)


while True:
    print('Enter a number between 1-10:')
    p_choice = int(input('Enter: '))
    
    if p_choice == com_choice:
        print(f'Your choice is: {p_choice} and computer choice is: {com_choice},SO YOU WIN ')
        break   
    
          
    else:
        print(f'Your choice is: {p_choice} and computer is {com_choice},SO TRY AGAIN')
        
    