# Write a program that can perform union operation on 2 lists
# Example:
# Input:
# [1,2,3,4,5,1]
# [2,3,5,7,8]
# Output:
# [1,2,3,4,5,7,8]
list1 = [1,2,3,4,5,1]
list2 = [2,3,5,7,8]
union_list = []
for i in list1:
    if i not in union_list:
        union_list.append(i)
for j in list2:
    if j not in union_list:
        union_list.append(j)
print(union_list)