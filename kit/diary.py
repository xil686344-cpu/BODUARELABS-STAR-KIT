"""Timestamped log with photo refs and tags. Offline, no network."""
from datetime import datetime, timezone


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Diary:
    def __init__(self):
        self.entries = []

    def add(self, text, tags=(), photo=None, when=None):
        entry = {
            "id": len(self.entries) + 1,
            "when": when or _now(),
            "text": text,
            "tags": list(tags),
            "photo": photo,
        }
        self.entries.append(entry)
        return entry

    def search(self, word):
        w = word.lower()
        return [e for e in self.entries
                if w in e["text"].lower()
                or any(w in t.lower() for t in e["tags"])]

    def by_tag(self, tag):
        return [e for e in self.entries if tag in e["tags"]]

    def to_json(self):
        return {"entries": self.entries}

    @classmethod
    def from_json(cls, payload):
        obj = cls()
        obj.entries = list(payload.get("entries", []))
        return obj
