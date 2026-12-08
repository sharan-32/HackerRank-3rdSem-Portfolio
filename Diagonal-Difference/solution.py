#!/bin/python3

import math
import os
import random
import re
import sys

# Problem: Diagonal Difference
# Category: 2D Arrays / Matrices
# Time Complexity: O(N) - Single pass through the N rows of the square matrix
# Space Complexity: O(1) - Only two integer variables used to track diagonal sums

def diagonalDifference(arr):
    n = len(arr)
    primary_sum = 0
    secondary_sum = 0
    
    for i in range(n):
        # Primary diagonal (top-left to bottom-right)
        primary_sum += arr[i][i]
        # Secondary diagonal (top-right to bottom-left)
        secondary_sum += arr[i][n - 1 - i]
        
    return abs(primary_sum - secondary_sum)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    n = int(input().strip())
    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)
    fptr.write(str(result) + '\n')
    fptr.close()
