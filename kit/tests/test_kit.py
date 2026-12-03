import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from store import Store
from checklist import Checklist
from diary import Diary
from inventory import Inventory
from phrases import PhraseBook
from docside import DocPair


def test_store_roundtrip(tmp_path):
    s = Store(str(tmp_path / "s.json"))
    s.load()
    s.data["a"] = 1
    s.save()
    assert Store(str(tmp_path / "s.json")).load() == {"a": 1}


def test_checklist_progress():
    c = Checklist([{"id": "a", "title": "A", "duration_s": 60}])
    assert c.progress() == 0.0
    c.toggle("a")
    assert c.progress() == 1.0
    assert c.next_open() is None
    assert c.remaining_eta_s() == 0


def test_diary_search():
    d = Diary()
    d.add("cambio olio motore", tags=["auto"])
    assert len(d.search("olio")) == 1
    assert d.by_tag("auto")[0]["text"].startswith("cambio")


def test_inventory_expiry():
    inv = Inventory()
    inv.add("latte", "Latte", qty="1L", expiry="2026-12-05", box="casa")
    assert inv.days_left("latte", today="2026-12-03") == 2
    assert [i["id"] for i in inv.expiring_within(3, today="2026-12-03")] == ["latte"]
    inv.lend("latte", "Marco", due="2026-12-04")
    assert inv.loans[0]["to"] == "Marco"


def test_phrases_search():
    pb = PhraseBook([{"id": "h", "category": "saluti", "text": {"it": "buongiorno", "en": "good morning"}}])
    assert pb.search("buon")[0]["id"] == "h"
    assert pb.in_language("en") == [("h", "good morning")]


def test_docpair_report():
    doc = DocPair("Avviso", "Si comunica che e fatto divieto. Vogliate attenervi.")
    doc.set_simple("Vietato. Per favore rispettate il divieto.")
    rep = doc.report()
    assert rep["ready"] is True
    assert rep["simple"]["sentences"] == 2
