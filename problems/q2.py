# Spruce Data Science Problem Set
# Question 2

import re
import unittest

def is_palindrome(s):
    cleaned_string = re.sub(r'[^a-zA-Z0-9]', '', s.lower())     #using regex to filter out alphanumeric characters and case insensitive 
    reverse_string = cleaned_string[::-1]

    for i, char in enumerate(cleaned_string): 
        if char == reverse_string[i]:
            continue
        else:
            return False
    return True

print(is_palindrome("A man, a plan, a canal, Panama!"))
