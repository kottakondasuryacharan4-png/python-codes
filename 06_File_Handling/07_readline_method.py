f = open("lines.txt", "w")
f.write("Line 1\nLine 2\nLine 3")
f.close()
f = open("lines.txt", "r")
print(f.readline())
print(f.readline())
f.close()
import os
os.remove("lines.txt")
