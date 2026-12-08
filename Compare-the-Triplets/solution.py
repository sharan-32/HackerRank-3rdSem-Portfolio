#!/bin/python3

import math
import os
import random
import re
import sys

# Problem: Compare the Triplets
# Category: Basic Implementation
# Time Complexity: O(1) - Fixed loop of 3 element comparisons
# Space Complexity: O(1) - Uses only two integer score counters

def compareTriplets(a, b):
    alice_score = 0
    bob_score = 0
    
    for i in range(3):
        if a[i] > b[i]:
            alice_score += 1
        elif b[i] > a[i]:
            bob_score += 1
            
    return [alice_score, bob_score]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    a = list(map(int, input().rstrip().split()))
    b = list(map(int, input().rstrip().split()))
    result = compareTriplets(a, b)
    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
