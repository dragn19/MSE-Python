full_name = input("Insert your full name: ")
space_loc = full_name.find(" ")

first_name = full_name[:space_loc]
first_name = first_name.capitalize()
print(first_name)
last_name = full_name[space_loc + 1:]
last_name = last_name.capitalize()
print(last_name)

print(f'Hi {first_name} {last_name}!')