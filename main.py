import random

def new_deck():
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    deck = ranks * 4  # four of each card
    random.shuffle(deck)
    return deck

def card_value(card):
    if card in ["J", "Q", "K"]:
        return 10
    if card == "A":
        return 11
    return int(card)

def hand_total(hand):
    total = sum(card_value(card) for card in hand)
    aces = hand.count("A")
    # An ace counts as 1 instead of 11 if you'd otherwise go over 21
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total

def show_hand(name, hand):
    print(f"{name}: {', '.join(hand)} (total: {hand_total(hand)})")

def play_round():
    deck = new_deck()
    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]

    print("\n--- New round ---")
    print(f"Dealer shows: {dealer[0]}, ?")

    # Player's turn
    while True:
        show_hand("You", player)
        if hand_total(player) > 21:
            print("Bust! You went over 21. Dealer wins.")
            return
        choice = input("Hit or stand? (h/s): ").lower()
        if choice == "h":
            player.append(deck.pop())
        elif choice == "s":
            break
        else:
            print("Please type h or s.")

    # Dealer's turn: draws until 17 or more
    print()
    show_hand("Dealer", dealer)
    while hand_total(dealer) < 17:
        dealer.append(deck.pop())
        print("Dealer hits...")
        show_hand("Dealer", dealer)

    # Decide the winner
    player_total = hand_total(player)
    dealer_total = hand_total(dealer)

    if dealer_total > 21:
        print("Dealer busts! You win!")
    elif player_total > dealer_total:
        print("You win!")
    elif player_total < dealer_total:
        print("Dealer wins.")
    else:
        print("It's a tie.")

print("Welcome to Blackjack!")
while True:
    play_round()
    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break