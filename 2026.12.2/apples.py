# apples.py | Mindennap egy alma az orvost távol 
# https://progcont.hu/progcont/100358/?pid=201544

import sys
from collections import Counter

for i in sys.stdin:

    i = i.strip()

    if not i:
        continue

    fruit, kids = i.split(":")

    for kid in kids.split(","):
        Counter()[kids.strip()] += 1

for nev in sorted(Counter()): print(f"{nev}: {Counter()[nev]}")