count = 0
row1 = [' ', ' ', ' ']
row2 = [' ', ' ', ' ']
row3 = [' ', ' ', ' ']


def display(row1, row2, row3):
    print(row1)
    print(row2)
    print(row3)


def user_input():
    choice = input('Please input the number(1-9): ')
    while not choice.isdigit() or (int(choice) not in range(1, 10)):
        if not choice.isdigit():
            print('The entered value is invalid!!!')
        else:
            print('The entered value is over the range!!!')
        choice = input('Please input the number(1-9): ')
    return int(choice)


def getooxx():
    global count
    ooxx_list = ['X', 'O']
    count += 1
    return ooxx_list[count % 2]


def update_table(index):
    global row1, row2, row3
    if index in range(1, 4):
        if row1[index - 1] == ' ':
            row1[index - 1] = getooxx()
            return True
        else:
            return False
    elif index in range(4, 7):
        if row2[index % 3 - 1] == ' ':
            row2[index % 3 - 1] = getooxx()
            return True
        else:
            return False
    else:
        if row3[index % 3 - 1] == ' ':
            row3[index % 3 - 1] = getooxx()
            return True
        else:
            return False


def check_win():
    player_1 = False
    player_2 = False
    if (row1[0] == row1[1] and row1[1] == row1[2] and (' ' not in row1[0])):
        if row1[0] == 'X':
            player_2 = True
        elif row1[0] == 'O':
            player_1 = True
    elif (row2[0] == row2[1] and row2[1] == row2[2] and (' ' not in row2[0])):
        if row2[0] == 'X':
            player_2 = True
        elif row2[0] == 'O':
            player_1 = True
    elif (row3[0] == row3[1] and row3[1] == row3[2] and (' ' not in row3[0])):
        if row3[0] == 'X':
            player_2 = True
        elif row3[0] == 'O':
            player_1 = True
    elif (row1[0] == row2[0] and row2[0] == row3[0] and (' ' not in row1[0])):
        if row1[0] == 'X':
            player_2 = True
        elif row1[0] == 'O':
            player_1 = True
    elif (row1[1] == row2[1] and row2[1] == row3[1] and (' ' not in row1[1])):
        if row1[1] == 'X':
            player_2 = True
        elif row1[1] == 'O':
            player_1 = True
    elif (row1[2] == row2[2] and row2[2] == row3[2] and (' ' not in row1[2])):
        if row1[2] == 'X':
            player_2 = True
        elif row1[2] == 'O':
            player_1 = True
    elif (row1[0] == row2[1] and row2[1] == row3[2] and (' ' not in row1[0])):
        if row1[0] == 'X':
            player_2 = True
        elif row1[0] == 'O':
            player_1 = True
    elif (row1[2] == row2[1] and row2[1] == row3[0] and (' ' not in row1[2])):
        if row1[2] == 'X':
            player_2 = True
        elif row1[2] == 'O':
            player_1 = True
    if player_1:
        return 'Player 1 Wins'
    elif player_2:
        return 'Player 2 Wins'
    else:
        return 'no one wins'


def start_game():
    while True:
        display(row1, row2, row3)
        while True:
            choice = user_input()
            if update_table(choice):
                break
            else:
                print('Wrong position to put your choice!!!')
        result = check_win()
        if result == 'Player 1 Wins':
            display(row1, row2, row3)
            print('Player 1 Wins')
            return
        elif result == 'Player 2 Wins':
            display(row1, row2, row3)
            print('Player 2 Wins')
            return
        elif result == 'no one wins' and count == 9:
            display(row1, row2, row3)
            print('Game Over!!!')
            return


start_game()
