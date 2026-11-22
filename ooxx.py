counter = 0

row1 = [' ', ' ', ' ']
row2 = [' ', ' ', ' ']
row3 = [' ', ' ', ' ']


def row(row1, row2, row3):  # 建置九宮格
    print(row1)
    print(row2)
    print(row3)


def user_choice():  # 檢查user input是否合理
    choice = input('Please input the number(0-8)')
    while not choice.isdigit() or int(choice) not in range(0, 10):
        if not choice.isdigit():
            print('Sorry, You enter not valid.')
        else:
            print('You enter not in range.')
        choice = input('Please input the number(1-9)')
    return choice


def getuserOX():  # 當回合是 O or X
    global counter
    OX_list = ['X', 'O']
    counter += 1
    return OX_list[counter % 2]


def winning():  # 判斷誰是贏家
    player_x = False
    player_O = False
    if row1[0] == row1[1] and row1[1] == row1[2] and (" " not in row1[0]):
        if row1[0] == 'X':
            player_x = True
        elif row1[0] == 'O':
            player_O = True
    elif row2[0] == row2[1] and row2[1] == row2[2] and (" " not in row2[0]):
        if row2[0] == 'X':
            player_x = True
        elif row2[0] == 'O':
            player_O = True
    elif row3[0] == row3[1] and row3[1] == row3[2] and (" " not in row3[0]):
        if row3[0] == 'X':
            player_x = True
        elif row3[0] == 'O':
            player_O = True
    elif row1[0] == row2[0] and row2[0] == row3[0] and (" " not in row1[0]):
        if row1[0] == 'X':
            player_x = True
        elif row1[0] == 'O':
            player_O = True
    elif row1[1] == row2[1] and row2[1] == row3[1] and (" " not in row1[0]):
        if row1[1] == 'X':
            player_x = True
        elif row1[1] == 'O':
            player_O = True
    elif row1[2] == row2[2] and row2[2] == row3[2] and (" " not in row1[2]):
        if row1[2] == 'X':
            player_x = True
        elif row1[2] == 'O':
            player_O = True
    elif row1[0] == row2[1] and row2[1] == row3[2] and (" " not in row1[0]):
        if row1[0] == 'X':
            player_x = True
        elif row1[0] == 'O':
            player_O = True
    elif row1[2] == row2[1] and row2[1] == row3[0] and (" " not in row1[2]):
        if row1[2] == 'X':
            player_x = True
        elif row1[2] == 'O':
            player_O = True
    if player_x:
        return 'player_x is winner'
    elif player_O:
        return 'player_O is winner'
    else:
        return 'Game over'


def updateTable(index):  # 更新表格
    if index in range(0, 3) and row1[index] == ' ':
        row1[index] = getuserOX()
    elif index in range(3, 6) and row2[index % 3] == ' ':
        row2[index % 3] = getuserOX()
    elif index in range(6, 10) and row3[index % 3] == ' ':
        row3[index % 3] = getuserOX()
    else:
        print('The space have "O" or "X"')


def startgame():
    while True:
        row(row1, row2, row3)
        choice = user_choice()
        updateTable(int(choice))
        result = winning()
        if result == 'player_x is winner':
            row(row1, row2, row3)
            print('Player_x win!!!')
            return
        elif result == 'player_O is winner':
            print('Player_O win!!!')
            row(row1, row2, row3)
            return
        else:
            print('Game over!!!')


startgame()
