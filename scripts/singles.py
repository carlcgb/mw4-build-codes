"""Pour chaque code à un seul accessoire (data/axion-singles-verifies.json): valeur du champ et bit de départ."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from b34 import champs
for s in json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "axion-singles-verifies.json"))):
    _, b, _ = champs(s["code"])
    bas = (b & -b).bit_length() - 1
    print(f'{s["emplacement"]:11} {s["accessoire"]:24} rang_menu={s["rang_menu"]:<2} -> valeur={b >> bas:<3} @bit {bas}')
