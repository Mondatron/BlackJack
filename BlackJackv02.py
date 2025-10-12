# Blackjack card game

import random as rand

count = 0
# game variables
suits = ["Hearts", "Clubs", "Spades", "Aces"]
card_types = ["One", "Two", "Three","Four","Five","Six","Seven","Eight","Nine","Ten", "Jack","Queen","King"]
card_values ={"One": 1, "Two": 2, "Three": 3,"Four": 4,"Five": 5,"Six": 6,"Seven": 7,"Eight": 8,
              "Nine": 9,"Ten": 10, "Jack": 10,"Queen": 10,"King": 10}


# card class
class Card:

	def __init__(self, name, suit, value):
		self.name = name
		self.value = value
		self.suit = suit

	def __str__(self):
		return "The " + self.name + " of " + self.suit

# player class
class Player:

	def __init__(self, name):
		self.name = name
		self.hand = []
		self.coins = 100

	def __str__(self):
		return self.name 	

# the deck of cards
class Deck():


	def __init__(self):
		self.deck=[]

		for cd in suits:
			for crd in card_types:
				self.deck.append(Card(crd,cd,1))

	def shuffle_deck(self):
		rand.shuffle(self.deck)

	def deal_card(self):
		return self.deck.pop()		

	#def __str__(self):
	#	for card in self.deck:
	#		return card.name

# check for winner function

# pre-game preparation logic
# players enter names

print("Welcome to BlackJack!!\n")
risposta = input("Would you like to play? Y or N...")

if risposta.lower() == "y":
    print("Cool! Lets Play!")
    game_on = True
else:
    print("Ah nevermind, see you again soon! \nCiao Ciao!\n #######################")
    game_on = False

while game_on:

	# create players
	player1 = input("Player please enter your name: ")
	player1 = Player(player1)
	print(player1.name)
	print(player1.hand)
	print(f"Player 1 is {player1.name} and has {player1.coins} coins!")
	
	player2 = Player("Demon AI")
	print(f"Player 2 is {player2.name} and has {player2.coins} coins!")


	# shuffle the deck
	new_deck = Deck()
	new_deck.shuffle_deck()


	# game logic while true play



	while game_on:

		# deal the cards

		print(len(new_deck.deck))

		player1.hand.append(new_deck.deal_card())
		player1.hand.append(new_deck.deal_card())

		player2.hand.append(new_deck.deal_card())
		player2.hand.append(new_deck.deal_card())

		

		for card in player1.hand:
			print("player 1 card....")
			print(card)
			print("<<")
		
		for card in player2.hand:
			print("player 2 card....")
			print(card)
			print("<<")


		
		print("\n!!\n")
		print(len(new_deck.deck))

		break



	


print("GAME OVER!")

# player 1 goes

# player 2 goes

# check for winner

# player again?



