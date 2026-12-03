"""Step-by-step procedures with durations. Offline, no network."""


class Checklist:
    def __init__(self, steps):
        # steps: [{"id","title","duration_s"}]
        self.steps = [dict(s, done=False) for s in steps]

    def toggle(self, step_id):
        for s in self.steps:
            if s["id"] == step_id:
                s["done"] = not s["done"]
                return s["done"]
        raise KeyError(step_id)

    def progress(self):
        if not self.steps:
            return 1.0
        return sum(1 for s in self.steps if s["done"]) / len(self.steps)

    def next_open(self):
        for s in self.steps:
            if not s["done"]:
                return s
        return None

    def remaining_eta_s(self):
        return sum(s.get("duration_s", 0) for s in self.steps if not s["done"])

    def to_json(self):
        return {"steps": self.steps}

    @classmethod
    def from_json(cls, payload):
        obj = cls([])
        obj.steps = [dict(s) for s in payload.get("steps", [])]
        return obj
