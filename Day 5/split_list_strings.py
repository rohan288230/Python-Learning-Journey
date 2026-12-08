# Split String of list on K character.
# Example 
# Input:
# ['CampusX is a channel', 'for data-science', 'aspirants.']
# Output:
# ['CampusX', 'is', 'a', 'channel', 'for', 'data-science', 'aspirants.']
list1 = ['CampusX is a channel', 'for data-science', 'aspirants.']
result = []
for i in list1:
    result.extend(i.split())
print(result)