# l= list(("Apple", "Banana", "Cherry"))
# print(l, type(l))

# empty_list = list()
# print(empty_list, type(empty_list))

# single_item_list = list("Atul")
# print(single_item_list, type(single_item_list))


list = [1, 2, 3, 4 , 8, 6, 7]
def is_sorted(list):
    for i in range(len(list)-1):
        if list[i] > list[i + 1]:
            return False
    return True

if is_sorted(list):
    print(f"list is sorted")
else:
    print("list is not sorted")
