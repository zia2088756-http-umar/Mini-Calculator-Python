# Calculator

Rent = int(input("Enter the Total Rent Amount =  "))
Food = int(input("Enter the Total Food Amount =  "))
Electricity_Bill = int(input("Enter the Total Electricity Bill =  "))
Charge_Per_Unit = int(input("Enter the Charge Per Unit =  "))
Persons = int(input("Total Number of Persons Live =   "))

Total_Bill_Amount = Electricity_Bill * Charge_Per_Unit

Total_Amount = (Rent + Food + Total_Bill_Amount) // Persons

print("Total Amount Per Person = ", Total_Amount)
