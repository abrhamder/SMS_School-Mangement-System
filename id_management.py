from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import sql  # branch insert, update, and delete queries

def Id_Management():
    while True:                                                                                                                                                        
            print()                                                                                                                                                    
            print("\n===============================")                                                                                                                   
            print("/Main/Id-Management")                                                                                                                                      
            print("===============================\n")                                                                                                                 
            print("1. Genetrate ID")                                                                                                                                  
            print("2. Return\n")      

            choice = fn.inputs("choice", "int")

            if choice == 1:
                  while True:
                        print()                                   
                        print("\n===============================")  
                        print("/Main/Id-Management")              
                        print("===============================\n")
                        print("1. Genetrate ID of Hole Class")
                        print("2. Generate Id Of Specfic Class")                 
                        print("3. Return\n")

                        choice = fn.inputs("choice", "int")

                        if choice == 1:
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
                                    student = cursor.fetchall()  

                                    if student:                                                                                                            
                                        students = []

                                        for stu in student:
                                            cursor.execute("SELECT `class_name` FROM `class` WHERE `id` = %s", (stu["class_id"],))      
                                            classs = cursor.fetchone()                                                                  
                                            class_name = classs["class_name"]  

                                            cursor.execute("SELECT `section_name` FROM `section` WHERE `id` = %s", (stu["section_id"],))
                                            section = cursor.fetchone()                                                                 
                                            section_name = section["section_name"]    

                                            students.append({
                                                 "student_id" : stu["student_id"],
                                                 "full_name" : f"{stu["first_name"]} {stu["middle_name"]} {stu["last_name"]}",
                                                 "Class" : class_name,
                                                 "Section" : section_name
                                            })
                                        print()
                                        fn.generate_id(persons=students, role="Students")
                                                                                          
                                    else:                                                                                                                   
                                       print(fn.not_found("Student"))

                        elif choice == 2:
                            branch = fn.filters()

                            if branch:
                                branch_id, class_id, section_id = branch

                                cursor.execute("""SELECT * FROM `student` WHERE `branch_id` = %s and
                                                  `class_id` = %s and `section_id` = %s""", 
                                                  (branch_id, class_id, section_id))
                                student = cursor.fetchall()

                                if student:
                                    students = []   

                                    for stu in student:                                                                             
                                        cursor.execute("""SELECT `class_name` FROM `class` 
                                                          WHERE `id` = %s""", (stu["class_id"],))      
                                        classs = cursor.fetchone()
                                        class_name = classs["class_name"] 

                                        cursor.execute("""SELECT `section_name` FROM `section` 
                                                          WHERE `id` = %s""", (stu["section_id"],))
                                        section = cursor.fetchone()                                                                 
                                        section_name = section["section_name"]  

                                        students.append({                                                                           
                                             "student_id" : stu["student_id"],                                                      
                                             "full_name" : f"{stu["first_name"]} {stu["middle_name"]} {stu["last_name"]}",          
                                             "Class" : class_name,                                                                  
                                             "Section" : section_name                                                               
                                        }) 
                                    print()                                                                                         
                                    fn.generate_id(persons=students, role="Students")                                               
                                else:
                                     print(fn.not_found("Student"))        

                        elif choice == 3:
                            break

                        else:
                            print("\nInvalid Choice")   

            elif choice == 2:
                break

            else:
                print("\nInvalid Choice!")                                                                    