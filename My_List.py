# Step 1: Create the grocery list
grocery_list = []

# Step 2: Append initial items
grocery_list.append("Apples")
grocery_list.append("Bananas")
grocery_list.append("Carrots")
grocery_list.append("Dates")

# Step 3: Insert "Eggs" at the second position
grocery_list.insert(1, "Eggs")

# Step 4: Extend the list with more items
grocery_list.extend(["Grapes", "Honey", "Ice cream"])

# Step 5: Remove the last item (Ice cream)
grocery_list.pop()

# Step 6: Sort the list alphabetically
grocery_list.sort()

# Step 7: Find the index of "Carrots"
carrots_index = grocery_list.index("Carrots")
print(f"The index of 'Carrots' is: {carrots_index}")

# Bonus Challenge
if "Bananas" in grocery_list:
    print("Bananas are in your list!")
else:
    print("Bananas are missing!")
