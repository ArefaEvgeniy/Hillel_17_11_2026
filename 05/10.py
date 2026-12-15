from collections import defaultdict


grouped = defaultdict(lambda: 5)

grouped.update({"key3": 1, "key4": 2, "key5": 3})
print(grouped["key1"])
print(grouped["key2"])
print(grouped["key3"])
print(grouped)
