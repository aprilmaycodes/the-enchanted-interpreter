# BOOLEANS
# true_value = True
# false_value = False

# print(True)
# print(true)

# NONE
# no_value = None

# print('' == no_value)
# print(0 == no_value)

# print(no_value)



# CHECKING TYPES WITH type()
# example = None

# print(type(example))

# example_type = type(example)
# print(example_type)



# TYPE CASTING
# user_age = input("How old are you?")
# user_age = int(user_age)

# age_in_decade = user_age + 10
# print(f"You will be {age_in_decade} in 10 years")

# # print(type(user_age))

# SOME NOTES ABOUT TYPE CASTING
# pi = 3.9
# pi_int = int(pi)
# print(pi_int)

# # FALSEY VALUES
# 0
# None
# ''
# []
# {}

# # TRUTHY VALUES
# # Everything else
# 0.0000000001
# 'False'

#Some things cannot be converted to certain types
#print(int('Hello')) # Error
#print(int(None)) # Error

# Almost anything can be converted to a string
# print(str(None))
# print(str(True))



# EXERCISE
number_one = input("Enter an integer: ")
number_one = int(number_one)
number_two = float(input("Enter a float: "))

answer = number_one * number_two
# f string version
print(f"{number_one} times {number_two} is {answer}")

# concatenation version - must convert numeric types to strings
print(str(number_one) + " times " + str(number_two) + " is " + str(answer))


