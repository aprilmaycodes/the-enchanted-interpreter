x = 4 # assignment operator
is_equal = x == 4 # EQUALITY OPERATOR

print(is_equal)

# COMPARISON OPERATORS
# Equality Operator: ==
# Inequality Operator: !=

print(10 != 7)
print(10 != 10)


# >
# <
# >=
# <=

# # Greater than
print(10 > 7) # True
print(7 > 10) # False

# # Less than
print(7 < 10) # True
print(10 < 7) # False 

# # Greater than or equal to
print(10 >= 10) # True
print(10 >= 11) # False

# # Less than or equal to
print(10 <= 10) # True
print(11 <= 10) # False


# COMPARING STRINGS

print("cat" == "dog")
print("cat" != "dog")
print("cat" == "Cat")

# IF STATEMENTS

temp = 68

if temp > 70:
    print("It's warm outside")

print("It is Sunday")


# ELSE
temp = 68

if temp > 70:
    print("It's warm outside.")
else:
    print("It's not warm outside.")

# ELIF

temp = 85

if temp > 80:
    print("It's hot outside.")
elif temp > 60:
    print("It's pretty nice actually.")
else:
    print("Bring a jacket.")


# EXERCISE

score = 71

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")


