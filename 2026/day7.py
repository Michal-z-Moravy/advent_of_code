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
    global knownLocations
    return knownLocations['SHOVEL']


def part2():
    global knownLocations
    return knownLocations['X']


def updateDependency(loc, d, pos):
    global fromLocations, betweenLocations
    if d in fromLocations.keys():
        knowLocation(
            d, (fromLocations[d][0]+pos[0], fromLocations[d][1]+pos[1]))
    if d in betweenLocations.keys():
        if (betweenLocations[d][0] == loc) and (type(betweenLocations[d][1]) == type(())):
            knowLocation(
                d, ((pos[0] + betweenLocations[d][1][0])//2, (pos[1] + betweenLocations[d][1][1])//2))
        elif (betweenLocations[d][1] == loc) and (type(betweenLocations[d][0]) == type(())):
            knowLocation(
                d, ((pos[0] + betweenLocations[d][0][0])//2, (pos[1] + betweenLocations[d][0][1])//2))
        elif (type(betweenLocations[d][0]) == type('')) and (type(betweenLocations[d][1]) == type('')):
            if (betweenLocations[d][0] == loc):
                betweenLocations[d] = (
                    (pos[0], pos[1]), betweenLocations[d][1])
            if (betweenLocations[d][1] == loc):
                betweenLocations[d] = (
                    betweenLocations[d][0], (pos[0], pos[1]))


def knowLocation(loc, pos):
    global knownLocations, fromLocations, betweenLocations, dependencies
    knownLocations[loc] = pos

    # if loc in betweenLocations.keys():
    #     betweenLocations.pop(loc)
    # if loc in fromLocations.keys():
    #     fromLocations.pop(loc)

    if loc in dependencies.keys():
        deps = dependencies.pop(loc)
        for d in deps:
            updateDependency(loc, d, pos)


lin = [l.replace('\n', '') for l in util.get_input(2026, 7)]
start = time.time()

knownLocations, fromLocations, betweenLocations = dict(), dict(), dict()
dependencies = dict()
for l in lin:
    if ' is at ' in l:
        loc, pos = l.split(' is at ')
        knowLocation(loc, eval(pos))
    elif ' from ' in l:
        loc, tmp = l.split(' is ')
        offset, dep = tmp.split(' from ')
        fromLocations[loc] = eval(offset)
        if dep in dependencies.keys():
            dependencies[dep].add(loc)
        else:
            dependencies[dep] = set([loc])
        # fromLocations[dep] = (-fromLocations[loc][0], -fromLocations[loc][1])
        # if loc in dependencies.keys():
        #     dependencies[loc].add(dep)
        # else:
        #     dependencies[loc] = set([dep])
    elif ' is between ' in l:
        loc, tmp = l.split(' is between ')
        d1, d2 = tmp.split(' and ')
        betweenLocations[loc] = (d1, d2)
        if d1 in dependencies.keys():
            dependencies[d1].add(loc)
        else:
            dependencies[d1] = set([loc])
        if d2 in dependencies.keys():
            dependencies[d2].add(loc)
        else:
            dependencies[d2] = set([loc])

while dependencies.keys():
    key_list = list(dependencies.keys())
    for loc in key_list:
        if loc in knownLocations.keys():
            for d in dependencies[loc]:
                updateDependency(loc, d, knownLocations[loc])
            try:
                dependencies.pop(loc)
            except:
                pass
            break
    if len(key_list) == len(dependencies.keys()):
        break

# print(dependencies)
# print(fromLocations)
# print(betweenLocations)
for k in knownLocations.keys():
    tmp = [l for l in lin if l.startswith(k+' is ')]
    if len(tmp) > 1:
        print(k)
        print(tmp)
        print('')
# print('CCPTD' in knownLocations.keys())

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
