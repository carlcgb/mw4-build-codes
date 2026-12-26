# mw4-build-codes

[![Licence MIT](https://img.shields.io/badge/licence-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)

Décodeur des **codes de build d'armurerie de Modern Warfare 4 (Warzone)**, du genre `A04-2TKF8-253WD-11`: à partir du code, on retrouve l'arme et ses accessoires. Le format n'est pas documenté par l'éditeur, il a été reconstitué par rétro-ingénierie à partir de ~175 builds publics.

*English: reverse-engineered decoder for Modern Warfare 4 / Warzone gunsmith build codes. Python 3, no dependencies. About 73 % of attachments are decoded correctly, 25 % are reported as unknown, 0.2 % are wrong. It never guesses.*

## Essayer

> Sans `data/` (non publié, voir « Données et licences »), le décodeur utilise un jeu d'**exemple fictif** (`exemple/builds-exemple.json`: une arme inventée, `X99`). Il sert à voir le fonctionnement; pour de vraies armes, crée `data/builds-codmunity-et-verifies.json` avec tes builds, au format `{code: {a: arme, s: {emplacement: accessoire}}}`.

```bash
python3 scripts/decoder.py A05-3KBRP-XM6IH-5Y11
```
Sans données réelles, essaie un code de l'exemple, y compris un code jamais vu (il est décodé grâce aux autres builds):
```bash
python3 scripts/decoder.py X99-111N6-MALCZ-1511
```
Le plus simple pour fabriquer un code: `python3 scripts/encoder.py X99 optique=9 bouche=2 chargeur=1`.

Exemple de sortie avec de vraies données:
```
```json
{ "arme": "m4",
  "accessoires": { "canon": "16 Highmark Barrel", "chargeur": "45 Round Mag", "bouche": "FSS IS300", "munitions": "5.56 NATO High Velocity" },
  "inconnus": [ { "emplacement": "optique", "valeur": 25 } ],
  "source": "décodé" }
```
Python 3.10+, aucune dépendance. `inconnus` liste les emplacements dont la valeur n'a jamais été vue pour cette arme: le décodeur les signale au lieu de les inventer.

## Comment un code est construit

`EN-TÊTE-<entier en base 34>`
- **En-tête**: identifie l'arme (`A04` Axion, `S01` CSG-35, `S04` Striga, `A05` M4, etc.).
- **Corps**: un entier en base 34, alphabet `123456789ABCDEFGHIJKLMNPQRSTUVWXYZ` (pas de `O`, `1` = 0). Les tirets groupent par 5, et les `1` de fin sont du remplissage. Le corps vaut `B × 34²` plus un petit reste, `B` étant un entier à champs de bits.
- **Champs**, identiques pour toutes les armes (bit de départ / largeur):

| Emplacement | Bits | Emplacement | Bits |
|---|---|---|---|
| apex | 0 / 3 | bouche | 21 / 6 |
| canon | 3 / 4 | poignée | 27 / 4 |
| crosse | 7 / 4 | sous-canon | 31 / 6 |
| chargeur | 11 / 4 | laser | 37 / 5 |
| garde | 15 / 2 | optique | 42 / 7 |
| appui-joue | 17 / 4 | munitions | 55 / 6 |

- **La valeur d'un champ est un index interne propre à chaque arme**, pas le rang dans le menu du jeu: le même accessoire a des valeurs différentes selon l'arme. Il faut donc une table `valeur → nom` par arme et par emplacement, apprise des builds connus (`data/tables-par-arme.json`, régénérable avec `python3 scripts/decoder.py --tables`).

## Précision (mesurée)

`python3 scripts/evaluer.py` retire chaque build à tour de rôle et le relit avec les autres:

| Résultat | Accessoires | Part |
|---|---|---|
| justes | 641 | 73 % |
| inconnus (valeur jamais vue pour cette arme) | 217 | 25 % |
| faux | 2 | 0,2 % |
| champ vide malgré un accessoire listé | 16 | 2 % |

Plus on ajoute de builds connus, plus la part d'inconnus baisse. **100 % est impossible sans les tables internes du jeu.**

## Limites connues
- Un champ en base 34 sous le bit 0 (reste non nul, vu sur JAK 12, KG-7, Oris, Warlord): non décodé.
- Emplacements rares (détente, culasse, barillet) et bits 49/51 (lance-grenades): position incertaine.
- Un build réel peut être plus récent que les données: une nouvelle arme (en-tête inconnu) ou un nouvel accessoire sera signalé, pas deviné.

## Contenu
| Chemin | Rôle |
|---|---|
| `scripts/decoder.py` | décode un code (ou régénère les tables) |
| `scripts/encoder.py` | champs → code (inverse du décodeur) |
| `exemple/builds-exemple.json` | jeu fictif pour tester sans données |
| `scripts/b34.py` | code → entier → bits, pour explorer |
| `scripts/evaluer.py` | mesure la précision (leave-one-out) |
| `scripts/singles.py`, `optiques-axion.py` | outils d'analyse de la recherche |
| `data/builds-codmunity-et-verifies.json` (local, non publié) | builds connus: `{code: {a: arme, s: {emplacement: accessoire}}}` |
| `data/tables-par-arme.json` | tables `valeur → accessoire` apprises |
| `data/armes-ordre-du-jeu.json`, `axion-singles-verifies.json` | ordre des menus, accessoires seuls (Axion) |
| `docs/journal-de-recherche.md` | historique de la recherche et pistes abandonnées |

## Contribuer
Le moyen le plus utile: **partager des codes** (issue ou pull request) avec leurs accessoires, à ajouter dans ton `data/builds-codmunity-et-verifies.json`, puis lancer `python3 scripts/decoder.py --tables` et `python3 scripts/evaluer.py`. Les codes à un seul accessoire (un par emplacement et par arme) sont les plus précieux.

## Données et licences
Le **code** est sous licence MIT (voir `LICENSE`). Les **données** (`data/`) viennent de sources tierces: elles ne sont **pas publiées** dans ce dépôt (dossier ignoré par git).

Les builds viennent de pages publiques de CODMunity et de builds vérifiés à la main, voir `NOTICE-donnees.md` pour les sources et les conditions. Projet de fans, non affilié à Activision. Les noms d'armes et d'accessoires appartiennent à leurs propriétaires.
