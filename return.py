def years_to_18(age):
    if age <18:
        return 18 - age 
    elif age >=18:
        return 0
    
age = int(input("Enter your age: "))


print("Time left until 18:", years_to_18(age))
