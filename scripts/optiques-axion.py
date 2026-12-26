"""Seule partie décodée: l'optique de l'Axion. Champ = bits 42..46 (B >> 42), valeur = rang dans le menu du jeu."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from b34 import champs
OPT = {2:"Slimline Elite",3:"IOTA-D",4:"ZLR Type C",5:"SZ Prima-4 Dot",6:"SZ Micro D-3",7:"VLK Trimmer",8:"SZ SRE-7",9:"FJX 708 Pro",10:"SZ Lonewolf Holo",11:"SZ Echelon Holo",12:"SZ Helios Holo",13:"KV Corsac Holo",14:"Bruen THRM-60 Optic",16:"Cronen R808",17:"GL K230",18:"Corio Bisect",19:"SZ Lonewolf Flip",20:"Schlager Night View Pro",22:"Schlager 7x",23:"VLK Rize-40",24:"RVX9 Thermo",25:"Locus PX3 Canted",26:"Schlager Dogfight"}
for c in sys.argv[1:]:
    _, b, _ = champs(c); r = b >> 42
    print(c, "->", OPT.get(r, f"rang {r} inconnu"))
