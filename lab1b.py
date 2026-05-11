#take input of birthyear and name
name=input("Enter the name of the citizen: ")
birth_year=int(input("Enter the year of birth: "))

#give current year
cur_year=2026

#calculate age
age=cur_year-birth_year

#now display name and age
print("------PERSON DETAILS------")
print("Name: ",name)
print("Age: ",age)

#now check conditions
if age>=60:
    print(name," is a senior citzen")
else:
    print(name," is not a senior citizen")
    

