#Gabriel Ranola
#CIS 261 DeckofCards 02/11/26

import random

# -----------------------------
# Card Class
# -----------------------------
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"


# -----------------------------
# Deck Class
# -----------------------------
class Deck:
    def __init__(self):
        ranks = ["Ace", "2", "3", "4", "5", "6", "7",
                 "8", "9", "10", "Jack", "Queen", "King"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        # Create the full deck of 52 cards
        self.deck = [Card(rank, suit) for rank in ranks for suit in suits]

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        if len(self.deck) > 0:
            return self.deck.pop(0)
        else:
            return None

    def count(self):
        return len(self.deck)


# -----------------------------
# Main Program
# -----------------------------
def main():
    print("Card Dealer\n")

    deck = Deck()
    deck.shuffle()

    while True:
        print(f"Cards remaining: {deck.count()}")
        num = int(input("How many cards would you like to deal? "))

        print()

        for _ in range(num):
            card = deck.deal()
            if card:
                print(card)
            else:
                print("No more cards left in the deck.")
                break

        print(f"\nCards remaining: {deck.count()}\n")

        cont = input("Deal again? (y/n): ").lower()
        if cont != "y":
            break

        print()

    print("\nProgram ended.")


main()