"""Encode des champs en code de build (inverse de decoder.py). Sert à fabriquer le jeu d'exemple et à tester le format.
Usage: python3 scripts/encoder.py A99 optique=5 bouche=2 chargeur=1"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from decoder import CHAMPS
AL = "123456789ABCDEFGHIJKLMNPQRSTUVWXYZ"

def encoder(entete: str, valeurs: dict[str, int], largeur: int = 14) -> str:
    b = 0
    for slot, v in valeurs.items():
        lo, w = CHAMPS[slot]
        assert 0 <= v < (1 << w), f"{slot}: valeur hors champ"
        b |= v << lo
    n, chiffres = b * 34 ** 2, ""
    while n:
        n, r = divmod(n, 34)
        chiffres = AL[r] + chiffres
    chiffres = chiffres.rjust(largeur, "1")
    return entete + "-" + "-".join(chiffres[i:i + 5] for i in range(0, len(chiffres), 5))

if __name__ == "__main__":
    print(encoder(sys.argv[1], {k: int(v) for k, v in (a.split("=") for a in sys.argv[2:])}))
