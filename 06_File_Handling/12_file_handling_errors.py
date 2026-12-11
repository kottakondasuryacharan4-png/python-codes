try:
    f = open("non_existent.txt", "r")
except FileNotFoundError as e:
    print(e)
finally:
    print("Execution complete")
