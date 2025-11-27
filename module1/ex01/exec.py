import sys

if len(sys.argv) < 2:
    #print("Usage: python rev.py <string>")
    sys.exit()

s = " ".join(sys.argv[1:])
result = s[::-1].swapcase()

print(result)
