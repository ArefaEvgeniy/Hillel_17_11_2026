print("Start")
a = [1, 4, 6, "ee"]
b = 100

try:
    print("Processing...")
    c = (b + 200) / a[3]
    print("End of processing")
    print("-----")
except (ZeroDivisionError, IndexError) as error:
    print("An error occurred:", error)
    print("Error: Division by zero")
    c = None
except LookupError:
    print("An error occurred: LookupError")
    c = -100
# except TypeError:
#     print("An error occurred: TypeError")
#     c = 0
# except Exception as error:
#     print("An error occurred:", error)
#     c = None
else:
    print("No errors occurred.")
finally:
    print("Cleaning up resources...")

print("End of program")

print("Result:", c)
