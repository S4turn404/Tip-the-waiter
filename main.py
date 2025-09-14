#Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant.
#Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), 
# this function calculates the total amount you should pay.


def total_calc(tip,amount):
    return(f"{amount * tip * 0.01 + amount} is the total.")

amount = float(input("Enter your price: "))
tip = int(input("Emter your tip."))

print (total_calc(tip,amount))