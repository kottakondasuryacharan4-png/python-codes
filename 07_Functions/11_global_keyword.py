x = 10
def func():
    global x
    x = 20
    print("Inside:", x)
func()
print("Outside:", x)
