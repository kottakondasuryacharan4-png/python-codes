s = "Hello"
try:
    s[0] = "h"
except TypeError as e:
    print(e)
s = "h" + s[1:]
print(s)
