# Format des codes de build MW4 (rétro-ingénierie, 2026-12-26)

Exemple: `A04-2TKF8-253WD-11`.

- `A04`: classe (lettre) + numéro d'arme. A04 = Axion.
- Le reste, sans tirets, est un nombre en base 34 (alphabet `123456789ABCDEFGHIJKLMNPQRSTUVWXYZ`, soit chiffres 1-9 et lettres sans O; `1` vaut 0).
- Ce nombre vaut `B * 34^2` (les deux derniers caractères valent presque toujours `11`). `B` est un entier à champs de bits, un champ par emplacement; la valeur du champ est le rang de l'accessoire dans la liste de l'armurerie du jeu (0 = aucun).
- Champ Optique de l'Axion: bits 42 à 46 (`B >> 42`). Les rangs suivent l'ordre du menu du jeu (groupé par type: Mini Reflex, Reflex, Holo, 4X Scope, Rifle Scope), pas le niveau de déblocage ni l'ordre alphabétique.
- Rangs mesurés (Axion, optique seule): Slimline Elite 2, IOTA-D 3, ZLR Type C 4, SZ Prima-4 Dot 5, SZ Micro D-3 6, VLK Trimmer 7, SZ SRE-7 8, FJX 708 Pro 9, SZ Lonewolf Holo 10, SZ Echelon Holo 11, SZ Helios Holo 12, KV Corsac Holo 13, Bruen THRM-60 14, Cronen R808 16, GL K230 17, Corio Bisect 18, SZ Lonewolf Flip 19, Schlager Night View Pro 20, Schlager 7x 22, VLK Rize-40 23, RVX9 Thermo 24, Locus PX3 Canted 25, Schlager Dogfight 26. Les rangs 0, 1, 15 et 21 n'apparaissent pas dans la liste Warzone (optiques d'un autre mode, ou masquées).
- Chargeur de l'Axion (déduit de 3 builds): champ de 2 bits vers les bits 4-5; 100 Round Drum = 2, 40 Round Mag = 3.
- Reste à mesurer: position et ordre des autres emplacements (bouche, canon, sous-canon, laser, munitions, crosse, poignée, apex). Les builds mixtes ont aussi des bits en haut (bits 56 et 57) qui semblent liés aux munitions.
- Données brutes: 162 codes relevés dans `src/data/builds.json`.

## Décision (2026-12-26)
Les codes à un seul accessoire (Axion) ne suivent pas les positions des builds complets: décodage complet abandonné.
Le bot déduit l'arme de l'en-tête (A04 = Axion), reconnaît les 162 codes CODMunity, et retient chaque code saisi par Yan
avec ses accessoires (Blob `loadout/builds-appris.json`).
