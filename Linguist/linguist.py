class User:
    def __init__(self, id, name, email, password):
        self.id = id
        self.name = name
        self.email = email
        self.password = password


class Deck:
    def __init__(self, id, name, user_id):
        self.id = id
        self.name = name
        self.user_id = user_id


class Card:
    def __init__(self, id, user_id, word, translation, tip):
        self.id = id
        self.user_id = user_id
        self.word = word
        self.translation = translation
        self.tip = tip


users = {}
decks = {}
cards = {}

_user_id_counter = 1
_deck_id_counter = 1
_card_id_counter = 1


def user_create(name, email, password):
    """Creates a new user and returns the User object."""
    global _user_id_counter
    user = User(_user_id_counter, name, email, password)
    users[_user_id_counter] = user
    _user_id_counter += 1
    return user


def user_get_by_id(user_id):
    """Retrieves a user by their ID and returns the User object."""
    return users.get(user_id)


def user_update_name(user_id, name):
    """Updates the name of a user and returns the User object."""
    user = users.get(user_id)
    if user:
        user.name = name
    return user


def user_change_password(user_id, old_password, new_password):
    """Changes the password of a user and returns True if successful, else False."""
    user = users.get(user_id)
    if user and user.password == old_password:
        user.password = new_password
        return True
    return False


def user_delete_by_id(user_id):
    """Deletes a user by their ID and returns True if successful, else False."""
    if user_id in users:
        del users[user_id]
        return True
    return False


def deck_create(name, user_id):
    """Creates a new deck belonging to a user and returns the Deck object."""
    global _deck_id_counter
    deck = Deck(_deck_id_counter, name, user_id)
    decks[_deck_id_counter] = deck
    _deck_id_counter += 1
    return deck


def deck_get_by_id(deck_id):
    """Retrieves a deck by its ID and returns the Deck object."""
    return decks.get(deck_id)


def deck_update(deck_id, name):
    """Updates the name of a deck and returns the Deck object."""
    deck = decks.get(deck_id)
    if deck:
        deck.name = name
    return deck


def deck_delete_by_id(deck_id):
    """Deletes a deck by its ID and returns True if successful, else False."""
    if deck_id in decks:
        del decks[deck_id]
        return True
    return False


def card_create(user_id, word, translation, tip):
    """Creates a new flashcard and returns the Card object."""
    global _card_id_counter
    card = Card(_card_id_counter, user_id, word, translation, tip)
    cards[_card_id_counter] = card
    _card_id_counter += 1
    return card


def card_get_by_id(card_id):
    """Retrieves a flashcard by its ID and returns the Card object."""
    return cards.get(card_id)


def card_filter(sub_word):
    """Retrieves all flashcards containing a substring in word, translation, or tip."""
    sub_word_lower = sub_word.lower()
    result = []
    for card in cards.values():
        if (
            sub_word_lower in card.word.lower()
            or sub_word_lower in card.translation.lower()
            or sub_word_lower in card.tip.lower()
        ):
            result.append(card)
    return tuple(result)


def card_update(card_id, word=None, translation=None, tip=None):
    """Updates the fields of a flashcard and returns the Card object."""
    card = cards.get(card_id)
    if card:
        if word is not None:
            card.word = word
        if translation is not None:
            card.translation = translation
        if tip is not None:
            card.tip = tip
    return card


def card_delete_by_id(card_id):
    """Deletes a flashcard by its ID and returns True if successful, else False."""
    if card_id in cards:
        del cards[card_id]
        return True
    return False
