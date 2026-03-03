from Python_algorithms_package import *

numbers = [1, 3, 4, 2, 5, 7, 3, 4]
my_target = 7
result = linear_search(numbers, my_target)
print("Linear search index:", result)

result = binary_search(sorted(numbers), my_target)
print("Binary search index:", result)

my_dict = {1: "a", 7: "b", 3: "c"}
result = hash_map_search(my_dict, my_target)
print("Hash map search result:", result)

print("Bad sort:", bad_sort(numbers))
print("Built-in sort:", sort(numbers))


