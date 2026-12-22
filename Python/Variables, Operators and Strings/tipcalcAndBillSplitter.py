# Tip Calculator and Bill Splitter
print("--------------------------------------")
print("WELCOME TO AGAVE's restaurant")
food_bill = float(input('Please enter the food bill: '))
tip_percentage = float(input('Please enter in percentage the tip amount: '))
bill_share = int(input('Please enter the number of people expected to share the bill: '))

# ---Tip Calculator--
amount_in_tip = (tip_percentage * food_bill) / 100
print(f'Dear customer, the expected amount in tip is ${amount_in_tip:.2f}')

# --Bill Splitter--
total_amount_to_be_paid = food_bill + amount_in_tip
print(f'The total amount to be paid is ${total_amount_to_be_paid:.2f}')

individual_payment = total_amount_to_be_paid / bill_share
print(f'To complete the experience, you are each expected to pay ${individual_payment:.2f}')