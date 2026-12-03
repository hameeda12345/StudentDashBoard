
print("===================")
print("  Student Dashboard  ")
print("===================")


NumberOfStudents = int(input("Enter Number of Students: "))
StudentList=[]
for i in range(NumberOfStudents):
    print("\n====Student ID:", i+1,"Details====")
    Studentid = int(input("Enter Student ID: "))
    Studentname = input("Enter Student Name: ")

    Subject1 = input("Enter Subject 1 Name: ")
    NumofHrspersubject1 = int(input("Enter Subject 1 Hours: "))

    Subject2 = input("Enter Subject 2 Name: ")
    NumofHrspersubject2 = int(input("Enter Subject 2 Hours: "))

    Subject3 = input("Enter Subject 3 Name: ")
    NumofHrspersubject3 = int(input("Enter Subject 3 Hours: "))

    Date = input("Enter Date (YYYY-MM-DD): ")

    TotalHours = (NumofHrspersubject1 +
                  NumofHrspersubject2 +
                  NumofHrspersubject3)

    average = TotalHours / 3

    print("Student ID:", Studentid)
    print("Student Name:", Studentname)
    print("------------------------")

    print("Subject 1:", Subject1)
    print("Study Hours:", NumofHrspersubject1)
    print("-----------------------")
    print("Subject 2:", Subject2)
    print("Study Hours:", NumofHrspersubject2)
    print("-------------------")
    print("Subject 3:", Subject3)
    print("Study Hours:", NumofHrspersubject3)

    print("Date:", Date)

    print("--------------------")
    print("Total Study Hours:", TotalHours)
    print("--------------------")

    print("Average Study Hours:", average)
    print("--------------------")

    if (TotalHours > 9):
        print("Your a good student")

    else:
        print("Your a bad student")

    student=[
        Studentid,
        Studentname,
        Subject1,
        NumofHrspersubject1,
        Subject2,
        NumofHrspersubject2,
        Subject3,
        NumofHrspersubject3,
        Date,
        TotalHours,
        average
        ]

    StudentList.append(student)

    for student in StudentList:
        print("\nStudent id:",student[0])
        print("Student Name:",student[1])
        print("Subject 1:",student[2])
        print("NumofHrspersubject1,:",student[3])
        print("Subject2:",student[4])
        print("NumofHrspersubject2:",student[5])
        print("Subject3:",student[6])
        print("NumofHrspersubject3:",student[7])
        print("Date:",student[8])
        print("TotalHours:",student[9])
        print("Average:",student[10])









