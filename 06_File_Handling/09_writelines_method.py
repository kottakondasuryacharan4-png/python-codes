f = open("output.txt", "w")
f.writelines(["L1\n", "L2\n", "L3\n"])
f.close()
import os
os.remove("output.txt")
