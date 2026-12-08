sbj= input("Enter your sbj: ")
mark1 = int(input("Enter your mark: "))
sbj= input("Enter your sbj: ")
mark2= int(input("Enter your mark: "))
sbj= input("Enter your sbj: ")
mark3 = int(input("Enter your mark: "))
sbj= input("Enter your sbj: ")
mark4 = int(input("Enter your mark: "))
total = mark1 + mark2 + mark3 + mark4 
print("this is your total:", total)
percentage = total / 400 * 100
print("Your percentage is:",percentage)
if percentage >= 80:
    print("Grade: A+")
elif percentage >= 70:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")