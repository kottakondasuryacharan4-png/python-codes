def func(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)
func(1, 2, 3, a=10, b=20)
