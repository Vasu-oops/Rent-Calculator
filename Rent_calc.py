print("BILL")

Elec_bill = int(input("Enter your Electricity bill amount: "))
Room_rent = int(input("Enter your Room rent: "))
Snacks = int(input("Enter your Snacks bill amount: "))

Total = Elec_bill + Room_rent + Snacks

num_people = int(input("Enter number of people: "))

pp = Total / num_people

print("\nAmount to be paid by:")

for i in range(num_people):
    name = input(f"Enter name of person {i+1}: ")
    print(f"{name} = {pp}")




























