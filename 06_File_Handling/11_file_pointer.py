with open("pointer.txt", "w+") as f:
    f.write("0123456789")
    print(f.tell())
    f.seek(5)
    print(f.tell())
    print(f.read(1))
import os
os.remove("pointer.txt")
