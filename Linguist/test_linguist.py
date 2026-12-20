from linguist import (
    user_create, user_get_by_id, user_update_name, user_change_password, user_delete_by_id,
    deck_create, deck_get_by_id, deck_update, deck_delete_by_id,
    card_create, card_get_by_id, card_filter, card_update, card_delete_by_id
)

# --- User tests ---
u = user_create("Andrii", "andrii@example.com", "pass123")
assert u.name == "Andrii"
assert u.email == "andrii@example.com"
assert user_get_by_id(u.id) == u

user_update_name(u.id, "Andrew")
assert user_get_by_id(u.id).name == "Andrew"

assert user_change_password(u.id, "wrong", "newpass") is False
assert user_change_password(u.id, "pass123", "newpass") is True
assert user_get_by_id(u.id).password == "newpass"

# --- Deck tests ---
d = deck_create("Basic English", u.id)
assert d.name == "Basic English"
assert d.user_id == u.id
assert deck_get_by_id(d.id) == d

deck_update(d.id, "Travel Words")
assert deck_get_by_id(d.id).name == "Travel Words"

assert deck_delete_by_id(d.id) is True
assert deck_get_by_id(d.id) is None

# --- Card tests ---
c1 = card_create(u.id, "apple", "яблуко", "red or green fruit")
c2 = card_create(u.id, "pineapple", "ананас", "tropical fruit")
c3 = card_create(u.id, "car", "машина", "has four wheels")

assert card_get_by_id(c1.id) == c1

filtered = card_filter("apple")
assert isinstance(filtered, tuple)
assert len(filtered) == 2

card_update(c3.id, word="automobile", tip="vehicle with wheels")
assert card_get_by_id(c3.id).word == "automobile"
assert card_get_by_id(c3.id).translation == "машина"

assert card_delete_by_id(c2.id) is True
assert card_get_by_id(c2.id) is None

# --- Delete user ---
assert user_delete_by_id(u.id) is True
assert user_get_by_id(u.id) is None

print("All tests passed!")
