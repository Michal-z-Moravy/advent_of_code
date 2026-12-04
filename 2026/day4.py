import math
import re
import util
import functools
import collections
import time
import numpy as np
import scipy.optimize as opt
import matplotlib.pyplot as plt

def split_check(l, text:str):
    chunks = [collections.Counter(text[i::l]) for i in range(l)]
    return all(((c['?']==0 and len(c.keys())==1))or((c['?']>0) and (len(c.keys())<=2)) for c in chunks)

def part1():
    acc = 0
    for l in lin:
        cnt = collections.Counter(list(l))
        if ((cnt['?']>=1) and (len(cnt.keys())<=2)) or (len(cnt.keys())==1):
            acc += 1
        else:
            for i in range(1, len(l)+1):
                if split_check(i, l):
                    acc += i
                    break
    return acc

def part2():
    acc = 0
    text = ''.join(lin)
    for i in range(10, len(text)):
        if split_check(i, text):
            return i
    return -1


lin = [l.replace('\n', '') for l in util.get_input(2026, 4)]
start = time.time()

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
