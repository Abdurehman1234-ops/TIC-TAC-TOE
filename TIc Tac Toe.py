import random

count1 = 0
count2 = 0
count = 0

try:
    print("Choose difficulty mode:")
    print("1. Easy")
    print("2. Normal")
    print("3. Hard")
    n = int(input("Enter Any number between 1,2 and 3 "))
    if n not in [1,2,3]:
        print("Choose only 1,2 and 3")
        exit()
except ValueError :
    print("Enter the correct value :")
    exit()
def board_position():
        print()
        print(board[0], "|", board[1], "|", board[2])
        print("--+---+--")
        print(board[3], "|", board[4], "|", board[5])
        print("--+---+--")
        print(board[6], "|", board[7], "|", board[8])
        print()


def check_winner():
            win_position = [
                [0, 1, 2],
                [3, 4, 5],
                [6, 7, 8],
                [0, 3, 6],
                [1, 4, 7],
                [2, 5, 8],
                [0, 4, 8],
                [2, 4, 6]
            ]


            for pos in win_position:
                if board[pos[0]] == board[pos[1]] == board[pos[2]]:
                    return True

            return False
while True:


    board = [
    "1", "2", "3",
    "4", "5", "6",
    "7", "8", "9"
    ]
    
    choice = random.randint(1,2)
    if (choice == 1):
        current_player ="O"
    elif(choice==2):
        current_player = "X"
    else:
        print("Something Went Wrong")


    while True:
        board_position()
        

        try:

            if current_player == "X":
                position = int(input("Player X, Enter a position (1-9): ")) - 1
                if position < 0 or position > 8:
                    print("Choose a number between 1 and 9.")
                    continue
            else:
                if(n == 1):
                    position = random.randint(0, 8)

                    while board[position] == "X" or board[position] == "O":
                        position = random.randint(0, 8)

                elif(n == 2):
                    chance = random.randint(1,10)
                    if chance >= 7:
                        found = False
                        for i in range(0,9):
                            if (board[i] != "X" and board[i] != "O"):
                                temp = board[i]
                                board[i] = "O"
                                if check_winner():
                                    position = i
                                    found = True
                                board[i] = temp
                            if found:
                                break
                        if not found:
                               for i in range(0,9):
                                    if (board[i] != "X" and board[i] != "O"):
                                        temp = board[i]
                                        board[i] = "X"
                                        if check_winner():
                                            position = i
                                            found = True
                                        board[i] = temp  # ← indent this in
                                    if found:
                                        break
                        if not found:
                                position = random.randint(0,8)
                                while board[position] == "X" or board[position] =="O":
                                    position = random.randint(0,8)
                    else:
                        position = random.randint(0,8)
                        while board[position] == "X" or board[position] =="O":
                            position = random.randint(0,8)
                elif(n == 3):
                        found = False
                        for i in range(0,9):
                            if (board[i] != "X" and board[i] != "O"):
                                temp = board[i]
                                board[i] = "O"
                                if check_winner():
                                    position = i
                                    found = True
                                board[i] = temp
                                if found:
                                    break
                        if not found:
                                for i in range(0,9):
                                    if (board[i] != "X" and board[i] != "O"):
                                        temp = board[i]
                                        board[i] = "X"
                                        if check_winner():
                                            position = i
                                            found = True
                                        board[i] = temp
                                    if found:
                                        break
                        if not found and board[4] == "5":
                                position = 4
                                found = True
                                
                        if not found:
                                corners = [0,2,6,8]
                                for corner in corners:
                                    if board[corner]!="X"and board[corner]!="O":
                                        position = corner
                                        found = True
                                        break
                                
                        if not found:
                                position = random.randint(0,8)
                                while board[position]=="X" or board[position]=="O":
                                    position = random.randint(0,8)
                else:
                    print("Something Went Wrong")
        

            if board[position] == "X" or board[position] == "O":
                print("Position already taken!")
                continue
            if current_player == "O":
                print(f"Computer chooses {position+1}")

            board[position] = current_player
            
            if check_winner():
                board_position()
                print(f"Player {current_player} Wins!")
                if(current_player == "X"):
                    count1+=1
                else:
                    count2+=1
                break

            if ("1" not in board and
                "2" not in board and
                "3" not in board and
                "4" not in board and
                "5" not in board and
                "6" not in board and
                "7" not in board and
                "8" not in board and
                "9" not in board):

                board_position()
                print("It's a Draw!")
                count+=1
                break

            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

        except ValueError:
            print("Please enter a valid number.")
    print(f"player O wins {count2} Games")
    print(f"player X wins {count1} Games")
    print(f"{count} Times Draw")

    choice = input("You want to play another game or not [Y/N]")
    if choice.lower()== "n":
        break
    else:
        continue





