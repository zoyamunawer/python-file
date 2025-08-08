
#


###############LRS###############

print("SignUp")
name=input("Enter your Name")
email=input("Enter your Email")
password=input("Enter your Password")
contact=input("Enter your Contact Number")

print("LogIn")
emailLogin=input("Enter your Email login")
passwordLogin=input("Enter your Password login")
if email==emailLogin and password==passwordLogin:
    print("Welcome to our Store")
else:
    print("Incorrect email or Password")



    print("MarkSheet Of Class 10")
studentRollNumber = input("Enter Student Rollnumber")
studentName = input("Enter Student Name")
studentAge = input("Enter Student Age")
studentClass=input("Enter Student Class")

print("student Rollnumber",studentRollNumber)
print("student Name",studentName)
print("student Age",studentAge)
print("student Class",studentClass)
print("Welcome to your student report card")

eng=float(input("Enter English Marks"))
urdu=float(input("Enter URDU Marks"))
maths=float(input("Enter Maths Marks"))
physics=float(input("Enter Physics Marks"))
biology=float(input("Enter Biology Marks"))
chemistry=float(input("Enter Chemistry Marks"))
obtainedMarks=eng+urdu+maths+physics+biology+chemistry
percentage=obtainedMarks/600*100
print("ObtainedMarks",obtainedMarks)
print("Percentage",percentage)
if percentage<=100 and percentage>=90:
    print("Grade A1")
elif percentage<=89 and percentage>=80:
    print ("Grade A")
elif percentage<=79 and percentage>=70:
    print("Grade B")
elif percentage<=69 and percentage>=60:
    print("Grade C")
elif percentage <= 59 and percentage >= 50:
    print("Grade D")
elif percentage <= 49 and percentage >= 40:
    print("Just passed")
else:
    print("Fialed")
    print("Program #2")
    num=int(input("Enter Your Number"))
    if num< 0:
        print("positive", num)
    else:
        print("negative"
              "",num)

        print("Program#3")
        if num%2==0:
            print("Even number",num)
        else:
            print("Odd number",num)

            print("Program#4")
year=int(input("Enter Your Year"))
if year%5==0:
    print("its leap Year")
else:
    print("IS not a Leap Year")









