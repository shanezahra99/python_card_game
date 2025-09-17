
import random

"""
# Name: Shane Zahra
# Student ID: HE8MMTX4PH
# Creation Date: 27/02/2024
# Last Modified: 21/03/2024
# Program: This program allows the user to play a card game against a computer. 
# The Player can select from different suits, pick cards, shuffle the deck, show cards and check for win or loss.
"""

def gameMenu():

    suits = [
        ["♥", "♦", "♣", "♠"],
        ["😈", "💀", "🤡", "👽", "👻"],      # Emoji list https://www.webfx.com/tools/emoji-cheat-sheet/
        ["💛", "🧡", "💚", "💙", "💜", "🤎", "🤍"]
    ]

    divider = "-----------------------"         # Used for quick print of standard lines to guide the usability

    start_game_loop = True      # Start of Initial menu loop prior to selecting suits
    while start_game_loop:

        game_menu_text = ["1 - Start Game", "5 - Exit Game"]
        print(divider)
        print(*game_menu_text, sep="\n")
        print(divider)

        player_input = input("Enter Input: ").replace(' ', '')


        if player_input == '1':
            print(divider)
            for i, suit in enumerate(suits):  # printing the index to guide user selection of suit.
                print(str(i) + ": " + str(suit))
            print(divider)
            suit_selection = input("Game Started, Please Select your suit from one of the options above: ")

            if suit_selection.isdigit() and int(suit_selection) < len(suits):       # Stops input from being greater than amount of game suits
                suit_input = suit_selection
                new_deck = create_deck(values, suits[int(suit_input)])          # Runs create deck and uses the suit_input to make the selection

                game_loop = True        # Start of Main Game loop after selecting suits and creation of the deck.
                while game_loop:

                    game_menu_text = [
                        "1 - Pick a Card", "2 - Shuffle Deck", "3 - Show My Cards",
                        "4 - Check Win or Lose", "5 - Exit"
                    ]

                    print(divider)
                    print("Available Cards")
                    for i, card in enumerate(new_deck):
                        print(card, end="\n" if (i + 1) % 13 == 0 else " ")   # Allows me to use remainders to break up the items on new lines for better visibility.
                    print("")
                    print(divider)
                    print(*game_menu_text, sep="\n")
                    print(divider)
                    player_input = list(input("Enter Input: ").replace(' ', ''))

                    try:
                        player_input = player_input[0]
                    except Exception:
                        print("Input error")

                    print(divider)

                    if player_input == '1':
                        if len(new_deck)  >1:
                            print("Player Picked a card")
                            pick_card(new_deck)
                        else:
                            print("Not enough cards to pick from! Check win or lose!")
                    elif player_input == '2':
                        print("The Deck was shuffled")
                        shuffle_deck(new_deck, suits[int(suit_input)])
                    elif player_input == '3':
                        print("These are the players current cards:")
                        show_cards(player_cards)
                    elif player_input == '4':
                        print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                        if check_result(player_cards, robot_cards, suits[int(suit_input)]):
                            print("Player has won")
                            print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                            game_loop = False
                        else:
                            print("Robot has won")
                            print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                            game_loop = False
                        player_cards.clear()
                        robot_cards.clear()
                    elif player_input == '5':
                        print("Thank you for playing the game")
                        game_loop = False
                        start_game_loop = False

                    else:
                        print("Wrong input")

                    # global rule check to end game after 6 drawn cards
                    if len(player_cards) == 6 or len(robot_cards) == 6:
                        print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                        print("Someone has drawn 6 cards! Checking win or loss!")

                        if check_result(player_cards, robot_cards, suits[int(suit_input)]):  # using int to avoid error
                            print("Player has won!")
                            print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                            game_loop = False
                        else:
                            print("Robot has won!")
                            print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
                            game_loop = False
                        player_cards.clear()
                        robot_cards.clear()

            else:   # catches wrong input for suit selection
                print("Wrong input")

        elif player_input == '5':
            print("Thank you for playing the game")
            start_game_loop = False

        else:   # catches wrong input for initial menu
            print("Wrong input")
            pass




def create_deck(values, suits):
    deck = []
    for suit in suits:  # creates a for loop of suit
        for value in values:  # creates a for loop of value inside the loop of suits
            deck.append(value + suit)  # Each iteration through the array append in a value + a suit
    return deck


def shuffle_deck(deck, suits):

    random.shuffle(deck)
    aces_first_suit = suits[0]
    queen_second_suit = suits[1]
    king_last_suit = suits[-1]

    # puts aces at the beggining after shuffle
    for card in deck:
        if card[0] == 'A' and card[1] == aces_first_suit:
            deck.remove(card)
            deck.insert(0, card)

    # puts the queen in the middle position of the deck
    for card in deck:
        if card[0] == 'Q' and card[1] == queen_second_suit:
            deck.remove(card)
            deck.insert(round((len(deck) + 1) / 2), card)

    #  puts kings at the end after shuffle
    for card in deck:
        if card[0] == 'K' and card[1] == king_last_suit:
            deck.remove(card)
            deck.append(card)

    print("Shuffled Deck")
    for i, card in enumerate(deck):
        print(card, end="\n" if (i + 1) % 13 == 0 else " ")  # Allows me to use remainders to break up the items
    print("")


def pick_card(deck):
    player_drawn_card = random.choice(deck)  # uses the random choice to pick a card from the deck
    deck.remove(player_drawn_card)  # updates deck by removing the drawn card
    player_cards.append(player_drawn_card)

    robot_drawn_card = random.choice(deck)
    deck.remove(robot_drawn_card)
    robot_cards.append(robot_drawn_card)

    print("Drawn Card:", player_drawn_card)
    return player_drawn_card, robot_drawn_card  # returns the drawn card to be used elsewhere

def show_cards(player_cards):
    print(player_cards)

def check_result(player_cards, robot_cards, suits):

    # <--------------- Rule 0 - Checking --------------- >
    # If the robot's cards is empty and player’s card is not empty, the player win.
    if len(player_cards) > 0 and len(robot_cards) == 0:
        return True

    # Player card counting
    player_card_count = {
        'A': 0, '2': 0, '3': 0,
        '4': 0, '5': 0, '6': 0,
        '7': 0, '8': 0, '9': 0,
        '10': 0, 'J': 0, 'Q': 0,
        'K': 0
    }
    player_value_of_cards = 0
    player_suit_count = {}
    # dynamically assign key-value pairs using a loop for the player
    for i, suit in enumerate(suits):  # range(len(suits)) changed to enumerate for cleaner code
        player_suit_count[suit] = 0  # setting 0 to dict value per suit

    # Robot card counting
    robot_card_count = {
        'A': 0, '2': 0, '3': 0,
        '4': 0, '5': 0, '6': 0,
        '7': 0, '8': 0, '9': 0,
        '10': 0, 'J': 0, 'Q': 0,
        'K': 0
    }
    robot_value_of_cards = 0
    robot_suit_count = {}
    # dynamically assign key-value pairs using a loop for the robot
    for i, suit in enumerate(suits):  # range(len(suits)) changed to enumerate for cleaner code
        robot_suit_count[suit] = 0  # setting 0 to dict value per suit


    # <--------------- Rule 1 - Checking --------------- >
    # The player holds the same value card for all the defined suits.

    for card in player_cards:
        if len(card) == 3:  # a length of 3 == a 10 value card.
            player_card_count['10'] += 1
        else:
            player_card_count[card[0]] += 1

    for count in player_card_count.values():
        if count == len(suits):
            print("Player wins with all cards of a kind")
            return True

    for card in robot_cards:
        if len(card) == 3:  # 3 = a 10 value card.
            robot_card_count['10'] += 1
        else:
            robot_card_count[card[0]] += 1

    for count in robot_card_count.values():
        if count == len(suits):
            print("Robot wins with all cards of a kind")
            return False

    # <--------------- Rule 2 - Checking --------------- >
    # The player holds the same value card for all the defined suits -1.
    for count in player_card_count.values():
        if count == len(suits) - 1:
            print("Player wins with all cards of a kind -1")
            return True

    for count in robot_card_count.values():
        if count == len(suits) - 1:
            print("Robot wins with with all cards of a kind -1")
            return False

    # <--------------- Rule 3 - Checking --------------- >
    # The player holds more cards from the suit in position 2 than the robot

    for card in player_cards:
        for suit in player_suit_count.keys():
            if card[-1] == suit[0]:
                player_suit_count[suit[0]] += 1
                continue  # Stops the loop from continuously checking the same card if there is a match

    for card in robot_cards:
        for suit in robot_suit_count.keys():
            if card[-1] == suit[0]:
                robot_suit_count[suit[0]] += 1
                continue  # Stops the loop from continuously checking the same card if there is a match

    if player_suit_count[suits[1]] > robot_suit_count[suits[1]]:
        print("The Player holds more cards in suit position 2")
        return True
    elif player_suit_count[suits[1]] < robot_suit_count[suits[1]]:
        print("The Robot holds more cards in suit position 2")
        return False

    # <--------------- Rule 4 - Checking --------------- >
    # The player holds a higher average of the card’s value than robot.

    if len(player_cards) > 0: # In the case where the player has no cards
        for card in player_cards:
            if card[0] in ['J', 'Q', 'K', 'A']:
                player_value_of_cards += 10
            else:
                player_value_of_cards += int(card[0])
        player_value_of_cards = player_value_of_cards / len(player_cards)
    else:
        player_value_of_cards = 0

    if len(robot_cards) > 0:  # In the case where the player has no cards
        for robot_card in robot_cards:
            if robot_card[0] in ['J', 'Q', 'K', 'A']:
                robot_value_of_cards += 10
            else:
                robot_value_of_cards += int(robot_card[0])
        robot_value_of_cards = robot_value_of_cards / len(robot_cards)
    else:
        robot_value_of_cards = 0

    if player_value_of_cards > robot_value_of_cards:
        print("The player has a higher average hand of cards:", round(player_value_of_cards, 2))
        return True

    elif player_value_of_cards < robot_value_of_cards:
        print("The Robot has a higher average hand of cards:", round(robot_value_of_cards, 2))
        return False

    print("No rules met")
    return False



def play_game():
    gameMenu()


# Using a main to call these variables across functions
if __name__ == "__main__":
    values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    player_cards = []
    robot_cards = []
    play_game()