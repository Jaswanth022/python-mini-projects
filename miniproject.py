Studentname = input("Student name: ")

Physics =int(input("enter Physics marks: "))
English =int(input("enter English marks: "))
Java = int(input("enter Java marks: "))
OS = int(input("enter OS marks: "))
AI = int(input("enter AI marks: "))


if  100 < Physics :
    print("invalid marks")

elif Physics >= 90 :
    print("A grade")

elif Physics >= 75 :
    print("B grade")

elif Physics >= 60 :
    print("C grade")

elif Physics >= 35 :
    print("D grade")

elif Physics < 35 :
    print("Fail")


if  100 < English :
    print("invalid marks")

elif English >= 90 :
    print("A grade")

elif English >= 75 :
    print("B grade")

elif English >= 60 :
    print("C grade")

elif English >= 35 :
    print("D grade")

elif English < 35 :
    print("Fail")
        

if  100 < Java :
    print("invalid marks")

elif Java >= 90 :
    print("A grade")

elif Java >= 75 :
    print("B grade")

elif Java >= 60 :
    print("C grade")

elif Java >= 35 :
    print("D grade")

elif Java < 35 :
    print("Fail")


if  100 < OS :
    print("invalid marks")

elif OS >= 90 :
    print("A grade")

elif OS >= 75 :
    print("B grade")

elif OS >= 60 :
    print("C grade")

elif OS >= 35 :
    print("D grade")

elif OS < 35 :
    print("Fail")


       
if  100 < AI :
    print("invalid marks")

elif AI >= 90 :
    print("A grade")

elif AI >= 75 :
    print("B grade")

elif AI >= 60 :
    print("C grade")

elif AI >= 35 :
    print("D grade")

elif AI < 35 :
    print("Fail")



Total = Physics + English + Java + OS + AI 

Percentage = (Total/500)*100

print("Student name:",Studentname)
print("Total marks:",Total)
print("Percentage:",Percentage)


if Physics > 35 and English > 35 and Java > 35 and OS > 35 and AI > 35 :
    print("CONGRATULATIONS YOU PASSED ALL THE EXAMS")

else :
    print("YOU FAILED IN THE EXAMS")

