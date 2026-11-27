
energy_lvl = input("What is the lantern's energy level? ")
energy_lvl = int(energy_lvl) # You could do this on one line or break it into separate lines
# energy_lvl = int(input("What is the lantern's energy level? "))

if energy_lvl < 30:
    message = "The flame is too weak. Feed the flame."
elif energy_lvl <= 70:
    message = "The flame is steady. Leave it alone."
else:
    message = "The flame is too strong. Release the excess energy."


print("\n-------------------------------")
print("\tLantern's Gauge")
print("-------------------------------")
print(f"Energy level: {energy_lvl}")
print(message)
