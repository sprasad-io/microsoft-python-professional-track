# Imagine you're heading to the grocery store, but you keep forgetting items you need.
# It's frustrating and leads to multiple trips! Wouldn't it be great to have a digital helper to keep track of your
# shopping list?

# That's where Python comes in. You'll build a simple program that lets you add items to your virtual grocery list,
# load items from a CSV file, and manage your shopping list efficiently. No more forgotten milk or eggs!

# In this activity, you will:

# * Create and manage a dynamic grocery list using Python lists.
# * Load items from a CSV file into your grocery list.
# * Add items to the list using the `append()` method.
# * Remove items from the list using the `remove()` method.

# Import a powerful tool called "pandas" that you'll use to work with and organize data easily
import pandas as pd
import os

file_name = "grocery_list.csv"

if os.path.exists(file_name):
    # Load the grocery list from the CSV file
    grocery_list_df = pd.read_csv(file_name)
    # print(type(grocery_list_df))  # Check the type of the loaded data
    # print(grocery_list_df)  # Print the DataFrame to inspect its contents
    # print("-----------------------------------------------------------")
    # Extract the items from the DataFrame and store them in a list
    grocery_list = grocery_list_df["item"].tolist()
    # Print the grocery list and inspect the output
    print(grocery_list)
else:
    print(f"Error: The file '{file_name}' was not found in the current directory.")
    print(
        "Please ensure you have followed the instructions on the Coursera site to extract the files from the zip archive."
    )

# You'll notice that your grocery list already has some items, but you might need a few more things!

# We can simulate the process of gathering user input to add items to your grocery list.
# Imagine that you want to enter the following items into your grocery list: "Kiwis" and "Raspberries".

# Add "Kiwis" and "Raspberries" into the `items_to_add` list and then run the cell.

# Add "Kiwis" and "Raspberries" to the list
items_to_add = ["kiwis", "raspberries"]

# Add items to the grocery list
for item in items_to_add:
    grocery_list.append(item)

# Print the grocery list to see the added items
print("-----------------------------------------------------------")
print(grocery_list)

# 1. Get user input
new_item = input(
    "Enter an item to add to your grocery list: "
)  # Ask the user for an item and store their input

# 2. Add the item to the list
grocery_list.append(new_item)  # Add the new item to the end of the grocery list

# 3. Print the updated list
print("-----------------------------------------------------------")

print("Updated list:", grocery_list)  # Show the user the updated grocery list

# Add "Cinnamon" and "Paprika" to the grocery list
grocery_list.append("Cinnamon")
grocery_list.append("Paprika")

# Print the updated grocery list
print("\nYour Updated Grocery List:")
print(grocery_list)

# Remove items from the grocery list
# Remove all occurrences of "eggs" and "apples" (case-insensitive)
if "grocery_list" in globals():
    items_to_remove = ["eggs", "apples"]
    grocery_list = [
        item for item in grocery_list if item.strip().lower() not in items_to_remove
    ]

    # Print the updated grocery list
    print("\nYour Updated Grocery List (after removing items):")
    print(grocery_list)
else:
    print("\nNo grocery list available to remove items from.")
