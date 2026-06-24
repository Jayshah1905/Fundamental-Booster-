print("\t\t\tWelcome To The Personal Data Collector Model") # welcome message


#take details from user.

name = (input("Enter Your Name :"))
age = int(input("Enter Your Age :"))
height = float(input("Enter Your Height In Cm :"))
fav_num =int(input("Enter Your Favorite Number:"))

birth_year=2026-age

# print the details of user.

print("\n ...... your inromation is above the under ......")
print("Name:",name)
print("Age:",age)
print("Height:",height)
print("Favorite Number:",fav_num)
print("Birth Year Aproximately To Your Age:",(age),"\n",(birth_year))

#show the data type and memory address of the variables.

print("\n ......Data Type and Memory Addresses......")

print("Name:",type(name))
print("Name:",id(name))

print("Age:",type(age))
print("Age:",id(age))

print("Height:",type(height))
print("Height:",id(height))

print("Favorite Number:",type(fav_num))
print("Favorite Number:",id(fav_num))


#exaple of type casting.

print("\n ...... type casting ......")

height_int= int(height)

print("Origanl Height:",height)
print("Converted Height:",height_int)

print("\t\t\tThank You For Using The Personal Data Collector Model \t Good By!") # exit message
