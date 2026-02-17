import sys

# Read all input at once and tokenize by any whitespace
# region Input Helpers
tokens = sys.stdin.read().split()
idx = 0

def read_next():
    """Get the next token from input (handles spaces, tabs, newlines)"""
    global idx
    if idx < len(tokens):
        val = tokens[idx]
        idx += 1
        return val
    return None

def read_int():
    """Read next token as integer"""
    val = read_next()
    return int(val) if val is not None else None

def read_float():
    """Read next token as float"""
    val = read_next()
    return float(val) if val is not None else None
# endregion

# ========== YOUR SOLUTION BELOW ==========

def solution():
    # Write your code here
    print("This is something for test")

# Read input and execute

result = solution()

# Print result if function returns something
if result is not None:
    print(result)