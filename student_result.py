name = input("Enter student name: ")

Physics = int(input("Enter Physics marks: "))
English = int(input("Enter English marks: "))
Java = int(input("Enter Java marks: "))
OS = int(input("Enter OS marks: "))
AI = int(input("Enter AI marks: "))

if (Physics < 0 or Physics > 100 or
    English < 0 or English > 100 or
    Java < 0 or Java > 100 or
    OS < 0 or OS > 100 or
    AI < 0 or AI > 100):

    print("Invalid marks entered")

else:
    Total = Physics + English + Java + OS + AI
    Percentage = (Total / 500) * 100

    print("Student Name:", name)
    print("Total Marks:", Total)
    print("Percentage:", Percentage)

    if Physics >= 35 and English >= 35 and Java >= 35 and OS >= 35 and AI >= 35:
        print("Status: PASS")

        if Percentage >= 90:
            print("Grade: A")
        elif Percentage >= 75:
            print("Grade: B")
        elif Percentage >= 60:
            print("Grade: C")
        else:
            print("Grade: D")

    else:
        print("Status: FAIL")
        print("Grade: FAIL")
