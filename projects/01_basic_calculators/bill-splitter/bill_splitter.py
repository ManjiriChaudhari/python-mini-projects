# Build a Bill Splitter

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.21

# Calculate the total bill
running_total = appetizers + main_courses + desserts + drinks
print(f"Total bill: ${running_total:.2f}")

# Calculate the tip (25%)
tip_percentage = 0.25
tip = running_total * tip_percentage
print(f"Tip amount: ${tip:.2f}")

# Total including tip
total_with_tip = running_total + tip
print(f"Total with tip: ${total_with_tip:.2f}")

# Split the bill
bill_per_person = total_with_tip / num_of_friends
print(f"Bill per person: ${bill_per_person:.2f}")

# Final rounded amount
each_pays = round(bill_per_person, 2)
print(f"Each person pays: ${each_pays}")
