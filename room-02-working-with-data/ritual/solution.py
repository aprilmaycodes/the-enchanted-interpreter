# Conversion rates
pinch_weight_to_tsp = 2
gill_to_cups = 0.5

# Original recipe (makes 1 jar)
salt_pinch_weights = 3
herb_oil_gills = 2

# Get input
jars = int(input("This recipe produces how many jars? "))

# Scale ingredients
scaled_salt = salt_pinch_weights * jars
scaled_oil = herb_oil_gills * jars

# Convert to modern units
salt_tsp = scaled_salt * pinch_weight_to_tsp
oil_cups = scaled_oil * gill_to_cups

# Print recipe card
print("\n------------------------------")
print("GRANDMA'S HEALING SALVE")
print(f"Yield: {jars} jars")
print("------------------------------\n")
print(f"\tMoon salt: {salt_tsp} teaspoons")
print(f"\tHealing herb oil: {oil_cups} cups")
print("\nStore in a cool dark place.")
print("------------------------------")