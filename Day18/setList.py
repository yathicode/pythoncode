# #adding to the set  vs appending to the list and printing
#
# set_a = {2,5,6,7,7}
# set_a.add(8)
# print(set_a)
# print(f"lenght of set before popping is:",len(set_a))
# for i in range (1,5):
#     print(set_a.pop())
#
# print(f"lenght of set after popping is :",len(set_a))
# print(set_a)
#
# list_a = [2,5,6,7,7]
# list_a.append(8)
# print(list_a)

#how to access elements of the set

set_new = {45,67,23,43,56,532,985}

for i in set_new:
    print(i)

set_sorted = sorted(set_new)
print(set_sorted)
# print(f"max value is :", max(set_new))
print(f"max value is :", set_sorted[-1])
# print(f"min value is :", min(set_new))
print(f"min value is :", set_sorted[0])

#convert a list to set - to remove duplicates

list_b = [34,56,23,45,45,23,34]
set_b = set(list_b)

print(set_b)
for i in range (1,5):
    set_b.add(i)
print(set_b)

list_b_modified = list (set_b)
print(list_b_modified)