classes = [] # this is an empty list

class_name= input ("  how many classes are you taking this semester ?") # prompt that is asking user to input the
# of classes they are taking this semester

while class_name.lower() != "done": # The user will enter "done" so the list can end when they are finished  entering
    classes.append(class_name)  # Add the class to the list
    class_name = input("Class name: ")  # Ask for the next class

print(f"\nYour  classes this semester:")
for course in classes:
    print(course)
