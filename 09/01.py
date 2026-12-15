def func(a="shout"):
    def wishper(text="Hi"):
        return text.lower() + "..."

    def shout(text="Hi"):
        return text.upper() + "!!!"

    if a == "shout":
        return shout
    else:
        return wishper


result = func()
print(result)
print(result())
print(result("Anastasia"))
res = func("RRR")
print(res("Anastasia"))
print(func("something")("Oleh"))
print(func("shout")("Oleh"))
