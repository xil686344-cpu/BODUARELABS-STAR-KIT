"""Multilingual phrase cards with search. Offline, no network."""


class PhraseBook:
    def __init__(self, cards=()):
        # cards: [{"id","category","text": {"it":..,"en":..}}]
        self.cards = list(cards)

    def add(self, card_id, category, text):
        card = {"id": card_id, "category": category, "text": dict(text)}
        self.cards.append(card)
        return card

    def search(self, word, lang="it"):
        w = word.lower()
        return [c for c in self.cards
                if w in c["text"].get(lang, "").lower()
                or w in c["category"].lower()]

    def in_language(self, lang):
        return [(c["id"], c["text"].get(lang, "")) for c in self.cards]
