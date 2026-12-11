f = open("new_file.txt", "x")
f.write("Created with x mode")
f.close()
import os
os.remove("new_file.txt")
