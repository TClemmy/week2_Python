# 1. Creating empty list
my_list = []
# 2. Append elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# 3. Insert 15 in second position
my_list.insert(1,15)
# 4. Extend my_list with anoth list
my_list1 = [50,60,70]
my_list.extend(my_list1)
# 5. Remove last element from my_list
del my_list[-1]
# 6. Sort my_list in ascending order
my_list.sort()
# 7. Find & print index of the value 30 in my_list
x_index = my_list.index(30)
print("List: ", my_list)
print("Index of the value 30 is: ", x_index)
