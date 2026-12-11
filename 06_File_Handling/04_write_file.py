f = open("sample.txt", "w")
f.write("Line 1\n")
f.write("Line 2\n")
f.close()
import os
os.remove("sample.txt")
