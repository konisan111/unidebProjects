# newSamplePlan.py | Új mintatanterv
# https://progcont.hu/progcont/100278/?pid=201288

import sys

n = int(sys.stdin.readline())
classes = []

for x in range(n):
    line = sys.stdin.readline().strip()

    code, className, kredit = line.split(":")
    x, semester, ident = code.split("-")

    classes.append((int(semester), int(ident), className))

classes.sort()

for x, y, className in classes:
    print(className)