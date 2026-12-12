from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import sql  # branch insert, update, and delete queries
from datetime import datetime 

today = datetime.now()



def Reports():
    while True:                                    
        print("\n===============================")  
        print("/Main/Reports")                
        print("===============================\n")  
        print("1. Student Report")
        print("2. Staff Report")
        print("3. Branch Report")     
        print("4. Role Report")
        print("5. Class and Section Report")
        print("6. Subject Report")
        print("7. Class Scedule Report")           
        print("8. Return\n")              

        choice = fn.inputs("choice", "int")

        if choice == 1:
            branch = fn.branch_select()

            if branch:
                branch_id, branch_name = branch

                cursor.execute("SELECT * FROM `student` WHERE `branch_id` = %s ORDER BY `first_name` ASC", 
                               (branch_id,))
                students = cursor.fetchall()

                headers = ["No", "ID", "Class", "Section", "Full Name", "Sex", "DOB", "Email", "Phone Number"]
                datas = []
                No = 1
                title = "Student Report"

                for stu in students:
                    cursor.execute("""SELECT `class_name` FROM `class`           
                                      WHERE `id` = %s""", (stu["class_id"],))    
                    classs = cursor.fetchone()                                   
                    class_name = classs["class_name"]  

                    cursor.execute("""SELECT `section_name` FROM `section`       
                                      WHERE `id` = %s""", (stu["section_id"],))  
                    section = cursor.fetchone()                                  
                    section_name = section["section_name"]

                    full_name = f"{stu["first_name"]} {stu["middle_name"]} {stu["last_name"]}"

    
                    datas.append(
                        [
                            No, stu["student_id"], class_name, section_name, full_name,
                            stu["gender"], stu["dob"], stu["email"], stu["phone_number"]
                        ]
                    )
                    No += 1
                print()

                choice = fn.dropdown("What Do You Went:", [
                    "A. Download Students PDF",
                    "B. Download Students CSV",
                    "C. Cancel"
                ])

                if choice == "A. Download Students PDF":
                    print()
                    fn.generate_pdf(title="Students Report PDF",
                                    headers=headers, datas=datas)

                elif choice == "B. Download Students CSV":
                    print()
                    fn.generate_csv(title="Students Report PDF", 
                                    headers=headers, datas=datas)

                elif "C. Cancel":
                    break

        elif choice == 2:
            branch = fn.branch_select() 

            if branch:                                                                                               
                branch_id, branch_name = branch 

                cursor.execute("SELECT * FROM `staff` WHERE `branch_id` = %s ORDER BY `first_name` ASC",           
                               (branch_id,))                                                                         
                staffs = cursor.fetchall()      

                headers = ["No", "ID", "Role", "Full Name", "Age", "Sex", "DOB", "Email", "Username"]
                datas = []                                                                                           
                No = 1                                                                                               
                title = "Staff Report"   

                for stu in staffs:                                                                                 
                    cursor.execute("""SELECT * FROM `role`                                               
                                      WHERE `id` = %s""", (stu["role_id"],))                                        
                    role = cursor.fetchone()                                                                       
                    role_name = role["role_name"]

                    full_name = f"{stu["first_name"]} {stu["middle_name"]} {stu["last_name"]}" 

                    if stu["staff_id"] != 1:
                        datas.append(                                                                                    
                            [                                                                                            
                                No, stu["staff_id"], role_name, full_name,                              
                                stu["age"], stu["gender"], stu["dob"], stu["email"], stu["username"]                            
                            ]                                                                                            
                        )                                                                                                
                        No += 1                                                                                          
                print()                                                                                              
                choice = fn.dropdown("What Do You Went:", [                                                          
                    "A. Download Students PDF",                                                                      
                    "B. Download Students CSV",                                                                      
                    "C. Cancel"                                                                                      
                ])                                                                                                   
                if choice == "A. Download Students PDF":                                                             
                    print()                                                                                          
                    fn.generate_pdf(title=title,                                                     
                                    headers=headers, datas=datas)                                                    
                elif choice == "B. Download Students CSV":                                                           
                    print()                                                                                          
                    fn.generate_csv(title=title,                                                     
                                    headers=headers, datas=datas)                                                    
                elif "C. Cancel":                                                                                    
                    break                          

        elif choice == 3:
            branchs = sql.select_all("branch")
            branchs = list(branchs)

            if branchs:
                headers = ["No", "Branch Name", "Branch Code", "Branch Address", "Phone", "Email"]
                datas = []                                                                                   
                No = 1                                                                                       
                title = "Branch Report"

                for stu in branchs:                                                                           
                    cursor.execute("""SELECT * FROM `branch`                                               
                                    WHERE 1""")                                 
                    branchs = cursor.fetchall()

                    for branch in branchs:
                        datas.append(                                                                        
                            [                                                                                
                                No, branch["branch_name"], branch["branch_code"],
                                branch["address"], branch["phone"], branch["email"]        
                            ]                                                                                
                        )                                                                                    
                        No += 1         

                print()                                                                                      
                choice = fn.dropdown("What Do You Went:", [                                                  
                    "A. Download Students PDF",                                                              
                    "B. Download Students CSV",                                                              
                    "C. Cancel"                                                                              
                ])                                                                                           
                if choice == "A. Download Students PDF":                                                     
                    print()                                                                                  
                    fn.generate_pdf(title=title,                                                     
                                    headers=headers, datas=datas)                                            
                elif choice == "B. Download Students CSV":                                                   
                    print()                                                                                  
                    fn.generate_csv(title=title,                                                     
                                    headers=headers, datas=datas)                                            
                elif "C. Cancel":                                                                            
                    break                                                                                    

        elif choice == 4:
            roles = sql.select_all("role")                                                                
            roles = list(roles)

            if roles:                                                                                       
                headers = ["No", "Role Name", "Prifix"]            
                datas = []                                                                                    
                No = 1                                                                                        
                title = "Role Report"  
                                                                         
                cursor.execute("""SELECT * FROM `role`                                                  
                                WHERE 1""")                                                               
                roles = cursor.fetchall()

                for role in roles:
                    if role["prifix"] != "superadmin":                                                                    
                        datas.append(                                                                         
                            [                                                                                 
                                No, role["role_name"], role["prifix"]                           
                            ]                                                                                 
                        )                                                                                     
                        No += 1                                                                               
                print()                                                                                       
                choice = fn.dropdown("What Do You Went:", [                                                   
                    "A. Download Students PDF",                                                               
                    "B. Download Students CSV",                                                               
                    "C. Cancel"                                                                               
                ])                                                                                            
                if choice == "A. Download Students PDF":                                                      
                    print()                                                                                   
                    fn.generate_pdf(title=title,                                                              
                                    headers=headers, datas=datas)                                             
                elif choice == "B. Download Students CSV":                                                    
                    print()                                                                                   
                    fn.generate_csv(title=title,                                                              
                                    headers=headers, datas=datas)                                             
                elif "C. Cancel":                                                                             
                    break              

        elif choice == 5:
            branch = fn.branch_select()    

            if branch:                                                                                                                                                              
                branch_id, branch_name = branch                                                                      
                cursor.execute("SELECT * FROM `class` WHERE `branch_id` = %s",           
                               (branch_id,))                                                                         
                classes = cursor.fetchall()

                headers = ["No", "Class Name", "Sections"]
                datas = []                                                                                           
                No = 1                                                                                               
                title = "Class And Section Report"

                for stu in classes:
                    secti = []  

                    cursor.execute("""SELECT `section_id` FROM `section_allocation`                                               
                                      WHERE `class_id` = %s""", (stu["id"],))                                        
                    section = cursor.fetchall()

                    for sec in section:
                        secti.append(sec["section_id"])

                    sections = []

                    for sec in secti:
                        cursor.execute("""SELECT `section_name` FROM `section`  
                                          WHERE `id` = %s""", (sec,))        
                        section = cursor.fetchone()

                        sections.append(section["section_name"])

                    datas.append(                                                                                    
                        [                                                                                            
                            No, stu["class_name"], f"{sections}"]                                                                                            
                    )                                                                                                
                    No += 1                                                                                          
                print()                                                                                              
                choice = fn.dropdown("What Do You Went:", [                                                          
                    "A. Download Students PDF",                                                                      
                    "B. Download Students CSV",                                                                      
                    "C. Cancel"                                                                                      
                ])                                                                                                   
                if choice == "A. Download Students PDF":                                                             
                    print()                                                                                          
                    fn.generate_pdf(title=title,                                                     
                                    headers=headers, datas=datas)                                                    
                elif choice == "B. Download Students CSV":                                                           
                    print()                                                                                          
                    fn.generate_csv(title=title,                                                     
                                    headers=headers, datas=datas)                                                    
                elif "C. Cancel":                                                                                    
                    break               

        elif choice == 6:
            branchs = fn.branch_select()    

            if branchs:  
                branch_id, branch_name = branchs

                headers = ["No", "Subject Name", "Subject Code", "Subject Authore"]
                datas = []                                                          
                No = 1                                                              
                title = "Subject Report"   

                cursor.execute("""SELECT * FROM `subject`                 
                                WHERE `branch_id` = %s""", (branch_id,))
                subjects = cursor.fetchall()                            
                

                for subject in subjects:                                          
                    datas.append(                                               
                        [                                                       
                            No, subject["subject_name"], subject["subject_code"],   
                            subject["subject_author"] 
                        ]                                                       
                    )                                                           
                    No += 1                                                     
                print()                                                             
                choice = fn.dropdown("What Do You Went:", [                         
                    "A. Download Students PDF",                                     
                    "B. Download Students CSV",                                     
                    "C. Cancel"                                                     
                ])                                                                  
                if choice == "A. Download Students PDF":                            
                    print()                                                         
                    fn.generate_pdf(title=title,                                    
                                    headers=headers, datas=datas)                   
                elif choice == "B. Download Students CSV":                          
                    print()                                                         
                    fn.generate_csv(title=title,                                    
                                    headers=headers, datas=datas)                   
                elif "C. Cancel":                                                   
                    break  

        elif choice == 7:
            filters = fn.filters()                                                                                                         
            if filters:                                                                                                                    
                branch_id, class_id, section_id = filters                                                                                  
                try:                                                                                                                       
                    cursor.execute("""SELECT * FROM `class_schedule` WHERE                                                                 
                                    `branch_id` = %s AND `class_id` = %s AND `section_id` = %s                                             
                                    ORDER BY FIELD(`day`, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')""",                      
                                    (branch_id, class_id, section_id))                                                                     
                    schedule = cursor.fetchall()                                                                                           
                except mysql.connector.Error as error:                                                                                     
                    print(f"\n{error}")                                                                                                    
                if schedule:                                                                                                               
                    headers = ["Day", "Period 1", "Period 2", "Period 3", "Break", "Period 4", "Period 5", "Break", "Period 6", "Period 7"]
                    datas = []                                                                                                             
                                                                                                                                           
                    for sch in schedule:                                                                                                   
                        data = [sch["day"]]                                                                                                
                        No = 1                                                                                                             
                        for x in range(9):                                                                                                 
                            if x != 3 and x != 6:                                                                                          
                                cursor.execute("SELECT * FROM `subject` WHERE `id` = %s", (sch[f"period_{No}"],))                          
                                subjects = cursor.fetchone()                                                                               
                                subject = subjects["subject_name"]                                                                         
                                No += 1                                                                                                    
                                data.append(subject)                                                                                       
                            else:                                                                                                          
                                data.append("Br")                                                                                          
                        datas.append(data)
                    title = "Class Schedule Report"
                    choice = fn.dropdown("What Do You Went:", [      
                        "A. Download Students PDF",                  
                        "B. Download Students CSV",                  
                        "C. Cancel"                                  
                    ])                                               
                    if choice == "A. Download Students PDF":         
                        print()                                      
                        fn.generate_pdf(title=title,                 
                                        headers=headers, datas=datas)
                    elif choice == "B. Download Students CSV":       
                        print()                                      
                        fn.generate_csv(title=title,                 
                                        headers=headers, datas=datas)
                    elif "C. Cancel":                                
                        break                                  

                else:                                                                                                                      
                    print(fn.not_found("Schedule In This Class!"))

        elif choice == 8:
            break

        else:
            print("\nInvalid Choice")                                                                             