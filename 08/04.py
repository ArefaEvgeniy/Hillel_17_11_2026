def bread(ihor):
    def wrapper_1():
        print("/---------\\")
        ihor()
        print(r"\_________/")
    return wrapper_1


def vagitables(nastia):
    def wrapper_2():
        print("-tomato-")
        nastia()
        print("-cucumber-")
    return wrapper_2


@bread  # sandwich = bread(sandwich)
@vagitables  # sandwich = vagitables(sandwich)
def sandwich():
    print("sandwich")


sandwich()
