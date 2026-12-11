f = open("lines.txt", "w")
f.write("L1\nL2\nL3")
f.close()
f = open("lines.txt", "r")
lines = f.readlines()
print(lines)
f.close()
import os
os.remove("lines.txt")
