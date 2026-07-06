letter = "Hey my name is {} and i am from {}"
country = "India"
name = "Aditya"
# print(letter.format(name,country)) # string formating
# print(f"Hey my name is {name} and i am form {country}") #same output

# txt = "for only {price: .2f} dollars"  # .2f will take value upto 2 decimal place
# print(txt.format(price=49.0999))

# /if we have to print as it is
print(f"Hey my name is {{name}} and i am form {{country}}")
