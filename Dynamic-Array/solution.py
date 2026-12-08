#!/bin/python3

import math
import os
import random
import re
import sys

# Problem: Dynamic Array
# Category: Data Structures / Vectors
# Time Complexity: O(N + Q) - Initializing N sequences and processing Q queries in O(1) each
# Space Complexity: O(N + Q) - Storing N dynamic lists and up to Q appended elements

def dynamicArray(n, queries):
    # Initialize n empty sequences
    arr = [[] for _ in range(n)]
    lastAnswer = 0
    results = []
    
    for query in queries:
        q_type, x, y = query[0], query[1], query[2]
        # Calculate target sequence index using bitwise XOR
        idx = (x ^ lastAnswer) % n
        
        if q_type == 1:
            arr[idx].append(y)
        elif q_type == 2:
            # Update lastAnswer using modulo of sequence length
            lastAnswer = arr[idx][y % len(arr[idx])]
            results.append(lastAnswer)
            
    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    q = int(first_multiple_input[1])
    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = dynamicArray(n, queries)
    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
