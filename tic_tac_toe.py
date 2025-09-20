import os

# PLAYER [0] -> x
# PLAYER [1] -> o

PLAYER = 0
MOVE_COUNT = 0
LAST_MOVE = ()
BOARD = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def reset_board():
    global BOARD, MOVE_COUNT, PLAYER

    PLAYER = 0
    MOVE_COUNT = 0
    BOARD = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

def print_board():
    clear_screen()
    
    print("        1     2     3")

    i = 1
    for row in BOARD:
        print(f"  {i}  | ",  "  |  ".join(row))
        i += 1

def user_input():
    global PLAYER, BOARD, LAST_MOVE, MOVE_COUNT
    
    print(f"PLAYER [{PLAYER}]")
    
    try:
        cood = input("(row, column) >>> ").split(",")
        
        row = int(cood[0].strip()) - 1
        col = int(cood[1].strip()) - 1

        # Check if row or column number is correct
        if row not in range(3) or col not in range(3):
            raise Exception
        
    except KeyboardInterrupt:
        print("------------------ PROGRAM EXIT ------------------")
        exit()
        
    except Exception:
        print("Invalid format or row/column number")
        user_input()


    pos = BOARD[row][col]
    LAST_MOVE = (row, col) # Set last move
    MOVE_COUNT +=1

    # Check if already marked
    if pos == "x" or pos == "o":
        print("Already marked")
        user_input()

    # Mark character according to player
    if PLAYER == 0:
            BOARD[row][col] = "x"
            PLAYER = 1
    else:
            BOARD[row][col] = "o"
            PLAYER = 0


def check_for_victory():
    global LAST_MOVE, MOVE_COUNT

    row = LAST_MOVE[0]
    col = LAST_MOVE[1]
    
    # Row-wise check
    if BOARD[row][0] == BOARD[row][1] == BOARD[row][2] == "x":
        print_board()
        print("----------------- PLAYER [0] Won! ----------------")
        return True
    elif BOARD[row][0] == BOARD[row][1] == BOARD[row][2] == "o":
        print_board()
        print("----------------- PLAYER [1] Won! ----------------")
        return True
    
    # Column-wise check
    if BOARD[0][col] == BOARD[1][col] == BOARD[2][col] == "x":
        print_board()
        print("----------------- PLAYER [0] Won! ----------------")
        return True
    elif BOARD[0][col] == BOARD[1][col] == BOARD[2][col] == "o":
        print_board()
        print("----------------- PLAYER [1] Won! ----------------")
        return True
    
    # Diagonal check
    """
    1,1 Right Down
    3,1 Right Up
    1,3 Left Down
    3,3 Left Up
    2,2 Left & Down
    """
    if LAST_MOVE == (0,0) or LAST_MOVE == (2,2):
        if BOARD[0][0] == BOARD[1][1] == BOARD[2][2] == "x":
            print_board()
            print("----------------- PLAYER [0] Won! ----------------")
            return True
        elif BOARD[0][0] == BOARD[1][1] == BOARD[2][2] == "o":
            print_board()
            print("----------------- PLAYER [1] Won! ----------------")
            return True
        
    if LAST_MOVE == (2,0) or (0,2):
        if BOARD[2][0] == BOARD[1][1] == BOARD[0][2] == "x":
            print_board()
            print("----------------- PLAYER [0] Won! ----------------")
            return True
        elif BOARD[2][0] == BOARD[1][1] == BOARD[0][2] == "o":
            print_board()
            print("----------------- PLAYER [1] Won! ----------------")
            return True
        
    if LAST_MOVE == (1,1):
        if BOARD[0][0] == BOARD[1][1] == BOARD[2][2] == "x" or BOARD[0][0] == BOARD[1][1] == BOARD[2][2] == "o":
            print_board()
            print("----------------- PLAYER [0] Won! ----------------")
            return True
        elif BOARD[2][0] == BOARD[1][1] == BOARD[0][2] == "x" or BOARD[2][0] == BOARD[1][1] == BOARD[0][2] == "o":
            print_board()
            print("----------------- PLAYER [1] Won! ----------------")
            return True

    # Check for draw
    if MOVE_COUNT == 9:
        print_board()
        print("-------------------- GAME DRAW -------------------")
        return True

if __name__ == "__main__":

    # Main game loop
    while True:
        print_board()
        user_input()
        
        victory = check_for_victory()
        if not victory:
            continue
        
        a = int(input("Play again? YES [0], NO [1]\n>>> "))
        if a == 1:
            print("------------------ PROGRAM EXIT ------------------")
            break
        reset_board()
