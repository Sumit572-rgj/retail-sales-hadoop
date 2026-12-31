import sys
from itertools import groupby

pairs = (line.rstrip("\n").split("\t", 1) for line in sys.stdin if "\t" in line)
for key, group in groupby(pairs, key=lambda p: p[0]):
    print(f"{key}\t{sum(int(v) for _, v in group)}")
