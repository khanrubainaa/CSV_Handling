import csv

# Creating expenses.csv and writing 5 expense records
with open("expenses.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Writing the header
    writer.writerow(["date", "item", "amount"])

    # Writing expense rows
    expense_data = [
        ["30-11-2026", "Food", 250],
        ["30-11-2026", "Travel", 100],
        ["29-11-2026", "Shopping", 500],
        ["29-11-2026", "Books", 300],
        ["28-11-2026", "Snacks", 150]
    ]

    writer.writerows(expense_data)

print("Expenses saved successfully!")

# Reading the file using csv.reader
print("\nAll Expense Records:")

with open("expenses.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

# Reading using csv.DictReader
print("\nItem and Amount:")

with open("expenses.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["item"], ":", row["amount"])

# Calculating the total expense
total_amount = 0

with open("expenses.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_amount += float(row["amount"])

print("\nTotal Expense:", total_amount)

# Appending one new expense without deleting old data
with open("expenses.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["30-11-2026", "Stationery", 200])

print("\nNew expense added successfully!")
