#!/bin/python3

import math
import os
import random
import re
import sys

# Problem: Time Conversion
# Category: Strings & Logic
# Time Complexity: O(1) - Input string length is fixed at 10 characters
# Space Complexity: O(1) - Fixed-size string slicing and formatting

def timeConversion(s):
    period = s[-2:]          # Extract 'AM' or 'PM'
    hour = int(s[:2])        # Extract hour portion as integer
    rest_of_time = s[2:-2]   # Extract ':MM:SS'
    
    if period == "AM":
        if hour == 12:
            hour = 0         # Midnight (12:xx:xxAM) becomes 00:xx:xx
    else:
        if hour != 12:
            hour += 12       # Afternoon/evening (1PM-11PM) adds 12 hours
            
    return f"{hour:02d}{rest_of_time}"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    s = input()
    result = timeConversion(s)
    fptr.write(result + '\n')
    fptr.close()
