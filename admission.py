from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import datetime # used to get current year
import sql  # branch insert, update, and delete queries

current_year = datetime.datetime.now().year


def Admission():
    while True:
        print()                                   
        print("===============================")  
        print("/Main/Admission")                     
        print("===============================\n")
        print("1. Add Student")
        print("2. Edit Student")                    
        print("3. Delete Student")
        print("4. Return\n")          
                   
        choice = fn.inputs("choice", "int")

        if choice == 1:
                print()                                   
                print("===============================")  
                print("/Main/Admission/Add-Student")                   
                print("===============================\n")

                branch = fn.filters()

                if branch:
                    branch_id, class_id, section_id = branch

                    try:
                        cursor.execute("SELECT * FROM `branch` WHERE `id` = %s", (branch_id,))
                        branch_names = cursor.fetchone()
                        branch_name = branch_names["branch_name"]
                    except mysql.connector.Error as error:
                        print(f"\n{error}")

                    students = sql.select_by_branch(table="student", branch_id=branch_id)
                    staffs = sql.select_by_branch(table="staff", branch_id=branch_id)
                    

                    exist_email = []
                    exist_username = []

                    if type(staffs) == type([]):                 
                        for stu in staffs:                       
                            exist_email.append(stu["email"])       
                            exist_username.append(stu["username"]) 
                    else:                                          
                        exist_email.append(staffs["email"])      
                        exist_username.append(staffs["username"])

                    if type(students) == type([]):
                        for stu in students:
                            exist_email.append(stu["email"])
                            exist_username.append(stu["username"])

                    else:
                        exist_email.append(students["email"])
                        exist_username.append(students["username"])

                    cursor.execute("SELECT * FROM `branch` WHERE `id` = %s", (branch_id,))
                    branch_name = cursor.fetchone()

                    student_id = fn.generate_student_id(branch_id=branch_id, 
                                                        prifix=branch_name["branch_code"].upper(), 
                                                        len_digit=6)
                    academic_year= fn.get_academic_year_by_branch(branch_id=branch_id)

                    if academic_year:
                        academic_year_id, academic_year_name = academic_year

                        print("\n#===============================#")
                        print("Student Informatuion")
                        print("#===============================#\n")

                        while True:
                            first_name = fn.inputs("Student First Name*", "str")
                            if first_name:
                                first_name = fn.text_corrector(text=first_name)
                                break
                            else:
                                print("\nFirst Name Is Required!\n")

                        while True:                                             
                            middle_name = fn.inputs("Student Middle Name*", "str")
                            if middle_name:  
                                middle_name = fn.text_corrector(text=middle_name)                                    
                                break                                           
                            else:                                               
                                print("\nMiddle Name Is Required!\n") 

                        while True:                                             
                            last_name = fn.inputs("Student Last Name*", "str")
                            if last_name:
                                last_name = fn.text_corrector(text=last_name)                                      
                                break                                           
                            else:                                               
                                print("\nLast Name Is Required!\n")

                        gender = fn.dropdown("Student Gender*", ["Male", "Female"])

                        while True:                                             
                            dob_day = fn.inputs("Student DOB (day)*", "int")
                            if dob_day:
                                if str(dob_day).isdigit():                                
                                    if int(dob_day) in range(1, 31):
                                        dob_day = str(dob_day)
                                        break
                                    else:
                                        print("\nInvalid Day!\n")
                                else:
                                    print("\nInvalid Day!\n")
                            else:                                               
                                print("\nDOB Day Is Required!\n")

                        while True:                                                              
                            dob_month = fn.dropdown("Student DOB (month)*", ["January", "February", "March", "April",
                                                                              "May", "June", "July", "August", "September", 
                                                                              "October", "November", "December"])
                            if dob_month:                                     
                                break                                           
                            else:                                               
                                print("\nDOB Month Is Required!\n")   

                        while True:
                            dob_year = fn.inputs("Student DOB (Year)*", "int")
                            if dob_year:
                                if str(dob_year).isdigit():  
                                    if int(dob_year) in range(1900, current_year):
                                        dob_year = str(dob_year)
                                        break
                                    else:
                                        print("\nInvalid Year\n")
                                else:
                                    print("\nInvalid Year\n")
                            else:
                                print("\nDOB Year Is Required!\n") 

                        dob = f"{dob_day}/{dob_month}/{dob_year}"  

                        religion = fn.dropdown("Student Religion", ["Orthodox", "Islam", "Protestant", 
                                                                    "Catholic", "Other", "Skip"])
                        if religion == "Other": 
                            while True:                                                
                                religion = fn.inputs("Other Religion", "str")
                                if religion:                                      
                                    break                                              
                                else:                                                  
                                    print("\nReligion Tongue Is Required!")

                        religion ="NG" if religion == "Skip" else religion

                        blood_group = fn.dropdown("Student Blood Group", ["A+", "A-", "B+", "B-", 
                                                                          "AB+", "AB-", "O+", "O-", 
                                                                          "Other", "Skip"])
                        if blood_group == "Other":
                            while True:
                                blood_group = fn.inputs("Other Blood Group", "str")
                                if blood_group:
                                    break
                                else:
                                    print("\nBlood Group Is Required!")

                        blood_group ="NG" if blood_group == "Skip" else blood_group

                        mother_tongue = fn.dropdown("Student Mother Tongue", ["Amharic", "Oromo", "Tigrinya", "Somali", 
                                                                              "Afar", "Sidama", "Wolaytta", "Gurage", 
                                                                              "Hadiyya", "Gamo", "Other", "Skip"])
                        if mother_tongue == "Other":
                            while True:
                                mother_tongue = fn.inputs("Other Mother Tongue", "str")
                                if mother_tongue:
                                    break
                                else:
                                    print("\nMother Tongue Is Required!")

                        mother_tongue ="NG" if mother_tongue == "Skip" else mother_tongue

                        while True:
                            city = fn.inputs("Student City*", "str")

                            if city:
                                city = fn.text_corrector(text=city)
                                break
                            else:
                                print("Student City Is Required!")

                        print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n")
                        while True:
                            phone_number = fn.inputs("Student Phone Number*", "str")

                            if phone_number:
                                if phone_number.startswith("09") or phone_number.startswith("07"):
                                    if len(phone_number) == 10:
                                        break
                                    else:
                                        print("\nPhone Number Must be Only 10 Digit!")
                                else:
                                    print("\nPhone Number Must Start With 09 or 07") 
                            else:
                                print("\nStudent Phone Number is Required!")

                        while True:
                            email = fn.inputs("Student Email", "str")               
                            if email:                                                      
                                if email.endswith("@gmail.com"):
                                    if email not in exist_email:
                                        email = email.replace(" ","")
                                        break 
                                    else:
                                        print("\nEmail Already Exist!")          
                                else:                                                             
                                    print("\nInvalid Email. Email Must End With @gmail.com Only!")              
                            else:                                                                 
                                break    

                        while True:
                            father_full_name = fn.inputs("Father Name*", "str")
                            if father_full_name:
                                father_full_name = fn.text_corrector(text=father_full_name)
                                break
                            else:
                                print("\nFather Name Is required!")

                        print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n") 
                        while True:                                                                               
                            father_phone_number = fn.inputs("Father Phone Number*", "str")                              
                            if father_phone_number:                                                                      
                                if father_phone_number.startswith("09") or father_phone_number.startswith("07"):                
                                    if len(father_phone_number) == 10:                                                   
                                        break                                                                     
                                    else:                                                                         
                                        print("\nPhone Number Must be Only 10 Digit!")                            
                                else:                                                                             
                                    print("\nPhone Number Must Start With 09 or 07")                              
                            else:                                                                                 
                                print("\nPhone Number is Required!")   

                        while True:
                            mother_full_name = fn.inputs("Mother Name*", "str")
                            if mother_full_name:
                                mother_full_name = fn.text_corrector(text=mother_full_name)
                                break
                            else:
                                print("\nMother Name Is required!")

                        print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n") 
                        while True:                                                                               
                            mother_phone_number = fn.inputs("Mother Phone Number*", "str")                              
                            if mother_phone_number:                                                                      
                                if mother_phone_number.startswith("09") or mother_phone_number.startswith("07"):                
                                    if len(mother_phone_number) == 10:                                                   
                                        break                                                                     
                                    else:                                                                         
                                        print("\nPhone Number Must be Only 10 Digit!")                            
                                else:                                                                             
                                    print("\nPhone Number Must Start With 09 or 07")                              
                            else:                                                                                 
                                print("\nPhone Number is Required!")          


                        print("\n#=================================#")
                        while True:                                                               
                            username = fn.inputs("Student Username*", "str")                                                             
                            if username: 
                                    username = username.replace(" ", "")                                                          
                                    if len(username) >= 6:                                  
                                        if username not in exist_username:        
                                            print()                    
                                            break                                                     
                                        else:                                                         
                                            print("\nUsername Already Exist!\n")                           
                                    else:                                                             
                                        print("\nInvalid Username. Username Must Be at least 6 Digit!\n")
                            else:                                                                 
                                print("\nUsername Is Required!\n") 

                        while True:                                                                                                                             
                            password = fn.inputs("Student Password*", "str")                        
                            if password:  
                                    password = password.replace(" ", "")                                             
                                    if len(password) >= 6:
                                            old_password = password
                                            password = fn.hash_password(password)                      
                                            break                      
                                    else:                                                           
                                        print("\nInvalid Password. Password Must Be at least 6 Digit!\n")    
                            else:                                                                   
                                print("\nPassword Is Required!\n")

                        headers = ["Field", "Value"]
                        datas = [
                                    ["Student ID", student_id],
                                    ["First Name", first_name],
                                    ["Middle Name", middle_name],
                                    ["Last Name", last_name],
                                    ["Gender", gender],
                                    ["Date of Birth", dob],
                                    ["Religion", religion],
                                    ["Blood Group", blood_group],
                                    ["Mother Tongue", mother_tongue],
                                    ["City", city],
                                    ["Phone Number", phone_number],
                                    ["Email", email],
                                    ["Father Full Name", father_full_name],
                                    ["Father Phone Number", father_phone_number],
                                    ["Mother Full Name", mother_full_name],
                                    ["Mother Phone Number", mother_phone_number],
                                    ["Username", username],
                                    ["Password", old_password]
                                ]
                        title = "Student Registration Review!"

                        fn.table_view(title=title, datas=datas, headers=headers)

                        print("\n#==============================#")
                        print("Please Review All Information Above!")
                        print("#==============================#\n")

                        ask = fn.dropdown("Do You Went To Add This Student!", ["Yes", "No"])

                        if ask == "Yes":
                            try:
                                cursor.execute("""INSERT INTO `student` (`student_id`, `branch_id`, `academic_year_id`, `class_id`, 
                                                        `section_id`, `first_name`, `middle_name`, `last_name`, `gender`, `dob`,
                                                        `religion`, `blood_group`, `mother_tongue`, `city`, `phone_number`,
                                                        `email`, `father_full_name`, `father_phone_number`, `mother_full_name`, 
                                                        `mother_phone_number`, `username`, `password`) VALUES 
                                                        (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                                                        %s, %s, %s, %s, %s, %s, %s)""", 
                                                        (student_id, branch_id, academic_year_id, class_id, section_id,
                                                        first_name, middle_name, last_name, gender, dob,
                                                        religion, blood_group, mother_tongue, city, phone_number,
                                                        email, father_full_name, father_phone_number,
                                                        mother_full_name, mother_phone_number, username, password))
                                db.commit()
                                if email:
                                    fn.email_register_student(branch_id=branch_id, branch_name=branch_name, receiver_email=email, 
                                                              receiver_name=f"{first_name} {middle_name} {last_name}",
                                                               student_id=student_id, username=username, password=old_password)
                            except mysql.connector.Error as error:
                                print(f"\n{error}")
                        else:
                            print("\nOperation canceld!")

        elif choice == 2:

                branch = fn.filters()

                if branch:
                    branch_id, class_id, section_id = branch

                    try:
                        cursor.execute("""SELECT * FROM `student` WHERE `branch_id` = %s AND 
                                        `class_id` = %s AND `section_id` = %s""",
                                        (branch_id, class_id, section_id))
                        students = cursor.fetchall()

                        if students:
                            student = {}

                            for stu in students:
                                student[f"{stu['first_name']} {stu['middle_name']} {stu['last_name']} ({stu['student_id']})"] = stu["id"]

                            student_name = fn.dropdown("Student Name*", student)
                            student_id = student[student_name]

                            cursor.execute("SELECT * FROM `student` WHERE `id` = %s", (student_id,))
                            student = cursor.fetchone()

                            staffs = sql.select_by_branch(table="staff", branch_id=branch_id)
                            all_students = sql.select_by_branch(table="student", branch_id=branch_id)

                            exist_email = []
                            exist_username = []

                            if type(staffs) == type([]):
                                for stu in staffs:
                                    if stu["email"]:
                                        exist_email.append(stu["email"])
                                    exist_username.append(stu["username"])
                            elif staffs:
                                if staffs["email"]:
                                    exist_email.append(staffs["email"])
                                exist_username.append(staffs["username"])

                            if type(all_students) == type([]):
                                for stu in all_students:
                                    if stu["id"] != student_id:
                                        if stu["email"]:
                                            exist_email.append(stu["email"])
                                        exist_username.append(stu["username"])
                            elif all_students:
                                if all_students["id"] != student_id:
                                    if all_students["email"]:
                                        exist_email.append(all_students["email"])
                                    exist_username.append(all_students["username"])

                            print("\n#===============================#")
                            print("Edit Student Information")
                            print("#===============================#\n")

                            while True:
                                first_name = pr("Student First Name* ", default=student["first_name"])

                                if first_name:
                                    first_name = fn.text_corrector(text=first_name)
                                    break
                                else:
                                    print("\nFirst Name Is Required!\n")

                            while True:
                                middle_name = pr("Student Middle Name* ", default=student["middle_name"])
                                if middle_name:
                                    middle_name = fn.text_corrector(text=middle_name)
                                    break
                                else:
                                    print("\nMiddle Name Is Required!\n")

                            while True:
                                last_name = pr("Student Last Name* ", default=student["last_name"])
                                if last_name:
                                    last_name = fn.text_corrector(text=last_name)
                                    break
                                else:
                                    print("\nLast Name Is Required!\n")

                            gender = fn.dropdown("Student Gender*", ["Male", "Female"])

                            dob = student["dob"].split("/")

                            while True:
                                dob_day = pr("Student DOB (day)* ", default=dob[0])

                                if dob_day:
                                    if str(dob_day).isdigit():
                                        if int(dob_day) in range(1, 32):
                                            dob_day = str(dob_day)
                                            break
                                        else:
                                            print("\nInvalid Day!\n")
                                    else:
                                        print("\nInvalid Day!\n")
                                else:
                                    print("\nDOB Day Is Required!\n")

                            dob_month = fn.dropdown("Student DOB (month)* ", ["January", "February", "March", 
                                                                             "April", "May", "June", "July", 
                                                                             "August", "September", "October", 
                                                                             "November", "December"])

                            while True:
                                dob_year = pr("Student DOB (Year)* ", default=dob[2])

                                if dob_year:
                                    if str(dob_year).isdigit():
                                        if int(dob_year) in range(1900, current_year):
                                            dob_year = str(dob_year)
                                            break
                                        else:
                                            print("\nInvalid Year!\n")
                                    else:
                                        print("\nInvalid Year!\n")
                                else:
                                    print("\nDOB Year Is Required!\n")

                            dob = f"{dob_day}/{dob_month}/{dob_year}"

                            religion = fn.dropdown("Student Religion", ["Orthodox", "Islam", "Protestant",
                                                                       "Catholic", "Other", "Skip"])

                            if religion == "Other":
                                while True:
                                    religion = pr("Other Religion*")

                                    if religion:
                                        religion = fn.text_corrector(text=religion)
                                        break
                                    else:
                                        print("\nReligion Is Required!")

                            blood_group = fn.dropdown("Student Blood Group", [
                                "A+", "A-", "B+", "B-",
                                "AB+", "AB-", "O+", "O-", "Other", "Skip"
                            ])

                            if blood_group == "Other":
                                while True:
                                    blood_group = pr("Other Blood Group* ")

                                    if blood_group:
                                        break
                                    else:
                                        print("\nBlood Group Is Required!")

                            mother_tongue = fn.dropdown("Student Mother Tongue* ", [
                                "Amharic", "Oromo", "Tigrinya",
                                "Somali", "Afar", "Sidama", "Wolaytta", "Gurage",
                                "Hadiyya", "Gamo", "Other", "Skip"
                            ])

                            if mother_tongue == "Other":
                                while True:
                                    mother_tongue = pr("Other Mother Tongue* ")

                                    if mother_tongue:
                                        mother_tongue = fn.text_corrector(text=mother_tongue)
                                        break
                                    else:
                                        print("\nMother Tongue Is Required!")

                            while True:
                                city = pr("Student City* ", default=student["city"])
                                if city:
                                    city = fn.text_corrector(text=city)
                                    break
                                else:
                                    print("\nCity Is Required!\n")

                            print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n")

                            while True:
                                phone_number = pr("Student Phone Number* ", default=student["phone_number"])

                                if phone_number:
                                    if phone_number.startswith("09") or phone_number.startswith("07"):
                                        if phone_number.isdigit():
                                            if len(phone_number) == 10:
                                                break
                                            else:
                                                print("\nPhone Number Must be Only 10 Digit!")
                                        else:
                                            print("\nInvalid Phone NUmber!")
                                    else:
                                        print("\nPhone Number Must Start With 09 or 07")
                                else:
                                    print("\nStudent Phone Number Is Required!")

                            if student["email"]:
                                while True:
                                    email = pr("Student Email ", default=student["email"])

                                    if email:
                                        if email.endswith("@gmail.com"):
                                            email = email.replace(" ", "")

                                            if email == student["email"]:
                                                break
                                            elif email not in exist_email:
                                                break
                                            else:
                                                print("\nEmail Already Exist!")
                                        else:
                                            print("\nInvalid Email. Email Must End With @gmail.com Only!")
                                    else:
                                        break

                            while True:
                                father_full_name = pr("Father Name* ", default=student["father_full_name"])
                                if father_full_name:
                                    father_full_name = fn.text_corrector(text=father_full_name)
                                    break
                                else:
                                    print("\nFather Name Is Required!\n")

                            print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n")

                            while True:
                                father_phone_number = pr("Father Phone Number*", default=student["father_phone_number"])

                                if father_phone_number:
                                    if father_phone_number.startswith("09") or father_phone_number.startswith("07"):
                                        if father_phone_number.isdigit():
                                            if len(father_phone_number) == 10:
                                                break
                                            else:
                                                print("\nPhone Number Must be Only 10 Digit!")
                                        else:
                                            print("\nInvalid Phone Number!")
                                    else:
                                        print("\nPhone Number Must Start With 09 or 07")
                                else:
                                    print("\nFather Phone Number Is Required!")

                            while True:
                                mother_full_name = pr("Mother Name* ", default=student["mother_full_name"])
                                if mother_full_name:
                                    mother_full_name = fn.text_corrector(text=mother_full_name)
                                    break
                                else:
                                    print("\nMother Name Is Required!\n")

                            print("\nPlease Insert Phone Number That Start With 09 or 07 and only 10 digit allowed\n")

                            while True:
                                mother_phone_number = pr("Mother Phone Number* ", default=student["mother_phone_number"])

                                if mother_phone_number:
                                    if mother_phone_number.startswith("09") or mother_phone_number.startswith("07"):
                                        if mother_phone_number.isdigit():
                                            if len(mother_phone_number) == 10:
                                                break
                                            else:
                                                print("\nPhone Number Must be Only 10 Digit!")
                                        else:
                                            print("\nInvalid Phone!")
                                    else:
                                        print("\nPhone Number Must Start With 09 or 07")
                                else:
                                    print("\nMother Phone Number Is Required!")

                            print("\n#=================================#\n")

                            while True:
                                username = pr("Student Username* ", default=student["username"])

                                if username:
                                    username = username.replace(" ", "")

                                    if len(username) >= 6:
                                        if username == student["username"]:
                                            break
                                        elif username not in exist_username:
                                            break
                                        else:
                                            print("\nUsername Already Exist!\n")
                                    else:
                                        print("\nInvalid Username. Username Must Be at least 6 Digit!\n")
                                else:
                                    print("\nUsername Is Required!\n")

                            headers = ["Field", "Value"]
                            datas = [
                                ["Student ID", student["student_id"]],
                                ["First Name", first_name],
                                ["Middle Name", middle_name],
                                ["Last Name", last_name],
                                ["Gender", gender],
                                ["Date of Birth", dob],
                                ["Religion", religion],
                                ["Blood Group", blood_group],
                                ["Mother Tongue", mother_tongue],
                                ["City", city],
                                ["Phone Number", phone_number],
                                ["Email", email],
                                ["Father Full Name", father_full_name],
                                ["Father Phone Number", father_phone_number],
                                ["Mother Full Name", mother_full_name],
                                ["Mother Phone Number", mother_phone_number],
                                ["Username", username]
                            ]

                            title = "Student Information Update Review!"

                            fn.table_view(title=title, datas=datas, headers=headers)

                            print("\n#==============================#")
                            print("Please Review All Information Above!")
                            print("#==============================#\n")

                            ask = fn.dropdown("Do You Went To Update This Student!", ["Yes", "No"])

                            if ask == "Yes":
                                try:
                                    cursor.execute("""UPDATE `student` SET
                                                    `first_name` = %s, `middle_name` = %s, `last_name` = %s,
                                                    `gender` = %s, `dob` = %s, `religion` = %s,
                                                    `blood_group` = %s, `mother_tongue` = %s, `city` = %s,
                                                    `phone_number` = %s, `email` = %s,
                                                    `father_full_name` = %s, `father_phone_number` = %s,
                                                    `mother_full_name` = %s, `mother_phone_number` = %s,
                                                    `username` = %s WHERE `id` = %s""",
                                                    (first_name, middle_name, last_name, gender, dob,
                                                    religion, blood_group, mother_tongue, city,
                                                    phone_number, email, father_full_name,
                                                    father_phone_number, mother_full_name,
                                                    mother_phone_number, username, student_id))

                                    db.commit()

                                    print(f"\n{student['student_id']}: Updated Successfully!")

                                except mysql.connector.Error as error:
                                    print(f"\n{error}")
                            else:
                                print("\nOperation canceld!")

                        else:
                            print(fn.not_found("Student"))

                    except mysql.connector.Error as error:
                        print(f"\n{error}")

        elif choice == 3:
                branch = fn.filters()

                if branch:
                    branch_id, class_id, section_id = branch

                    try:
                        cursor.execute("""SELECT * FROM `student` WHERE `branch_id` = %s AND 
                                        `class_id` = %s AND `section_id` = %s""",
                                        (branch_id, class_id, section_id))
                        students = cursor.fetchall()

                        if students:
                            student = {}

                            for stu in students:
                                student[f"{stu['first_name']} {stu['middle_name']} {stu['last_name']} ({stu['student_id']})"] = stu["id"]

                            student_name = fn.dropdown("Student Name*", student)
                            student_id = student[student_name]

                            cursor.execute("SELECT * FROM `student` WHERE `id` = %s", (student_id,))
                            student = cursor.fetchone()

                            headers = ["Field", "Value"]
                            datas = [
                                ["Student ID", student["student_id"]],
                                ["First Name", student["first_name"]],
                                ["Middle Name", student["middle_name"]],
                                ["Last Name", student["last_name"]],
                                ["Gender", student["gender"]],
                                ["Date of Birth", student["dob"]]
                            ]

                            title = "Student Information Delete Review!"

                            fn.table_view(title=title, datas=datas, headers=headers)

                            print("\n#==============================#")
                            print("Please Review Student Information Above!")
                            print("#==============================#\n")

                            ask = fn.dropdown("Do You Went To Delete This Student!", ["Yes", "No"])

                            if ask == "Yes":
                                try:
                                    cursor.execute("DELETE FROM `student` WHERE `id` = %s", (student_id,))
                                    db.commit()

                                    print(f"\n{student['student_id']}: Deleted Successfully!")

                                except mysql.connector.Error as error:
                                    print(f"\n{error}")
                            else:
                                print("\nOperation canceld!")

                        else:
                            print(fn.not_found("Student"))

                    except mysql.connector.Error as error:
                        print(f"\n{error}")
                else:
                    print(fn.not_found("Branch"))

        elif choice == 4:
            break

        else:
            print("\nInvalid Choice!")

                                                      






