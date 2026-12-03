"""Original + human-written simple version side by side. Offline.

Never rewrites anything automatically: the simple version is always
written by a person. This module only stores the pair and reports
readability stats (sentence count, average words per sentence).
"""


def stats(text):
    parts = [p.strip() for p in text.replace("!", ".").replace("?", ".").split(".")]
    sentences = [p for p in parts if p]
    words = text.split()
    avg = (len(words) / len(sentences)) if sentences else 0.0
    return {"sentences": len(sentences), "words": len(words),
            "avg_words_per_sentence": round(avg, 1)}


class DocPair:
    def __init__(self, title, original, simple=""):
        self.title = title
        self.original = original
        self.simple = simple

    def set_simple(self, text):
        self.simple = text
        return self

    def ready(self):
        return bool(self.original.strip() and self.simple.strip())

    def report(self):
        return {"title": self.title, "ready": self.ready(),
                "original": stats(self.original), "simple": stats(self.simple)}
