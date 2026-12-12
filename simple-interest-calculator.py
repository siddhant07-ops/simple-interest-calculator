
# Simple Interest Calculator

print("================================")
print("     SIMPLE INTEREST CALCULATOR")
print("================================")

# Taking input from the user
principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Annual Interest Rate (%): "))
time = float(input("Enter Time (in years): "))

# Calculating Simple Interest
simple_interest = (principal * rate * time) / 100

# Calculating Total Amount
total_amount = principal + simple_interest

# Displaying results
print("\n--------- RESULT ---------")
print("Principal Amount:", principal)
print("Interest Rate:", rate, "%")
print("Time:", time, "years")
print("Simple Interest:", round(simple_interest, 2))
print("Total Amount:", round(total_amount, 2))
print("==========================")
