name=input("Enter the name of the Student: ")
usn=input("Enter the student USN: ")

#entering the marks of the subject
 
m1=int(input("Enter the marks in Subject 1: "))
m2=int(input("Enter the marks in Subject 2: "))
m3=int(input("Enter the marks in Subject 3: "))

#calcualting the total and percentage

total=m1+m2+m3
per=(total/300)*(100)

#display evrythig 

print("\n     Student Details   ")
print("STUDENT NAME: ",name)
print("STUDENT USN: ",usn)
print("Marks in Subject 1:",m1)
print("Marks in Subject 2:",m2)
print("Marks in Subject 3:",m3)


#total and percentage


print("\nTotal marks scored: ",total)
print("percentage",per,"%")

