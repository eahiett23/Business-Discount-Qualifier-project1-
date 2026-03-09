# Thursday Project 1: Business Discount Qualifier
# Name: Ellis Hiett
# Date: Jan 27, 2026

print("=" * 40)
print("    DISCOUNT QUALIFICATION SYSTEM")
print("=" * 40)
print()

# Step 1: Collect customer information
customer_name = input("Enter customer name: ")
purchase_amount = float(input("Enter purchase amount: $"))
is_loyalty_member = input("Is customer a loyalty member? (yes/no): ").lower()

# Initialize variables
loyalty_discount = 0
birthday_discount = 0
volume_discount = 0
senior_discount = 0
first_time_discount = 0
disc_over = 0 #variable to use when discounts have exceeded 35% 

# Step 2: Process loyalty membership
if is_loyalty_member == "yes":
    years_member = int(input("How many years as a member?: "))
    #Determine loyalty tier discount based on years and purchase amount
    # Gold: 5+ years, purchase > $100 → 20%
    # Silver: 2-4 years, purchase > $100 → 15%
    # Bronze: 0-1 years, purchase > $150 → 10%
    if years_member >= 5 and purchase_amount > 100:
        loyalty_discount = 20
    elif 2<= years_member <=4 and purchase_amount > 100:
        loyalty_discount = 15
    elif 0 <=years_member <=1 and purchase_amount > 150:
        loyalty_discount = 10

# Step 3: Check for special occasions
is_birthday = input("Is it their birthday month? (yes/no): ").lower()
if is_birthday == "yes":
    birthday_discount = 5
is_first_time = input("Is this their first purchase? (yes/no): ").lower()
#If first time AND not a loyalty member, add 10% first-time discount
if is_first_time == "yes" and is_loyalty_member == "no":
    first_time_discount = 10

# Step 4: Check age for senior discount
age = int(input("Enter customer age: "))
#  If age >= 65, add 5% senior discount
if age >=65:
    senior_discount = 5

# Apply volume discount if no loyalty discount
# Over $500 → 25%
# Over $300 → 15%
# Over $150 → 10%
if loyalty_discount == 0:
    if purchase_amount > 500:
        volume_discount = 25
    elif purchase_amount > 300 >= 500:
        volume_discount = 15
    elif purchase_amount > 150 >=300:
        volume_discount = 10

#Calculate total discount
#Add all applicable discounts together
total_disc = loyalty_discount + birthday_discount + volume_discount + senior_discount + first_time_discount
#Enforce maximum discount cap
if total_disc > 35:
    total_disc = 35
    disc_over = 1

#Calculate dollar amounts
discount_amount = purchase_amount * (total_disc / 100)
final_price = purchase_amount - discount_amount

# Display results/reciept
print()
print("=" * 40)
print("         DISCOUNT BREAKDOWN")
print("=" * 40)
print()
print("Customer: ", customer_name)
print(f"Original Amount: ${purchase_amount:,.2f}")
print()
print("Discounts Applied:")
#display discounts
if total_disc == 0:
    print()
    print("NONE")
if loyalty_discount != 0:
    print(f"Loyalty Discount = {loyalty_discount}%")
if birthday_discount != 0:
    print(f"Birthday Discount = {birthday_discount}%")
if volume_discount != 0:
    print(f"Volume Discount = {volume_discount}%")
if senior_discount != 0:
    print(f"Senior Discount = {senior_discount}%")
if first_time_discount != 0:
    print(f"First Time Discount = {first_time_discount}%")
print()
if disc_over == 1:
    print("Total discount amount has exceeded the limit, setting total discount to limit")
print("-" * 25)
#display final totals
print()
print(f"Total Discount= {total_disc}%")
print(f"Discount Amount= ${discount_amount:,.2f}")
print(f"Final Price= ${final_price:,.2f}")
print()
print("Thank you for shopping with us, have a wonderfull day!")
print("_" * 40)

#test
print(loyalty_discount , birthday_discount , volume_discount , senior_discount , first_time_discount, total_disc)
print(customer_name , purchase_amount , is_loyalty_member , is_birthday)
print(discount_amount , final_price)