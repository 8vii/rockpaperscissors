import random, sys

print('ROCK, PAPER, SCISSORS')

wins = 0
losses = 0
ties = 0
score= 0







while True:
    print('========================================================')
    print('%s Wins, %s Losses, %s Ties' % (wins, losses, ties))
    print('========================================================')
    while True:
        print('Make your move! - [R]ock, [P]aper, [S]cissors, or [Q]uit\n')
        print('Score: ' + str(wins * 100))
        player_input = input('>').strip().lower()
        if player_input == 'q':
            sys.exit()
        if player_input == 'r' or player_input == 'p' or player_input == 's':
            break
        print('Type one of r, p, s, or q.')
        

    if player_input == 'r':
        print('Rock vs..\n')
    elif player_input == 's':
        print('Scissors vs..\n')
    elif player_input == 'p':
        print('Paper vs..\n')

    move_number = random.randint(1, 3)
    if move_number == 1:
        computer_move = 'r'
        print('[ROCK]\n')
    elif move_number == 2:
        computer_move = 's'
        print('[SCISSORS]\n')
    elif move_number == 3:
        print('[PAPER]\n')
        computer_move = 'p'

    if losses == 5:
              
        print("You've lost five times! Try again?")
        print ("Y", "N")
        player_input = input('>')
        if player_input == 'y':
            wins = 0
            ties = 0
            losses = 0
            continue
        elif player_input == 'n': 
            print("See you next time..")
            break
        
    
    beats = {'r': 's', 'p': 'r', 's': 'p'}
    if player_input not in beats:
        print("Invalid move! Enter: r, p, or s")
    elif player_input == computer_move:
        print('***Tie!***')
        ties += 1
    elif beats[player_input] == computer_move:
        print('***You win!***')
        wins += 1
    else:
        print('***You lost..***')
        losses += 1

   
  
  