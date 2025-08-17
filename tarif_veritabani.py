import json

def tarifleri_yukle(dosya_adi="ornek_tarifler.json"):
    with open(dosya_adi, "r", encoding="utf-8") as f:
        return json.load(f)
