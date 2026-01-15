name = input ("Please Enter your name :") # prompt to ask user for there name

birthday_month = input ("Please enter the month you were born in :") # prompt to ask user for their birth month

print(f"\nHello, {name}") # this will print the users name they have given

if birthday_month.lower()== "october": # this will check if  the users birthday month is october and will convert  to lower case even if user puts it in all caps
    print("Happy birthday month!") # if it is october it will print this message



