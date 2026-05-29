# Sten, Sax & Påse!
# Kräver: pip install msvcrt colorama

from msvcrt import getwch
from random import randint
from colorama import init, Fore

init(autoreset=True)

choices = {
    "1": "Rock",
    "2": "Paper",
    "3": "Scissors",
    "R": "Rock",
    "P": "Paper",
    "S": "Scissors"
}

wins = 0
losses = 0
draws = 0
rounds = 0


def show_start_screen():
    print(Fore.CYAN + "\n=== STEN, SAX & PÅSE ===")
    print("1 eller R = Sten")
    print("2 eller P = Påse")
    print("3 eller S = Sax")
    print("N = Nytt spel")
    print("Q = Avsluta")
    print("------------------------")


def get_computer_choice():
    options = ["Rock", "Paper", "Scissors"]
    return options[randint(0, 2)]


def check_winner(player, computer):
    global wins, losses, draws, rounds

    rounds += 1

    if player == computer:
        draws += 1
        print(Fore.YELLOW + "Oavgjort!")
    elif (
        (player == "Rock" and computer == "Scissors") or
        (player == "Paper" and computer == "Rock") or
        (player == "Scissors" and computer == "Paper")
    ):
        wins += 1
        print(Fore.GREEN + "Du vann!")
    else:
        losses += 1
        print(Fore.RED + "Du förlorade!")


def show_score():
    print(Fore.CYAN + f"\nVinster: {wins}")
    print(Fore.RED + f"Förluster: {losses}")
    print(Fore.YELLOW + f"Oavgjort: {draws}")
    print(f"Ronder: {rounds}")


while True:
    show_start_screen()

    while True:
        print("\nVälj: ", end="")
        key = getwch().upper()
        print(key)

        if key == "Q":
            print(Fore.MAGENTA + "\nSpelet avslutas...")
            exit()

        if key == "N":
            wins = 0
            losses = 0
            draws = 0
            rounds = 0
            print(Fore.CYAN + "\nNytt spel startas...")
            break

        if key not in choices:
            print(Fore.RED + "Fel knapp! Försök igen.")
            continue

        player_choice = choices[key]
        computer_choice = get_computer_choice()

        print(f"Du valde: {player_choice}")
        print(f"Datorn valde: {computer_choice}")

        check_winner(player_choice, computer_choice)
        show_score() 