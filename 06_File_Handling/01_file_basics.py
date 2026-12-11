f = open("test.txt", "w")
f.write("Hello File")
f.close()
import os
os.remove("test.txt")
