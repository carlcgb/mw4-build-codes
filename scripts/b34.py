"""Outils de base: décoder un code de build MW4 (Warzone) en entier, puis le montrer en bits.
Usage: python3 scripts/b34.py A04-2TKF8-253WD-11 [autre code ...]
Alphabet base 34: 1-9 puis A-Z sans O (1 = 0). Le code = EN-TÊTE-xxxxx-xxxxx-..., les tirets groupent par 5 depuis la gauche."""
import sys
AL = "123456789ABCDEFGHIJKLMNPQRSTUVWXYZ"

def entier(code: str) -> tuple[str, int]:
    tete, *reste = code.strip().upper().split("-")
    n = 0
    for ch in "".join(reste):
        n = n * 34 + AL.index(ch)
    return tete, n

def champs(code: str) -> tuple[str, int, int]:
    """(en-tête, B, reste) avec code = B * 34**2 + reste. Le reste est presque toujours 0."""
    tete, n = entier(code)
    return tete, n // 34**2, n % 34**2

if __name__ == "__main__":
    for c in sys.argv[1:]:
        t, b, r = champs(c)
        print(f"{c:28} {t}  reste={r:<4} bits={b:b}  (positions des 1: {[i for i in range(b.bit_length()) if b >> i & 1]})")
