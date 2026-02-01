lst = ["Sujan", 'S', 16, True]
print(lst)
print(lst[1])

lst.append("Red") # Insertion at the end
lst.insert(1, 4) # Insertion at specific index

lst.pop() # Removes the last item
lst.pop(1) # Removes element from specific index
lst.remove(16)


colors = ["Red", "Blue", "Green", "Orange", "Yellow"]
print(colors)
colors[1 : 4] = ["Purple", "White"]
print(colors)


# List Comprehension
names = ["Milo", "Sarah", "Bruno", "Anastasia", "Rosa"]
name_o = [item for item in names if "o" in item]
print(name_o)
name_4 = [item for item in names if len(item) > 4]
print(name_4)