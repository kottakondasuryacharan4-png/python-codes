f = open("append.txt", "w")
f.write("Initial text\n")
f.close()
f = open("append.txt", "a")
f.write("Appended text\n")
f.close()
import os
os.remove("append.txt")
