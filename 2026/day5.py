import math
import re
import util
import functools
import collections
import time
import numpy as np
import scipy.optimize as opt
import matplotlib.pyplot as plt

def part1():
    global functionList

    results = set()
    for f1 in functionList:
        for f2 in functionList:
            for f3 in functionList:
                results.add(f3(f2(f1(0))))

    return sum(results)

def part2():
    global functionList
    
    results = set()
    queue = [0]
    while queue:
        a = queue.pop()
        if (a in results) or (a > 9999):
            continue
        results.add(a)
        for f in functionList:
            tmp = f(a)
            if (tmp in results) or (tmp > 9999):
                continue
            queue.append(tmp)
    return sum(results)


lin = [l.replace('\n', '') for l in util.get_input(2026, 5)]
start = time.time()

functionList = []
functionList.append(lambda a: a)
for l in lin:
    for x in l.split(' '):
        x = x[1:len(x)-1]
        if x == 'bksp':
            functionList.append(lambda a: a//10)
        if x == 'oct':
            functionList.append(lambda a: int(oct(a)[2:]))
        if x[0] == '*':
            functionList.append(lambda a,x=x: a*int(x[1:]))
        if x[0] == '/':
            functionList.append(lambda a,x=x: a//int(x[1:]))
        if all([c.isdigit() for c in x]):
            functionList.append(lambda a,x=x: (a*10)+int(x))
        if '->' in x:
            A,B = x.split('->')
            functionList.append(lambda a,A=A,B=B: int(str(a).replace(A,B)))

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
