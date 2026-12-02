# lemmings.py | Erdei lemmingek
# https://progcont.hu/progcont/100337/?pid=201476

import sys

n = int(sys.stdin.readline())

dict = {}

for _ in range(n):
    name, db = sys.stdin.readline().strip().split(":")
    dict[name] = int(db)

num = int(sys.stdin.readline())

for _ in range(num):

    sender, receiver, db = sys.stdin.readline().strip().split(":")
    db = int(db)

    if dict[sender] >= db:
        dict[sender] -= db
        dict[sender] += db

for i in sorted(dict): print(f"{i}:{dict[i]}")