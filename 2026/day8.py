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
    orig_text = lin[0].split(': ')[1]
    password_start = int(lin[1].split(': ')[1])
    password_len = int(lin[2].split(': ')[1])

    text = orig_text
    target_n = int(
        math.ceil(math.sqrt((password_start+password_len-len(orig_text))*2))+1)
    for i in range(1, target_n):
        text = text + text[i-1:2*i-1][::-1]
        # print('step: '+str(i) + ' len: '+str(len(text)))
    return text[password_start-1:password_start-1+password_len]


def part2():
    orig_text = lin[0].split(': ')[1]
    password_start = int(lin[1].split(': ')[1])
    password_len = int(lin[2].split(': ')[1])

    text = orig_text
    target_n = int(
        math.ceil(math.sqrt((100000000000000+password_start+password_len-len(orig_text))*2))+1)
    i = 1
    bounds = []
    while len(text) < target_n*2:
        new_text = text + text[i-1:2*i-1][::-1]
        i += 1
        if not bounds:
            if (((len(text)*len(text)+1)//2) < (100000000000000+password_start)) and (((len(new_text)*len(new_text)+1)//2) > (100000000000000+password_start)):
                bounds = [len(text), len(new_text)]
        text = new_text
    # print(bounds[0], bounds[1])
    tmp = (bounds[0]*(bounds[0]+1)//2)+len(orig_text)
    for x in range(bounds[0]+1, bounds[1]):
        if (tmp<100000000000000+password_start) and (tmp+x>100000000000000+password_start):
            offset = (100000000000000+password_start) - tmp - 1
            # print(offset)
            return(text[x-1:2*x-1][::-1][offset:offset+password_len])
        tmp += x
    return -1


lin = [l.replace('\n', '') for l in util.get_input(2026, 8)]
start = time.time()

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
