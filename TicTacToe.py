import random
game_over=False
A="|  1  |  2  |  3  |\n"
B="|  4  |  5  |  6  |\n"
C="|  7  |  8  |  9  |\n"
D="\n-------------------\n"
board="\n"+A+D+B+D+C+"\n"
score=0
user_set=set()
opp_set=set()
uni_set={"1","2","3","4","5","6","7","8","9"}
win_case=[
    {"1","2","3"},
    {"4","5","6"},
    {"7","8","9"},
    {"1","4","7"},
    {"2","5","8"},
    {"3","6","9"},
    {"1","5","9"},
    {"3","5","7"}
]
def medium(win_case, uni_set, user_set, opp_set):
    for cat in uni_set:
        for pattern in win_case:
            if pattern.issubset(opp_set | {cat}):
                return cat
    for cat in uni_set:
        for pattern in win_case:
            if pattern.issubset(user_set | {cat}):
                return cat

    return random.choice(list(uni_set))
def easy(uni_set):
    opp_c_num=random.choice(list(uni_set))
    return opp_c_num
def hard(user_set, opp_set, uni_set):
    _, move = minimax(user_set, opp_set, uni_set, True)
    return move
def evaluation(user_set,opp_set,uni_set):
    for pattern in win_case:
        if pattern.issubset(opp_set):
            return -1
    for pattern in win_case:
        if pattern.issubset(user_set):
            return 1
    if not uni_set:
        return 0
    return None
def minimax(user_set, opp_set, uni_set, bot_turn):
    score = evaluation(user_set, opp_set, uni_set)
    if score is not None:
        return score, None
    if bot_turn: 
        best_score = 2
        best_move = None
        for move in uni_set:
            new_opp = opp_set | {move}
            new_uni = uni_set - {move}
            score, _ = minimax(user_set, new_opp, new_uni, False)
            if score < best_score:
                best_score = score
                best_move = move
        return best_score, best_move
    else: 
        best_score = -2
        best_move = None
        for move in uni_set:
            new_user = user_set | {move}
            new_uni = uni_set - {move}
            score, _ = minimax(new_user, opp_set, new_uni, True)
            if score > best_score:
                best_score = score
                best_move = move
        return best_score, best_move



 ## Main Program starts here 
 

while True:
    user_symbol=input("Do you want Circle 'O' (You move first) or Cross 'X': (AI moves first)").upper().strip()
    if user_symbol=="O" or user_symbol=="X":
        print("you chose ",user_symbol)
        if(user_symbol=="O"):
            ai_symbol="X"
            user_turn=True
        else:
            ai_symbol="O"
            user_symbol="X"
            user_turn=False
        break
    else:
        print("Invalid input!!")
        continue
print(board)
while True:
    diff_no=input('choose your difficulty...\n "1" for easy\n "2" for medium\n "3" for hard (plays perfect)\n')
    if(diff_no=="1"):
        print("you chose easy difficulty")
        break
    if(diff_no=="2"):
        print("you chose medium difficulty")
        break
    if(diff_no=="3"):
        print("you chose hard difficulty")
        break
    else:
        print("Choose valid difficulty option")
        continue
 
while not game_over:
        if user_turn:
            print(board)
            c_num=input("Where do you want to place next step?\n")
            if c_num not in uni_set:
                print("enter valid option.")
                continue
            print("chose the position:",c_num)
            user_set.add(c_num)
            uni_set.remove(c_num)
            board=board.replace(c_num,user_symbol)
            print(board)
            print("Your next step was ",c_num)
            user_turn=False
            for pattern in win_case:
                if pattern.issubset(user_set):
                    print("You Won!!!")
                    game_over=True
                    break
        if not user_turn:
            if game_over:
                break
            if not uni_set:
                        print("The game is over.")
                        game_over=True
                        break
            while True:
                if diff_no=="1":
                    temp_opp_c_num=easy(uni_set)
                    break
                elif diff_no=="2":
                    temp_opp_c_num=medium(win_case,uni_set,user_set,opp_set)
                    break
                elif diff_no=="3":
                    temp_opp_c_num=hard(user_set, opp_set, uni_set)
                    break
                else:
                    if not uni_set:
                        print("The game is over.")
                        game_over=True
                        break
                    print("enter a valid option")
                    continue
            if game_over:
                break
            opp_c_num=temp_opp_c_num
            board=board.replace(opp_c_num,ai_symbol)
            opp_set.add(opp_c_num)
            print(board)
            print("your opponent chose ",opp_c_num)
            uni_set.remove(opp_c_num)
            for pattern in win_case:
                if pattern.issubset(opp_set):
                    print("You Lost...")
                    game_over=True
                    break
            user_turn=True
        if not game_over and not uni_set:
            print("the game was a draw")
            game_over=True
            break
        if game_over:
            print("the game ended")
            break
 