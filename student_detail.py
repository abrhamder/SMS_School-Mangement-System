from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import datetime # used to get current year
import sql  # branch insert, update, and delete queries

current_year = datetime.datetime.now().year


def Student_Detail():
    while True:
        print("\n===============================")
        print("/Main/Student-Detail")                          
        print("===============================")
        print()                                 
        print("1. View Student")
        print("2. Search Student")
        print("3. Return\n")

        choice = fn.inputs("choice", "int")

        if choice == 1:
            while True:
                print("\n===============================")
                print("/Main/Student-Detail/View-Student")           
                print("===============================")
                print()                                 
                print("1. View All Student")                
                print("2. View All Student In Specfic Class")
                print("3. View All Student In Specfic Section")   
                print("4. Return\n")

                choice = fn.inputs("choice", "int")

                if choice == 1:
                    branch = fn.branch_select()

                    if branch:
                        branch_id, branch_name = branch  

                        students = sql.select_by_branch(table="student", branch_id=branch_id)

                        if students:
                            datas = []
                            No = 1

                            for stu in students:
                                data = [No, stu["student_id"], stu["first_name"],
                                    stu["middle_name"], stu["last_name"],
                                    stu["gender"], stu["phone_number"], stu["email"]]

                                datas.append(data)
                                No += 1
                            title = f"All Students In {branch_name}"
                            headers = ["No", "Student ID", "First Name", "Middle Name", "Last Name", "Gender", "Phone Number", "Email"]
                            fn.table_view(title=title, datas=datas, headers=headers)
                        else:
                            print(fn.not_found("Student"))     

                elif choice == 2:

                    branch = fn.branch_select()

                    if branch:
                        branch_id, branch_name = branch

                        classes = sql.select_by_branch(table="class", branch_id=branch_id)

                        if classes:

                            class_list = {}

                            if type(classes) == type([]):
                                for cls in classes:
                                    class_list[cls["class_name"]] = cls["id"]
                            else:
                                class_list[classes["class_name"]] = classes["id"]


                            class_name = fn.dropdown("Class Name*", class_list)
                            class_id = class_list[class_name]

                            cursor.execute("SELECT * FROM `student` WHERE `branch_id` = %s AND `class_id` = %s", 
                                           (branch_id, class_id))
                            students = cursor.fetchall()

                            if students:
                                datas = []
                                No = 1

                                for stu in students:
                                    data = [No, class_name, stu["student_id"],
                                        stu["first_name"], stu["middle_name"],
                                        stu["last_name"], stu["gender"],
                                        stu["phone_number"], stu["email"]]

                                    datas.append(data)
                                    No += 1
                                title = f"All Students In {class_name} - {branch_name}"
                                headers = ["No", "Class", "Student ID", "First Name", "Middle Name", "Last Name", "Gender", "Phone Number", "Email"]
                                fn.table_view(title=title, datas=datas, headers=headers)

                            else:
                               print( fn.not_found("Student"))

                        else:
                            print(fn.not_found("Class"))

                elif choice == 3:

                    branch = fn.filters()

                    if branch:
                        branch_id, class_id, section_id = branch


                        cursor.execute("SELECT * FROM `student` WHERE `branch_id` = %s AND `class_id` = %s AND `section_id` = %s",
                                       (branch_id, class_id, section_id))
                        students = cursor.fetchall()

                        if students:
                            datas = []
                            No = 1

                            for stu in students:
                                cursor.execute("SELECT `class_name` FROM `class` WHERE `id` = %s", (stu["class_id"],))      
                                classs = cursor.fetchone()                                                                       
                                class_name = classs["class_name"]  

                                cursor.execute("SELECT `section_name` FROM `section` WHERE `id` = %s", (stu["section_id"],))
                                section = cursor.fetchone()                                                                      
                                section_name = section["section_name"]                                                           

                                data = [No, class_name, section_name, stu["student_id"],
                                    stu["first_name"], stu["middle_name"],
                                    stu["last_name"], stu["gender"],
                                    stu["phone_number"], stu["email"]]

                                datas.append(data)
                                No += 1

                            title = f"All Students In {class_name} - {section_name}"
                            headers = ["No", "Class", "Section", "Student ID", "First Name", "Middle Name", "Last Name", "Gender", "Phone Number", "Email"]
                            fn.table_view(title=title, datas=datas, headers=headers)

                        else:
                            print(fn.not_found("Student"))

                elif choice == 4:
                    break

                else:
                    print("\nInvalid Choice!") 

        elif choice == 2:
            while True:
                print("\n===============================")
                print("/Main/Student-Detail/Search-Student")
                print("===============================")
                print()
                print("1. Search By Student ID")
                print("2. Search By Student Name")
                print("3. Return\n")

                choice = fn.inputs("choice", "int")

                if choice == 1:
                    print()

                    student_id = fn.inputs("Student ID", "str")
                    student_id = student_id.strip().upper().replace(" ", "")

                    cursor.execute("SELECT * FROM `student` WHERE `student_id` = %s", (student_id,))

                    student = cursor.fetchone()

                    if student:

                        cursor.execute("SELECT `class_name` FROM `class` WHERE `id` = %s", (student["class_id"],))
                        classs = cursor.fetchone()
                        class_name = classs["class_name"]

                        cursor.execute("SELECT `section_name` FROM `section` WHERE `id` = %s", (student["section_id"],))
                        section = cursor.fetchone()                                                                
                        section_name = section["section_name"]                                                         

                        datas = [[student["student_id"], student["first_name"], 
                                  student["middle_name"], student["last_name"],
                                  class_name, section_name, 
                                  student["gender"], student["phone_number"], student["email"] ]]

                        title = f"Student Details - {student['student_id']}"
                        headers = ["Student ID", "First Name", "Middle Name",
                                "Last Name", "Class", "Section" "Gender", "Phone Number", "Email"]

                        fn.table_view(title=title, datas=datas, headers=headers)

                    else:
                        print(fn.not_found("Student"))

                elif choice == 2:
                    print()

                    first_name = fn.inputs("Student First Name", "str")
                    middle_name = fn.inputs("Student Middle Name", "str")
                    last_name = fn.inputs("Student Last Name", "str")

                    cursor.execute(""" SELECT * FROM `student`
                                       WHERE `first_name` LIKE %s AND `middle_name` LIKE %s
                                       AND `last_name` LIKE %s""", 
                                       (f"%{first_name}%", f"%{middle_name}%", f"%{last_name}%"))

                    students = cursor.fetchall()

                    if students:

                        datas = []
                        No = 1
                        students

                        students = list(students)
                        
                        for stu in students:
                            cursor.execute("SELECT `class_name` FROM `class` WHERE `id` = %s", (stu["class_id"],))      
                            classs = cursor.fetchone()                                                                       
                            class_name = classs["class_name"]  

                            cursor.execute("SELECT `section_name` FROM `section` WHERE `id` = %s", (stu["section_id"],))
                            section = cursor.fetchone()                                                                      
                            section_name = section["section_name"]                                                           

                            data = [No, stu["student_id"], stu["first_name"],
                                stu["middle_name"], stu["last_name"],
                                class_name, section_name,
                                stu["gender"], stu["phone_number"], stu["email"]]

                            datas.append(data)
                            No += 1

                        title = "Student Search Results"
                        headers = ["No", "Student ID", "First Name", "Middle Name",
                                "Last Name", "Class", "Section", "Gender", "Phone Number", "Email"]

                        fn.table_view(title=title, datas=datas, headers=headers)

                    else:
                        print(fn.not_found("Student"))

                elif choice == 3:
                    break

                else:
                    print("Invalid Choice!")

        elif choice == 3:
            break

        else:
            print("\nInvalid Choice")