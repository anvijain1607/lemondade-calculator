'''

Step 1: Define and call greet_customer() to welcome every customer to the stand.

Step 2: Ask for the price per cup and the number of cups sold.

Step 3: Define and call calculate_total() to return the total cost using arguments.

Step 4: Round the total using the built-in round() function and print it.

Step 5: Define and call calculate_change() to return the change due.

Step 6: Define and call thank_you_message() to return a personalized closing line.

Step 7: Print the final lemonade stand receipt with every calculated value.

'''

def greet_customer():
    print("welcome to the lemonade stand ! ")
    print("Fresh lemonade, made just for you !")
greet_customer()
price_per_cup=int(input("enter the price per cup: ")) 
cups_sold=int(input("Enter number of cups sold: "))
def calculate_total(price,cups):
    total= price*cups
    return total
total_cost= calculate_total(price_per_cup,cups_sold)
rounded_total=round(total_cost,2)
print("total cost:",rounded_total)
amount_paid=float(input("enter amount paid by customer: "))
def calculate_change(paid,total):
    change=paid-total
    return change
change_due=calculate_change(amount_paid,rounded_total)
rounded_change=round(change_due,2)
def thank_you_message(cups):
    if cups>=5:
        return "wow big order, thank you for you support"
    else:
        return "thank you for stopping by stand, enjoy! "
closing_message= thank_you_message(cups_sold)
print(closing_message)

