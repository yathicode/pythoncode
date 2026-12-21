
#print  highest number from the list

my_list = [24,45,67,32,98,8,98,123,34,123,124]

#find the max value of the list using built in functions
#
# print(max(my_list))
# max_value = my_list[0]
# for item in my_list:
#         if item > max_value:
#             max_value = item
#
# print(max_value)


#print 2nd highest number from the list using built in  functions

# my_list = [24,45,67,32,98,8,98,123,34,123,124]
# print(max(my_list))
#max_value = my_list[0]
# my_sorted_list = sorted(my_list)
# print(my_sorted_list)
# print(my_sorted_list[len(my_sorted_list)-2])

#find the second highest number in the list using core logic and not built in functions

max_value = None
Second_max_value = None

for i in my_list:
        if max_value is None or i > max_value:
                Second_max_value = max_value
                max_value = i
        elif i != max_value and (Second_max_value is None or i>Second_max_value):
                Second_max_value = i

print(f"Max value is: ",max_value)
print(f"second max value is: ",Second_max_value)

