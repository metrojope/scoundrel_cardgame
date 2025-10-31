import random
from cards import Cards

class Game():
    def __init__(self):
        self.player_health = 20
        self.dungeon_deck = self.create_dungeon_deck()
        self.graveyard=[]

        self.equipped_weapon = None
        self.last_monster_slain_value = 0

        self.room = []
        self.potion_used_this_turn = False

    def create_dungeon_deck(self):
        """
        Generates and shuffles the full 44-card Scoundrel deck.
        """
        deck =[]

        monster_suits = ["Clubs", "Spades"]

        monster_values = {
            '2':2, '3':3,'4':4, '5':5, '6':6, '7':7, '8':8, '9':9, '10':10, 'Jack':11, 'Queen':12, 'King':13, 'Ace':14
        }

        # Create de 26 monster cards
        for suit in monster_suits:
            for value in monster_values.values():
                deck.append(Cards.create_card(suit, value, "Monster"))

        # Create the 9 weapons and 9 potions
        for value in range(2,11):
            deck.append(Cards.create_card("Hearts", value, "Potion"))
            deck.append(Cards.create_card("Diamonds", value, "Weapon"))

        random.shuffle(deck)

        print(f"Deck created with {len(deck)} cards")
        
        return deck
    
    def draw_new_room(self):
        pass