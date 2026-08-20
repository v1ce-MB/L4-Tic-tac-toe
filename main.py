import random
board = [" "," "," ",
         " "," "," ",
         " "," "," "]
def show():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print('--+---+--')
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print('--+---+--')
    print(f"{board[6]} | {board[7]} | {board[8]}")
def win(p):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in win_conditions:
        if board [a]==board [b]== board[c]== p:
            return True
    return False

p1 = input("choose X or O").upper()
p2 = 'O' if p1 == 'X' else "X"

print('You are', p1)
print('Computer is ',p2)

for turn in range(9):
    show()
    if turn %2 == 0:
        player = p1
        move = int(input('choose a position(1-9)'))-1
        if board[move] != ' ':
            print('That spot is taken')
            continue 
    else :
        player = p2
        empty = [i for i in range (9) if board[i] ==" " ]
        move = random.choice(empty)
        print("Computer chooses", move + 1)
    board[move]= player
    if win(player):
        show()
        print(player ,"Wins")
        break
else :
    show()
    print("its a draw")