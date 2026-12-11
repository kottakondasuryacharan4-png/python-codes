x = 10
def func():
    y = 5
    print("Local:", y)
    print("Global inside:", x)
func()
print("Global outside:", x)
