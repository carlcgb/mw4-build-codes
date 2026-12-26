"""Décode un code de build MW4 (Warzone) en arme + accessoires.

Usage:
    python3 scripts/decoder.py A04-2TKF8-253WD-11 [autre code ...]
    python3 scripts/decoder.py --tables        # écrit data/tables-par-arme.json (valeur -> accessoire, par arme et emplacement)

Principe: l'en-tête donne l'arme, les champs de bits (même disposition pour toutes les armes) donnent une valeur par emplacement,
et une table apprise des builds connus traduit la valeur en nom d'accessoire pour CETTE arme. Une valeur jamais vue reste « inconnu »:
le décodeur ne devine jamais."""
import json, sys, collections, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from b34 import champs

RACINE = pathlib.Path(__file__).resolve().parent.parent
# emplacement -> (bit de départ, largeur)
CHAMPS = {"apex": (0, 3), "canon": (3, 4), "crosse": (7, 4), "chargeur": (11, 4), "garde": (15, 2), "appui_joue": (17, 4),
          "bouche": (21, 6), "poignee": (27, 4), "sous_canon": (31, 6), "laser": (37, 5), "optique": (42, 7), "munitions": (55, 6)}

def valeur(b: int, slot: str) -> int:
    lo, w = CHAMPS[slot]
    return (b >> lo) & ((1 << w) - 1)

def chemin_builds() -> pathlib.Path:
    """data/ (tes builds, non publié) si présent, sinon le jeu d'exemple fictif du dépôt."""
    reel = RACINE / "data" / "builds-codmunity-et-verifies.json"
    if reel.exists():
        return reel
    print("[!] data/ absent: jeu d'exemple FICTIF (exemple/builds-exemple.json), pas de vraies armes.", file=sys.stderr)
    return RACINE / "exemple" / "builds-exemple.json"

def charger() -> dict:
    return json.loads(chemin_builds().read_text())

def tables(builds: dict) -> dict:
    """{arme: {emplacement: {valeur: nom}}} appris des builds connus."""
    t = collections.defaultdict(lambda: collections.defaultdict(dict))
    for code, b in builds.items():
        _, n, _ = champs(code)
        for slot, nom in b["s"].items():
            if slot in CHAMPS and valeur(n, slot):
                t[b["a"]][slot][valeur(n, slot)] = nom
    return t

def entetes(builds: dict) -> dict:
    e = {}
    for code, b in builds.items():
        e.setdefault(code.split("-")[0], b["a"])
    return e

def decoder(code: str, builds: dict | None = None) -> dict:
    builds = builds or charger()
    code = code.strip().upper()
    if code in builds:  # code déjà vu: résultat exact
        return {"arme": builds[code]["a"], "accessoires": builds[code]["s"], "inconnus": [], "source": "code connu"}
    arme = entetes(builds).get(code.split("-")[0])
    if not arme:
        return {"arme": None, "accessoires": {}, "inconnus": [], "source": "en-tête inconnu"}
    _, n, _ = champs(code)
    t = tables(builds)[arme]
    acc, inconnus = {}, []
    for slot in CHAMPS:
        v = valeur(n, slot)
        if not v:
            continue
        if v in t.get(slot, {}):
            acc[slot] = t[slot][v]
        else:
            inconnus.append({"emplacement": slot, "valeur": v})
    return {"arme": arme, "accessoires": acc, "inconnus": inconnus, "source": "décodé"}

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--tables"]:
        t = tables(charger())
        (RACINE / "data" / "tables-par-arme.json").write_text(json.dumps({a: {s: {str(v): n for v, n in sorted(d.items())} for s, d in sl.items()} for a, sl in t.items()}, ensure_ascii=False, indent=1))
        print("data/tables-par-arme.json écrit")
    else:
        for c in args:
            print(c, json.dumps(decoder(c), ensure_ascii=False, indent=1))
