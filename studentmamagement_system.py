students=[]
def add_student(sid,name,age,course,marks):
    for s in students:
            if s["sid"] == sid:
                print("ID already exists")
                return
            
    student = {
        "sid":sid,
        "name": name,
        "age": age,
        "course": course,
        "marks" : marks,
    }
    students.append(student)
    print(f" ADDED {name} WITH (ID:{sid})")

def view_all_students():
    if not students:
        print("NO STUDENT PRESENT")
        return
    
    for s in students:
        print("STUDENT DETAILS ARE : ")
        if s['marks']:
            avg=(sum(s["marks"])/(len(s["marks"])))
        else:
            avg=0

       
        print(f"[{s['sid']}] {s['name']} | Age: {s['age']} | Avg: {avg:.1f}")

def update_student(sid,**changes):
    for s in students:
        if s["sid"] == sid:
            s.update(changes)
            print(f"UPDATED SID:{sid} WITH {changes}")
            return
            
    print("STUDENT NOT FOUND")

def delete_student(sid):
    global students

    old_length = len(students)

    students = [s for s in students if s["sid"] != sid]

    if len(students) < old_length:
        print("STUDENT DELETED")
    else:
        print("STUDENT NOT FOUND")

def search_student():

    print("1:SEARCH BY STUDENT ID:")
    print("2:SEARCH BY NAME:")

    try:
                choice= int(input("ENTER YOUR CHOICE: "))
    except ValueError:
                print("ENTER THE VALID CHOICE!")
                return

    if choice == 1 :
        try:
            sid = int(input("ENTER YOUR STUDENT ID: "))
        except ValueError:
            print("ID MUST BE A NUMBER!")
            return
        
        for s in students :
            if s["sid"] == sid :
                print(f"STUDENT DETAILS FOUND")
                print(f"SID:{s['sid']} NAME :{s['name']} AGE :{s['age']} COURSE:{s['course']} MARKS :{s['marks']}")
                return
            
    elif choice == 2 :
            name=input("ENTER YOUR NAME :")
            for s in students :
                if  name.lower() in s["name"].lower() :
                    print(f"STUDENT DETAILS FOUND")
                    print(f"SID:{s['sid']} NAME :{s['name']} AGE :{s['age']} COURSE:{s['course']} MARKS :{s['marks']}")
                    return
    else:
         print("ENTER A VALID CHOICE !")
         return
                  
    print("STUDENT NOT FOUND!")


while True :
    print("\n----STUDENT MANAGEMENT SYSTEM----")
    print("1:ADD STUDENT")
    print("2:VIEW ALL STUDENTS")
    print("3:UPDATE STUDENT")
    print("4:DELETE STUDENT")
    print("5:SEARCH STUDENT")   
    print("6:EXIT\n")

    try:
        choice = int(input("ENTER YOUR CHOICE: "))
    except ValueError:
        print("PLEASE ENTER A NUMBER")
        continue

    if choice == 1:

        try:
            sid = int(input("ENTER YOUR STUDENT ID: "))
        except ValueError:
            print("ID MUST BE A NUMBER!")
            continue

        name=input("ENTER YOUR NAME :")

        try:
            age = int(input("ENTER YOUR AGE: "))
        except ValueError:
            print("AGE MUST BE A NUMBER!")
            continue

        course=input("ENTER YOUR COURSE :")

        marks=[]
        try:
            num_of_subjects = int(input("ENTER THE NUMBER OF SUBJECTS: "))
        except ValueError:
            print("ENTER A VALID NUMBER!")
            continue

        for i in range(num_of_subjects):
            while True:
                try:
                    mark = int(input(f"ENTER MARKS OF {i+1}: "))
                    marks.append(mark)
                    break
                except ValueError:
                    print("MARKS MUST BE A NUMBER!")
                    continue

        add_student(sid,name,age,course,marks)

    elif choice == 2:
        view_all_students()

    elif choice == 3:
        try:
            sid = int(input("ENTER YOUR STUDENT ID: "))
        except ValueError:
            print("ID MUST BE A NUMBER!")
            continue

        print("WHAT DO YOU WANT TO UPDATE:")
        print("1: NAME")
        print("2: AGE")
        print("3: COURSE")
        print("4: MARKS")
        try:
            new_choice = int(input("ENTER YOUR CHOICE: "))
        except ValueError:
            print("PLEASE ENTER A NUMBER!")
            continue

        if new_choice == 1:
            name = input("NEW NAME: ")
            update_student(sid, name=name)

        elif new_choice == 2:
            try:
                    age = int(input("NEW AGE: "))
            except ValueError:
                    print("AGE MUST BE A NUMBER!")
                    continue
            update_student(sid, age=age)

        elif new_choice == 3:
            course = input("NEW COURSE: ")
            update_student(sid, course=course)

        elif new_choice == 4:
            try:
                marks = list(map(int, input("ENTER MARKS: ").split()))
            except ValueError:
                print("MARK MUST BE A NUMBER!")
                continue

            update_student(sid, marks=marks)

        else:
            print("INVALID CHOICE!")

    elif choice == 4:
        try:
            sid = int(input("ENTER YOUR STUDENT ID: "))
        except ValueError:
            print("ID MUST BE A NUMBER!")
            continue
        delete_student(sid)

    elif choice == 5:
        search_student()

    elif choice == 6 :
         print("EXITING...")
         break
    
    else:
        print("ENTER A VALID CHOICE!")
        
                
    
        
        

