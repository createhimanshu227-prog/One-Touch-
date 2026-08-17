# Expense Tracker Project


expensesList = [] # list of expenses in form of dic
print("Welcome to Expense Tracker : Khrcha kam kiya karo")  

while True :
    print("====MENU====")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = int(input("please enter your choice : "))

    #Add Exoense
    if(choice ==1):
        date= input("kis date par khrcha kiya tha? :  ")
        category= input("kis type ka khrcha kiya? (Food, Travel, Body Use, Makeup, Cinema, Books, Dress ):")
        description= input("Aur detail dedo:")
        amount= float(input("Enter the amount:"))

        expense={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("/n DONE bro. Expenses is Added successfully")

# 2. VIEW ALL EXPENSES
    if(choice == 2):
        if( len(expensesList)==0):
            print("No Expenses Added.")
        else:
            print("===== Ye y Aapka sara Expense ======")
            count= 1
            for eachkhrcha in expensesList:
                print(f"khrcha Number {count} -> {eachkhrcha["date"]}, {eachkhrcha["category"]}, {eachkhrcha["description"]}, {eachkhrcha["amount"]}")   
                count= count + 1


#3 VIEW Total Spending
    elif(choice == 3):
        total=0
        for eachKhrcha in expensesList:
            total = total + eachKhrcha["amount"]
        print("/n TOTAL KHRCHA =", total)


#4 EXIT
    elif(choice ==4):
        print("Thank You aapne hamara system use kiya")
        break

    else:
        print("INVAID CHOICE. Try Again")
        





