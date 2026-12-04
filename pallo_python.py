#for a more detailed explanation of the proposed code logic in the actual Pallo application, please see the .readme attached.
# first, imports,  and function definition
#Llists initialize inside functions to prevent double - counting with multiple iterations in the while loop
import csv

def total_spend():
    spend_total = 0
    for transaction in transactions:
        amnt = float(transaction['Amount'])
        if amnt < 0:
            spend_total += abs(amnt)
    return spend_total
# only allows expenses to be totaled, but converts to abs so spend is positive
def trans_edit_logic(transaction):
        print("""What would you like to edit?
1. Description
2. Date
3. Amount
4. Category
5. Exit""")
        selection3 = int(input("Enter your selection (1-5): "))
        if selection3 == 1:
            new_description = input("Enter the new description: ")
            transaction['Description'] = new_description
        elif selection3 == 2:
            new_date = input("Enter the new date (MM/DD/YYYY): ")
            transaction['Date'] = new_date
        elif selection3 == 3:
            new_amount = float(input("Enter the new amount: "))
            transaction['Amount'] = new_amount
        elif selection3 == 4:
            new_category = input("Enter the new category: ")
            transaction['Category'] = new_category
        elif selection3 == 5:
            return

# start of program
filename = 'data.csv'
#could change filename to what;s appropriate if this was actually implemented
with open(filename, 'r') as file:
    reader = csv.DictReader(file)
    transactions = list(reader)
#reader executes prior to the while looop so transactions are saved before any user selections
#user/site function calls
while True:
    print("""Welcome to the Pallo Python application! Select an option from the menu below:
1. View total amount spent
2. View cash flow summary
3. View spending by category
4. View/edit a transaction
5. Exit the application""")
# we would integrate the program with the website in practice, which would act as an simpler interface for the user, but the logic remains the same for this example.
    selection = int(input("Enter your selection (1-5): "))
    if selection == 1:
        total = total_spend()
        print(f"Total amount spent: ${total:.2f}")
    elif selection == 2:
        credits = []
        debits = []
# we initialize credits and debits here so they are reset with each selection of this option, otherwise they would add the same transactions each iteration.
        for transaction in transactions:
            amount = float(transaction['Amount'])
#float is needed in order to retain cents and allow comparison with ints (0)
            if amount > 0:
                credits.append(amount)
            else:
                debits.append(amount)
        print(f"Total credits: ${sum(credits):.2f}")
        print(f"Total debits: ${sum(debits):.2f}")
        print(f"Net cash flow: ${sum(credits) + sum(debits):.2f}")
# prints regarding cash flow are formatted with float and $ for a cleaner output
    elif selection == 3:
        category_totals = {}
        for transaction in transactions:
            amount = float(transaction['Amount'])
            if (amount) < 0:    
                category = (transaction['Category'])
                if category not in category_totals:
# allows for only unique catys to be added
                    category_totals[category] = 0
                category_totals[category] += abs(amount)
#converts to abs so spend is positive
        for category, total in category_totals.items():
            print(f"Total spent in {category}: ${total:.2f}")
    elif selection == 4:
        print("""How would you like to edit a transaction?
        1. Find transaction by description
        2. Find transaction by date
        3. Find transaction by amount
        4. Find transaction by category
        5. Exit""")
# in practice, there would need to be exceptions and error handling for invalid inputs, but for the sake of this example, we will assume the user inputs valid data exactly
        selection2 = int(input("Enter your selection (1-5): "))
        if selection2 == 1:
            description = input("Enter the description of the transaction: ")
            for transaction in transactions:
                if transaction['Description'] == description:
                    print(transaction)
                    print("Would you like to edit this transaction? (y/n)")
                    if input() == 'y':
                        trans_edit_logic(transaction)
        elif selection2 == 2:
            date = input("Enter the date of the transaction (MM/DD/YYYY): ")
            for transaction in transactions:
                if transaction['Date'] == date:
                    print(transaction)
                    print("Would you like to edit this transaction? (y/n)")
                    if input() == 'y':
                        trans_edit_logic(transaction)
        elif selection2 == 3:
            amount = float(input("Enter the amount of the transaction: "))
            for transaction in transactions:
                if float(transaction['Amount']) == amount:
                    print(transaction)
                    print("Would you like to edit this transaction? (y/n)")
                    if input() == 'y':
                        trans_edit_logic(transaction)
        elif selection2 == 4:
            category = input("Enter the category of the transaction: ")
            for transaction in transactions:
                if transaction['Category'] == category:
                    print(transaction)
                    print("Would you like to edit this transaction? (y/n)")
                    if input() == 'y':
                        trans_edit_logic(transaction)
# we can reuse the edit logic, because the user can edit any transaction they find, regardless of how they found it.
        elif selection2 == 5:
            continue
    elif selection == 5:
        break

