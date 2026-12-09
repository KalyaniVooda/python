#snake and ladder
import random
p1 = input("Enter the player-1:")
p2 = input("Enter the player-2:")

winning_point = 100
p1_sc = 0
p2_sc = 0
snakes = {14:2,35:5,70:38,82:10,96:12,99:28}
ladder = {6:26,16:54,21:81,36:41,48:67,71:94}

while p1_sc < winning_point and p2_sc <winning_point:
    p1_st = input(f"{p1} want to continue the game(y) or (n):")
    if p1_st == 'y':
        p1_dice = random.randint(1,6)
        print(f'{p1}:your dice score:{p1_dice}')
        p1_sc += p1_dice
        if p1_sc in snakes:
            p1_sc = snakes[p1_sc]
            print(f"{p1} :you got bitten by snakes------------\nyour total score: {p1_sc}")
        elif p1_sc in ladder:
            p1_sc = ladder[p1_sc]
            print(f"{p1} :you got ladder**********\nyour total score: {p1_sc}")
        else:
            print(f"{p1} : your total score: {p1_sc}")
        if p1_sc >= winning_point:
            print(f"congrats!!!\n{p1} you win the game")
            break
    else:
        print(f"congrats!!!\n{p2} you win the game")
        break
    p2_st = input(f"{p2} want to continue the game(y) or (n):")
    if p2_st == 'y':
        p2_dice = random.randint(1,6)
        print(f'{p2}:your dice score:{p2_dice}')
        p2_sc += p2_dice
        if p2_sc in snakes:
            p2_sc = snakes[p2_sc]
            print(f"{p2} :you got bitten by snakes------------\nyour total score: {p2_sc}")
        elif p2_sc in ladder:
            p2_sc = ladder[p2_sc]
            print(f"{p2} :you got ladder**********\nyour total score: {p2_sc}")
        else:
            print(f"{p2} : your total score: {p2_sc}")
        if p2_sc >= winning_point:
            print(f"congrats!!!\n{p2} you win the game")
            break
    else:
        print(f"congrats!!!\n{p1} you win the game")
        break
