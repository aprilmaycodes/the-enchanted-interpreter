# Gold amount as variable
total_gold = 85

# Merchant prices as variables
herb_cost = 4
salt_cost = 6
vial_packs_cost = 9
vial_cost = 2

discount = 12
tax_rate = .08

# Prompt for input for each item
herb_amount = int(input("How many herb bundles? "))
salt_amount = int(input("How many moon salt jars? "))
pack_amount = int(input("How many vial packs? "))
vial_amount = int(input("How many individual vials? "))

# Do the calculations
herb_total = herb_amount * herb_cost
salt_total = salt_cost * salt_amount
packs_total = pack_amount * vial_packs_cost
vial_total = vial_amount * vial_cost

subtotal = herb_total + salt_total + packs_total + vial_total # Sum the item totals
after_discount = subtotal - discount # subtract the discount
tax_amount = after_discount * tax_rate # calculate the tax amount
final_total = after_discount + tax_amount # add the tax to determine the final total


# Print the receipt
print("\n--------------------------")
print("   Merchant's Receipt")
print("--------------------------")

print(f"Herb Bundles ({herb_amount}): {herb_total} gold")
print(f"Moon Salt Jars: ({salt_amount}): {salt_total} gold")
print(f"Potion Vial Packs ({pack_amount}): {packs_total} gold")
print(f"Individual Potion Vials ({vial_amount}): {vial_total} gold")

print(f"\nSubtotal: {subtotal} gold")
print(f"After discount: {after_discount} gold")
print(f"Final total after tax: {final_total} gold")

# Bonus Challenge: 
can_afford = total_gold > final_total # returns True
print(f'\nCan afford: {can_afford}')
