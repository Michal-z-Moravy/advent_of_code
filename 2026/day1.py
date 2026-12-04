import math
import re
import util
import functools
import collections
import time
import numpy as np
import scipy.optimize as opt
import matplotlib.pyplot as plt

# @functools.lru_cache(maxsize=128, typed=False)


def part1():
    common = collections.Counter(lin).most_common(3)
    acc = 1
    for c in common:
        acc *= int(c[0])
    return acc

def part2():
    uncommon = collections.Counter(lin).most_common(None)[-1:-4:-1]
    acc = 1
    for c in uncommon:
        acc *= int(c[0])
    return acc

lin = [l.replace('\n', '') for l in util.get_input(2026, 1)]
start = time.time()

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
