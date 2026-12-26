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

## Mise à jour 2026-12-26 (soir): la disposition des champs est COMMUNE à toutes les armes
Test sur les 174 codes: avec les positions ci-dessous, 227 accessoires vus plusieurs fois sur 232 donnent toujours la même valeur pour une même arme.
Ce qui trompait avant: la valeur d'un champ n'est pas le rang du menu, c'est un **index interne propre à chaque arme** (les optiques semblaient suivre le menu par coïncidence). Le même nom d'accessoire a des valeurs différentes d'une arme à l'autre.

Champs (bit de départ, largeur): apex 0/3, canon 3/4, crosse 7/4, chargeur 11/3, bouche 21/4, poignée 29/2, sous-canon 31/4, laser 37/4, optique 42/5, munitions 55/5.
Autres bits vus mais pas élucidés: 15-17, 27-28 (très fréquents: 43 et 70 codes sur 174), 49 et 51 (lance-grenades?). Emplacements rares (appui-joue, culasse, détente, barillet, garde) non placés avec certitude.

Décodeur appris (voir `yanfps/src/lib/builds.ts`): en-tête → arme, champs → valeur, table valeur → nom apprise des builds connus de cette arme.
Validation en laissant un build de côté: 863 accessoires, 74 % justes, 24 % inconnus (jamais vus), 1,6 % faux.
Sur 36 codes CODMunity inédits: 33 lus avec plausibilité.

## Pour atteindre 100 %
Remplir les tables: une valeur par accessoire et par arme. Sources: plus de builds CODMunity par arme (chaque build donne jusqu'à 5-6 valeurs), codes à un seul accessoire pour les armes de Yan, retour des codes saisis par Yan (appris automatiquement par le bot).
