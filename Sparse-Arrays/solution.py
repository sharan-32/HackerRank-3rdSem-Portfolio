#!/bin/python3

import math
import os
import random
import re
import sys

# Problem: Sparse Arrays
# Category: Hash Maps / Strings
# Time Complexity: O(N + Q) - O(N) to build frequency map, O(1) lookup per query
# Space Complexity: O(N) - Dictionary stores frequencies of up to N unique strings

def matchingStrings(stringList, queries):
    # Precompute frequencies of all input strings using a hash map
    freq_map = {}
    for s in stringList:
        freq_map[s] = freq_map.get(s, 0) + 1
        
    # Answer each query in O(1) average time
    results = []
    for q in queries:
        results.append(freq_map.get(q, 0))
        
    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    stringList_count = int(input().strip())
    stringList = []

    for _ in range(stringList_count):
        stringList_item = input()
        stringList.append(stringList_item)

    queries_count = int(input().strip())
    queries = []

    for _ in range(queries_count):
        queries_item = input()
        queries.append(queries_item)

    res = matchingStrings(stringList, queries)
    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')
    fptr.close()
