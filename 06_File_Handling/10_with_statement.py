with open("with.txt", "w") as f:
    f.write("Inside with statement")
import os
os.remove("with.txt")
