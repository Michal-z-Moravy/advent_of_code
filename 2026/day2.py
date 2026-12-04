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

dists = {'r': {'r':6,'o':1,'y':2,'g':3,'b':4,'v':5},
         'o': {'o':6,'y':1,'g':2,'b':3,'v':4,'r':5},
         'y': {'y':6,'g':1,'b':2,'v':3,'r':4,'o':5},
         'g': {'g':6,'b':1,'v':2,'r':3,'o':4,'y':5},
         'b': {'b':6,'v':1,'r':2,'o':3,'y':4,'g':5},
         'v': {'v':6,'r':1,'o':2,'y':3,'g':4,'b':5}}

def part1():
    current = 'r'
    acc = 0
    for l in lin:
        for c in l:
            acc += dists[current][c]
            current = c
    return acc


def part2():
    acc = 0
    cnt = collections.Counter(list(lin[0]))
    current = 'r'
    for c in 'rvbgyo':
        if cnt[c]>0:
            acc += dists[current][c]+(6*(cnt[c]-1))
            current = c
    return acc


lin = [l.replace('\n', '') for l in util.get_input(2026, 2)]
start = time.time()

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
