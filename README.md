# mw4-build-codes

Rétro-ingénierie des codes de build d'armurerie de Modern Warfare 4 (Warzone), ex. `A04-2TKF8-253WD-11`.
Objectif: à partir d'un code, retrouver l'arme et ses accessoires sans passer par une liste.
Origine: bot Discord `/loadout` du site YanFPS_ (repo `yanfps`).

**Statut (2026-12-26): décodage complet NON résolu.** Seule l'optique de l'Axion est décodée.
Le site utilise donc: en-tête → arme, liste des codes connus, et mémoire des codes saisis (voir `yanfps/src/lib/builds.ts`).

## Ce qui est établi
- `EN-TÊTE-xxxxx-xxxxx-…`: l'en-tête désigne l'arme (A04 Axion, S01 CSG-35, S04 WZ.55 Striga). Il est stable entre builds.
- Le reste est un entier en base 34, alphabet `123456789ABCDEFGHIJKLMNPQRSTUVWXYZ` (pas de O, `1` = 0). Tirets: groupes de 5 depuis la gauche.
- Entier = `B × 34²` (+ un petit reste presque toujours 0, vu `71`/`51` sur ~6 codes sur 162). `B` est un entier à champs de bits.
- Optique de l'Axion: champ = bits 42-46 (`B >> 42`), valeur = rang dans le menu du jeu (2 à 26, voir `scripts/optiques-axion.py`). Pas constant de 2^42 entre deux optiques consécutives du menu. Vérifié sur 23 codes + 2 builds complets.
- Codes dépendants de l'arme: deux armes peuvent partager la même charge utile.

## Ce qui ne colle pas (pourquoi le décodage s'arrête là)
Axion, un seul accessoire équipé à la fois (`data/axion-singles-verifies.json`, `python3 scripts/singles.py`):

| Emplacement | Accessoire (rang menu) | valeur @ bit |
|---|---|---|
| bouche | ZLR Reverb90 (1) / FSS IS300 (6) / TZL-110 V1 (8) | 1 @21 / 1 @23 / 1 @24 |
| chargeur | 20 (1) / 40 (2) / drum 100 (3) | 3 @11 / 1 @12 / 1 @13 |
| poignée | Matuzek Lockgrip (3) | 1 @29 |
| crosse | Cronen Blackstone-6P (4) | 5 @7 |
| laser | FJX EVR7 (7) | 9 @37 |
| munitions | .300 BLK Overpressured (4) | 3 @56 |
| sous-canon | TV Judicator (8) | 5 @49 |

- La valeur n'est pas le rang du menu (bouche 1, 4, 8 pour les rangs 1, 6, 8; chargeur 3, 2, 4 pour 1, 2, 3).
- Les positions des champs dans un build complet (sous-canon vers le bit 31, chargeur vers 4-5) ne sont pas celles des codes à un seul accessoire.
- Un build complet n'est donc pas la somme des codes individuels: soit la disposition dépend des autres emplacements (flux de bits à longueur variable, étiquettes d'emplacement), soit les bits sont permutés ou brouillés.

## Hypothèses à tester
1. Flux de bits où chaque accessoire présent est écrit avec une étiquette d'emplacement (la position dépend de ce qui précède).
2. Permutation fixe des bits (P-box) par arme.
3. Valeurs internes par accessoire (ID interne du jeu) et non rang du menu: à confirmer avec l'`ID - 034` affiché sous le titre dans l'armurerie.

## Données nécessaires pour avancer
- Pour une arme: build vide, puis chaque accessoire seul (un code par accessoire), puis des paires d'accessoires (deux emplacements) pour mesurer l'interaction. Les paires sont ce qui manque.
- Ordre exact des menus du jeu par emplacement (déjà dans `data/armes-ordre-du-jeu.json` pour Axion, CSG-35 et Striga).
- Codes complets: `data/builds-codmunity-et-verifies.json` (174 codes avec accessoires, voir `NOTICE-donnees.md` pour les sources et licences).

## Usage
```
python3 scripts/b34.py A04-2TKF8-253WD-11
python3 scripts/singles.py
python3 scripts/optiques-axion.py A04-2TKGL-B4VQ5-11
```
Notes de travail d'origine: `docs/notes-initiales.md`.
