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
    global graph

    corners = set()
    edges = set()
    visited = corners.union(edges)

    for x in graph.keys():
        if len(graph[x]) == 2:
            corners.add(x)
        if len(graph[x]) == 3:
            edges.add(x)

    nodeBuffer = list(edges)
    layer = 0
    while True:
        tmpBuffer = []
        # print('layer ' + str(layer) + ' nodes ' + str(len(nodeBuffer)))
        for node in nodeBuffer:
            if node in ['1', '2', '3', '2026']:
                print(node + ' ' + str(layer))
                if node == '2026':
                    global node2026Layer
                    node2026Layer = layer
            for n in graph[node]:
                if not (n in visited):
                    tmpBuffer.append(n)
                    visited.add(n)
        if len(tmpBuffer) == 0:
            print('center layer: ' + str(layer))
            return (nodeBuffer)
        nodeBuffer = tmpBuffer
        layer += 1
    return -1


def part2():
    global graph

    to_find = ['1', '2', '3']
    nodeBuffer = ['2026']
    distances = dict()
    visited = set(nodeBuffer)
    layer = 0
    while to_find:
        tmpBuffer = []
        for node in nodeBuffer:
            if node in to_find:
                print(node + ' ' + str(layer))
                distances[node] = layer
                to_find.remove(node)
            for n in graph[node]:
                if not (n in visited):
                    tmpBuffer.append(n)
                    visited.add(n)
        nodeBuffer = tmpBuffer
        layer += 1

    coordinates = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

    # candidates found visually in excel
    candidates = [(30+i, 36) for i in range(21)]+[(30, 36+i) for i in range(21)] + \
        [(30+i, 56) for i in range(21)]+[(50, 36+i) for i in range(21)]
    for c in candidates:
        found = True
        for point in '123':
            if (abs(c[0]-coordinates[point][0])+abs(c[1]-coordinates[point][1]) != distances[point]):
                found = False
                break
        if found:
            return c
    return -1


lin = [l.replace('\n', '') for l in util.get_input(2026, 6)]
start = time.time()

graph = dict()

for l in lin:
    node1, nodes = l.split('-')
    if not node1 in graph.keys():
        graph[node1] = set()
    for node2 in nodes.split(','):
        if not node2 in graph.keys():
            graph[node2] = set()
        graph[node1].add(node2)
        graph[node2].add(node1)

for i in range(1, 4):
    print(graph[str(i)])

node2026Layer = 0

print('part 1: '+str(part1()))
print('part 2: '+str(part2()))
end = time.time()
print(end - start)
