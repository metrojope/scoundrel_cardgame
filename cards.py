class Cards():
    def __init__(self, suit, value, card_type):
        self.suit = suit
        self.value = value
        self.card_type = card_type
        self.name = self.get_card_name(value, suit)

    def get_card_name(self, value, suit):
        """Converts 1 card's numeric value to its name"""
        # allow numeric values; caller should pass int for numeric values
        if value <= 10:
            return str(value) + " of " + str(suit)

        value_names = {
            11: 'Jack',
            12: 'Queen',
            13: 'King',
            14: 'Ace'
        }

        return value_names.get(value) + " of " + str(suit)
    
    def create_card(suit, value, card_type):
        """Creates a new card as a dictionary."""
        return {
            'suit': suit,
            'value': value,
            'type': card_type,
        }

