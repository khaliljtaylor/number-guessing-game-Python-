import random

def play_game():
    num = random.randint(0,100)
    attempt = 1
    try:
        x = int(input("Guess a number between 0-100: "))
    except:
        print("Invalid input")
    while x != num:
        if x > num:
            print("Too high")
        elif x < num:
            print("Too low")
        attempt+=1
        try:
            x = int(input("Guess a number between 0-100: "))
        except:
            print("Invalid input")
    print("Correct!")
    print("number of attempts: ", attempt)
    return attempt

def play_multiple_games():

    numofgames = int(input("How many games do you want to play: "))
    attempts_list = []

    for i in range (numofgames):
        print(f"\nGame {i+1}")
        attempts = play_game()
        attempts_list.append(attempts)

    return attempts_list

 

def print_stats(attempts_list):

    total_games = len(attempts_list)
    avg_attempts = sum(attempts_list)/ total_games
    best = min(attempts_list)
    worst = max(attempts_list)

    print("\n------Stats-----")
    print("Total number of games: ", total_games)
    print("Average attempts: ", avg_attempts)
    print("Best (minimum attempts): ", best)
    print("Worst (maximum attempts): ", worst)

 

def main():
    attemptlist = play_multiple_games()
    print_stats(attemptlist)

main()