from database import *  # database connection and cursor
import functions as fn  # shared input, menu, and helper functions
import sql  # queries for classes, subjects, and sections
from prompt_toolkit import prompt as pr  # edit a field with its current value

def Academic(staff):
    while True:
        print()                                   
        print("===============================")  
        print("/Main/Academic")                     
        print("===============================\n")
        print("1. Class And Section")
        print("2. Subject")                    
        print("3. Class Schedule")
        print("4. Return\n")          
                   
        choice = fn.inputs("choice", "int")

        if choice == 1:
            while True:
                print()                                   
                print("===============================")  
                print("/Main/Academic/Class-And-Section")                   
                print("===============================\n")
                print("1. Control Class")
                print("2. Control Section")                     
                print("3. Return\n")

                choice = fn.inputs("choice", "int")

                if choice == 1:
                    while True:
                        print()                                   
                        print("===============================")  
                        print("/Main/Academic/Class-And-Section/Control-Class") 
                        print("===============================\n")
                        print("1. View Class")
                        print("2. Create Class")
                        print("3. Edit Class")
                        print("4. Delete Class")
                        print("5. Return\n")

                        choice = fn.inputs("choice", "int")

                        if choice == 1:
                            print()                                                
                            print("===============================")               
                            print("/Main/Academic/Class-And-Section/Control-Class/View-Class")
                            print("===============================\n")

                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")
                                if branchs:
                                    branch = {}

                                    for bra in branchs:
                                        branch[bra["branch_name"]] = bra["id"]

                                    branch_name = fn.dropdown("Branch*", branch)
                                    branch_id = branch[branch_name]

                                    classs = sql.select_by_branch(table="class", branch_id=branch_id)

                                    if classs:
                                        headers = ["No.", "Branch", "Class Name", "Assigned Sections"]
                                        data = []                                                    
                                        No = 1      

                                        if type(classs) == type([]):
                                            for cla in classs:
                                                cursor.execute(f"""SELECT `section_id` FROM `section_allocation`
                                                                    WHERE `class_id` = {cla["id"]}""")
                                                section_ids = cursor.fetchall()
                                                section_names = []
    
                                                for section_id in section_ids:
                                                    for sec_name, sec_id  in section_id.items():
                                                        cursor.execute(f"SELECT `section_name` FROM `section` WHERE `id` = {sec_id}")
                                                        section_name = cursor.fetchone()
                                                        section_names.append(section_name["section_name"])
    
                                                data.append([No, branch_name, cla["class_name"], section_names])
                                                No += 1
                                        else:
                                            cursor.execute(f"""SELECT `section_id` FROM `section_allocation`                     
                                                                WHERE `class_id` = {classs["id"]}""")                               
                                            section_ids = cursor.fetchall()                                                      
                                            section_names = []     
                                                                                                          
                                            for section_id in section_ids:                                                       
                                                for sec_name, sec_id  in section_id.items():                                     
                                                    cursor.execute(f"SELECT `section_name` FROM `section` WHERE `id` = {sec_id}")
                                                    section_name = cursor.fetchone()                                             
                                                    section_names.append(section_name["section_name"])                           
                                            data.append([No, branch_name, classs["class_name"], section_names])                     
                                            No += 1                            

                                        fn.table_view(title="Class", datas=data, headers=headers)
                                    else:
                                        print(fn.not_found("Class"))
                                else:
                                    print(fn.not_found("Branch"))

                            else:
                                break

                        elif choice == 2:
                            print()                                                 
                            print("===============================")                
                            print("/Main/Academic/Class-And-Section/Control-Class/Create-Class") 
                            print("===============================\n")
                            
                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")
                                sections = sql.select_all("section")

                                if branchs:
                                    if sections:
                                        branch = {}
                                        for bra in branchs:
                                            branch[bra["branch_name"]] = bra["id"]
                                        
                                        branch_name = fn.dropdown("Branch*", branch)
                                        class_name = fn.inputs("Class Name*", "str")
                                        classs = sql.select_by_branch(table="class", branch_id=branch[branch_name])
                                        available_class = []

                                        for cla in classs:
                                            available_class.append(cla["class_name"])

                                        if class_name not in available_class:
                                            sections = {}

                                            for section in sql.select_all("section"):
                                                sections[section["section_name"]] = section["id"]

                                            section = fn.checkbox("Sections*", sections)

                                            try:
                                                cursor.execute(f"""INSERT INTO `class`(`class_name`,
                                                                `branch_id`) VALUES 
                                                                ('{class_name}', '{branch[branch_name]}')""")
                                                db.commit()
                                                cursor.execute(f"""SELECT `id` FROM `class` WHERE `class_name` = '{class_name}' 
                                                            and `branch_id` = '{branch[branch_name]}'""")
                                                class_id = cursor.fetchone()
                                                class_id = class_id["id"]

                                                selected_section = []
                                                for section_name, section_id in sections.items():
                                                    for sec_name in section:
                                                        if section_name == sec_name:
                                                            selected_section.append(section_id)

                                                for section_id in selected_section:
                                                    cursor.execute(f"""INSERT INTO `section_allocation`(`class_id`, `section_id`)
                                                                VALUES ({class_id}, {section_id})""")
                                                    db.commit()

                                                print(f"\n{class_name}: Created Successfull!")
                                            except mysql.connector.Error as error:
                                                print(f"\n{error}")
                                        else:
                                            print(f"\nClass name is taken!")
                                    else:
                                        print(fn.not_found("Section"))
                                else:
                                    print(fn.not_found("Branch"))
                                
                            else:
                                break

                        elif choice == 3:
                            print()
                            print("===============================")
                            print("/Main/Academic/Class-And-Section/Control-Class/Edit-Class")
                            print("===============================\n")

                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")
                                if branchs:
                                    branch = {}
                                    for bra in branchs:
                                        branch[bra["branch_name"]] = bra["id"]

                                    branch_name = fn.dropdown("Branch*", branch)
                                    classs = sql.select_by_branch(table="class", branch_id=branch[branch_name])

                                    if classs:
                                        classes = {}
                                        for cla in classs:
                                            classes[cla["class_name"]] = cla["id"]

                                        class_name = fn.dropdown("Class*", classes)
                                        class_id = classes[class_name]

                                        new_class_name = pr("Class Name* ", default=class_name)

                                        available_class = []
                                        for cla in classs:
                                            if cla["id"] != class_id:
                                                available_class.append(cla["class_name"])

                                        if new_class_name not in available_class:
                                            sections = {}
                                            for section in sql.select_all("section"):
                                                sections[section["section_name"]] = section["id"]

                                            section = fn.checkbox("Sections*", sections)

                                            try:
                                                cursor.execute(f"""UPDATE `class` SET `class_name` = '{new_class_name}'
                                                            WHERE `id` = {class_id}""")
                                                db.commit()

                                                cursor.execute(f"""DELETE FROM `section_allocation`
                                                            WHERE `class_id` = {class_id}""")
                                                db.commit()

                                                selected_section = []
                                                for section_name, section_id in sections.items():
                                                    for sec_name in section:
                                                        if section_name == sec_name:
                                                            selected_section.append(section_id)

                                                for section_id in selected_section:
                                                    cursor.execute(f"""INSERT INTO `section_allocation`
                                                                (`class_id`, `section_id`)
                                                                VALUES ({class_id}, {section_id})""")
                                                    db.commit()

                                                print(f"\n{new_class_name}: Updated Successfull!")

                                            except mysql.connector.Error as error:
                                                print(f"\n{error}")
                                        else:
                                            print(f"\nClass name is taken!")
                                    else:
                                        print(fn.not_found("Class"))
                                else:
                                    print(fn.not_found("Branch"))
                            else:
                                break

                        elif choice == 4:
                            print()
                            print("===============================")
                            print("/Main/Academic/Class-And-Section/Control-Class/Delete-Class")
                            print("===============================\n")

                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")
                                if branchs:
                                    branch = {}
                                    for bra in branchs:
                                        branch[bra["branch_name"]] = bra["id"]

                                    branch_name = fn.dropdown("Branch*", branch)
                                    classs = sql.select_by_branch(table="class", branch_id=branch[branch_name])

                                    if classs:
                                        classes = {}
                                        for cla in classs:
                                            classes[cla["class_name"]] = cla["id"]

                                        class_name = fn.dropdown("Class*", classes)
                                        class_id = classes[class_name]

                                        try:
                                            cursor.execute(f"""DELETE FROM `section_allocation`
                                                        WHERE `class_id` = {class_id}""")
                                            db.commit()

                                            cursor.execute(f"""DELETE FROM `class`
                                                        WHERE `id` = {class_id}""")
                                            db.commit()

                                            print(f"\n{class_name}: Deleted Successfull!")

                                        except mysql.connector.Error as error:
                                            print(f"\n{error}")
                                    else:
                                        print(fn.not_found("Class"))
                                else:
                                    print(fn.not_found("Branch"))
                            else:
                                break

                        elif choice == 5:
                            break

                        else:
                            print(f"\n{fn.invalid()}")
                        
                elif choice == 2:
                    while True:                                                                  
                        print()                                                                  
                        print("===============================")                                 
                        print("/Main/Academic/Class-And-Section/Control-Section")                  
                        print("===============================\n") 
                        print("1. View Section")                              
                        print("2. Create Section")                                                 
                        print("3. Edit Section")                                                   
                        print("4. Delete Section")                                                 
                        print("5. Return\n") 

                        choice = fn.inputs("choice", "int")

                        if choice == 1:
                            print()                                                                  
                            print("===============================")                                 
                            print("/Main/Academic/Class-And-Section/Control-Section/View-Section")                  
                            print("===============================\n")

                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")

                                if branchs:
                                    branch = {}

                                    for bra in branchs:
                                        branch[bra["branch_name"]] = bra["id"]
                                    
                                    branch_name = fn.dropdown("Branch", branch)
                                    sections = sql.select_all("section")
                                    section = []
                                    print()

                                    headers = ["No.", "Branch", "Section Name"]
                                    data = []
                                    No = 1

                                    for sec in sections:
                                        if sec["branch_id"] == branch[branch_name]:
                                            section.append(sec["section_name"])
                                            data.append([No, branch_name, sec["section_name"]])
                                        No += 1
                                            
                                    if section:
                                        fn.table_view(title="Sections", datas=data, headers=headers)
                                    else:
                                        print(fn.not_found("Section In This Branch"))

                                else:
                                    print(fn.not_found("Branch"))
                            else:
                                break

                        elif choice == 2:                                                          
                            print()                                                              
                            print("===============================")                             
                            print("/Main/Academic/Class-And-Section/Control-Section/Create-Section") 
                            print("===============================\n")                           
                                                                                                 
                            if staff["role_name"] == "superadmin":                               
                                branchs = sql.select_all("branch")

                                if branchs:
                                    branch = {}

                                    for bra in branchs:
                                        branch[bra["branch_name"]] = bra["id"]

                                    choice = fn.dropdown("Branch Name", branch)
                                    section_name = fn.inputs("Section Name", "str")

                                    section = []
                                    try:
                                        cursor.execute(f"SELECT * FROM `section` WHERE 1")
                                        sections = cursor.fetchall()

                                        for sec in sections:
                                            if sec["branch_id"] == branch[choice]:
                                                section.append(sec["section_name"])

                                    except mysql.connector.Error as error:
                                        pass             
                                        
                                    if section_name not in section:
                                        capacity = fn.inputs("Section Capacity", "int")

                                        try:
                                            cursor.execute(f"""
                                                    INSERT INTO `section`(`section_name`, `capacity`, `branch_id`)
                                                        values('{section_name}', '{capacity}', '{branch[choice]}')
                                                """)
                                            db.commit()
                                        except mysql.connector.Error as error:
                                            print(f"\n{error}")

                                        print(f"\n{section_name}: Created Susscessfully")
                                    else:
                                        print(f"\nSection Name is Taken!")
                                else:
                                    print(fn.not_found("Branch"))

                        elif choice == 3:
                            print()                                                  
                            print("===============================")                 
                            print("/Main/Academic/Class-And-Section/Control-Section/Edit-Section")
                            print("===============================\n")   

                            if staff["role_name"] == "superadmin":
                                branchs = sql.select_all("branch")

                                branch = {}

                                for bra in branchs:
                                    branch[bra["branch_name"]] = bra["id"]

                                if branch:
                                    branch_name = fn.dropdown("Branch", branch)

                                    try:
                                        cursor.execute("SELECT * FROM `section` WHERE 1")
                                        sections = cursor.fetchall()
                                    except mysql.connector.Error as error:
                                        print(f"\n{error}")

                                    section = {}

                                    for sec in sections:
                                        if sec["branch_id"] == branch[branch_name]:
                                            section[sec["section_name"]] = sec["id"]
                                    
                                    if section:
                                        section_name = fn.dropdown("Section", section)

                                        try:                                                 
                                            cursor.execute(f"SELECT * FROM `section` WHERE `id` = '{section[section_name]}'")
                                            sec = cursor.fetchone() 
                                        except mysql.connector.Error as error:               
                                            print(f"\n{error}")                              

                                        old = sec["section_name"]
                                        section_name = pr("Section Name: ", default=sec["section_name"])

                                        if section_name == old or section_name not in section:
                                            capacity = pr("Capacity: ", default=str(sec["capacity"]))
                                            try:
                                                cursor.execute(f"""UPDATE `section` SET `section_name` = '{section_name}', 
                                                `capacity` = '{capacity}' WHERE `id` = '{section[old]}'""")

                                                db.commit()
                                            except mysql.connector.Error as error:
                                                print(f"\n{error}")
                                            
                                            print(f"\n{section_name}: edited sussesfully!")

                                        else:
                                            print(f"\nSection Name Already Taken!")

                                    else:
                                        print(fn.not_found("section in this branch"))
                                else:
                                    print(fn.not_found("Branch"))
                            else:
                                break

                        elif choice == 4:
                            print()                                                               
                            print("===============================")                              
                            print("/Main/Academic/Class-And-Section/Control-Section/Delete-Section")
                            print("===============================\n")

                            branchs = sql.select_all("branch")

                            branch = {}     

                            for bra in branchs:                                      
                                branch[bra["branch_name"]] = bra["id"] 

                            if branch:                                               
                                branch_name = fn.dropdown("Branch", branch)

                                try:                                                                                                   
                                    cursor.execute("SELECT * FROM `section` WHERE 1")
                                    sections = cursor.fetchall()                     
                                except mysql.connector.Error as error:               
                                    print(f"\n{error}")       

                                section = {}        

                                for sec in sections:                                 
                                    if sec["branch_id"] == branch[branch_name]:      
                                        section[sec["section_name"]] = sec["id"]     
                                                                                     
                                if section:                                          
                                    section_name = fn.dropdown("Section", section)

                                    try:
                                        cursor.execute(f"DELETE FROM `section` WHERE `id` = {section[section_name]}")
                                        db.commit()
                                        print(f"\n{section_name}: Deleted!")
                                    except mysql.connector.Error as error:
                                        print(f"\n{error}")  

                                else:
                                    print(fn.not_found("Section"))
                            else:
                                print(fn.not_found("Branch"))

                        elif choice == 5:
                            break

                        else:
                            print(fn.invalid())

                elif choice == 3:
                    break

        elif choice == 2:
            while True:
                print()                                   
                print("===============================")  
                print("/Main/Academic/Subject") 
                print("===============================\n")
                print("1. Control Subject")                 
                print("2. Assign Subject To Class")               
                print("3. Return\n")

                choice = fn.inputs("choice", "int")

                if choice == 1:
                    while True:
                        print()                                   
                        print("===============================")  
                        print("/Main/Academic/Subject/Control Subject") 
                        print("===============================\n")
                        print("1. View Subject")
                        print("2. Add Subject")             
                        print("3. Edit Subject")             
                        print("4. Delete Subject")             
                        print("5. Return\n")

                        choice = fn.inputs("choice", "int")

                        if choice == 1:
                            while True:
                                print()                                        
                                print("===============================")       
                                print("/Main/Academic/Subject/Control-Subject/View_Subject")
                                print("===============================\n")     
                                print("1. View All Subject")                       
                                print("2. Filter By Class")                        
                                print("3. Return\n")  

                                choice = fn.inputs("choice", "int")

                                if choice == 1:
                                    print()                                        
                                    print("===============================")       
                                    print("/Main/Academic/Subject/Control-Subject/View-Subject/All_Subject")
                                    print("===============================\n")

                                    branchs = sql.select_all("branch")
                                    branch = {}

                                    if branchs:
                                        for bra in branchs:
                                           branch[bra["branch_name"]] = bra["id"]

                                        branch_name = fn.dropdown("Branch", branch)
                                        subjects = sql.select_by_branch(table="subject", branch_id=branch[branch_name])

                                        if subjects:
                                            headers = ["No.", "Branch", "Subject Name", "Subject Code", "Subject Author"]
                                            data = []
                                            No = 1 

                                            for sub in subjects:
                                                data.append([No, branch_name, sub["subject_name"], sub["subject_code"], 
                                                             sub["subject_author"] if sub["subject_author"] else "NG"])
                                                No += 1

                                            fn.table_view(title="Subjects", datas=data, headers=headers)
                                        else:
                                            print(fn.not_found("Subject"))
                                    else:
                                        print(fn.not_found("Branch"))

                                elif choice == 2:
                                    ids = fn.filters()
                                    if ids:
                                        branch_id, class_id, section_id = ids
                                        cursor.execute("""SELECT `subject_id` FROM `subject_class_assign` WHERE 
                                                               `branch_id` = %s and `class_id` = %s and section_id = %s""",
                                                               (branch_id, class_id, section_id))
                                        subject_id = cursor.fetchall()
                                        
                                        if subject_id:
                                            headers = ["No.", "Subject Name", "Subject Code", "Subject Author"]
                                            datas = []
                                            No = 1
                                            
                                            for subject in subject_id:
                                                for key, id in subject.items():
                                                    try:                                                                                
                                                        cursor.execute("""SELECT * FROM `subject` WHERE `id` = %s""",
                                                                        (id,))                           
                                                        sub = cursor.fetchall()
                                                        for su in sub:
                                                            datas.append([No, su["subject_name"], 
                                                                        su["subject_code"],
                                                                        su["subject_author"] if su["subject_author"] else "NG"])
                                                        No += 1
                                                    except mysql.connector.Error as error:                                              
                                                        print(f"\n{error}")
    
                                            fn.table_view(title="Subject", datas=datas, headers=headers)
                                        else:
                                            print(fn.not_found("Subject"))
    
                                elif choice == 3:
                                    break

                                else:
                                    print(fn.invalid())

                        elif choice == 2:
                            print()                                                                     
                            print("===============================")                                    
                            print("/Main/Academic/Subject/Control-Subject/Add-Subject")                    
                            print("===============================\n")

                            branchs = sql.select_all("branch")                                          
                            branch = {}                                                                 

                            if branchs:                                                                  
                                for bra in branchs:                                                     
                                   branch[bra["branch_name"]] = bra["id"] 

                                branch_name = fn.dropdown("Branch", branch)
                                branch_id = branch[branch_name]                        
                                subjects = sql.select_by_branch(table="subject", branch_id=branch[branch_name])

                                subject_names = []
                                subject_codes = []

                                for subject in subjects:
                                    subject_names.append(subject["subject_name"])
                                    subject_codes.append(subject["subject_code"])


                                subject_name = fn.inputs("Subject Name*", "str")
                                subject_code = fn.inputs("Subject Code*", "str")
                                subject_author = fn.inputs("Subject Author", "str")

                                if subject_name:
                                    if subject_code:
                                        if subject_name not in subject_names:
                                            if subject_code not in subject_codes:
                                                sql.insert_subject(subject_name=subject_name,
                                                                   subject_code=subject_code,
                                                                   subject_author=subject_author,
                                                                   branch_id=branch_id)
                                            else:
                                                print("\nSubject Code Is Taken!")
                                        else:
                                            print("\nSubject Name Is Taken!")
                                    else:
                                        print("\nSubject Code Is Reqired!")
                                else:
                                    print("\nSubject Code Is Reqired!")                                        
                            else:                                                                       
                                print(fn.not_found("Branch"))                                           

                        elif choice == 3:
                            print()                                                                 
                            print("===============================")                                
                            print("/Main/Academic/Subject/Control-Subject/Edit-Subject")             
                            print("===============================\n")                              
                            branchs = sql.select_all("branch")                                      
                            branch = {}                                                             

                            if branchs:                                                             
                                for bra in branchs:                                                 
                                    branch[bra["branch_name"]] = bra["id"]     

                                    branch_name = fn.dropdown("Branch", branch)                         
                                    branch_id = branch[branch_name]                                     
                                    subjects = sql.select_by_branch(table="subject", branch_id=branch[branch_name])

                                    if subjects:
                                        subject_name_id = {}
                                        subject_names = []                                                  
                                        subject_codes = []

                                        for subject in subjects:
                                            subject_name_id[subject["subject_name"]] = subject["id"]

                                        subject = fn.dropdown("Subject", subject_name_id)
                                        subject_id = subject_name_id[subject]
                                        print(subject_id)

                                        for sub in subjects:
                                            if subject != sub["subject_name"]:                                        
                                                subject_names.append(sub["subject_name"])                   
                                                subject_codes.append(sub["subject_code"])

                                        try:
                                            cursor.execute(f"SELECT * FROM `subject` WHERE `id` = {subject_name_id[subject]}")
                                            subject = cursor.fetchone()
                                        except mysql.connector.Error as error:
                                            print(f"\n{error}")

                                        subject_name = pr("Subject Name* ", default=subject["subject_name"])                    
                                        subject_code = pr("Subject Code* ", default=subject["subject_code"])                    
                                        subject_author = pr("Subject Author ", default=subject["subject_author"]) 

                                        if subject_name:                                                    
                                            if subject_code:                                                
                                                if subject_name not in subject_names:                       
                                                    if subject_code not in subject_codes:                   
                                                        sql.update_subject(subject_name=subject_name,       
                                                                        subject_code=subject_code,       
                                                                        subject_author=subject_author,   
                                                                        id=subject_id)             
                                                    else:                                                   
                                                        print("\nSubject Code Is Taken!")                     
                                                else:                                                       
                                                    print("\nSubject Name Is Taken!")                         
                                            else:                                                           
                                                print("\nSubject Code Is Reqired!")                           
                                        else:                                                               
                                            print("\nSubject Code Is Reqired!")
                                    else:
                                        print(fn.not_found("Section"))                               
                                else:                                                                   
                                    print(fn.not_found("Branch"))                                       

                        elif choice == 4:
                         print()                                                                                         
                         print("===============================")                                                        
                         print("/Main/Academic/Subject/Control-Subject/Edit-Subject")                                    
                         print("===============================\n")                                                      
                         branchs = sql.select_all("branch")                                                              
                         branch = {}                                                                                     
                                                                                                                         
                         if branchs:                                                                                     
                             for bra in branchs:                                                                         
                                branch[bra["branch_name"]] = bra["id"]
 
                             branch_name = fn.dropdown("Branch", branch)                                                 
                             branch_id = branch[branch_name]         
 
                             subjects = sql.select_by_branch(table="subject", branch_id=branch[branch_name])
 
                             if subjects:                                                                                
                                 subject_name_id = {}                                                                                                                                         
                                 for subject in subjects:                                                                
                                     subject_name_id[subject["subject_name"]] = subject["id"]                            
                                 subject = fn.dropdown("Subject", subject_name_id)                                       
                                 subject_id = subject_name_id[subject]
 
                                 sql.delete_subject(subject_name=subject, id=subject_id)
                             else:                                                                                       
                                 print(fn.not_found("Section"))                                                          
                         else:                                                                                           
                             print(fn.not_found("Branch"))                                                               

                        elif choice == 5:
                            break

                        else:
                            print(fn.invalid())

                elif choice == 2:
                    print()                                        
                    print("===============================")       
                    print("/Main/Academic/Subject/Assign-Subject-To-Class")
                    print("===============================\n")

                    branchs = sql.select_all("branch")
                    branch = {}

                    if branchs:
                        for bra in branchs:
                            branch[bra["branch_name"]] = bra["id"]

                        branch_name = fn.dropdown("Branch", branch)
                        branch_id = branch[branch_name]
                        classs = sql.select_by_branch(table="class", branch_id=branch_id)
                        class_id = {}

                        if classs:
                            if type(classs) == type([]):
                                for cla in classs:
                                    class_id[cla["class_name"]] = cla["id"]
                            else:
                                class_id[classs["class_name"]] = classs["id"]

                            class_name = fn.dropdown("Class", class_id)
                            class_id = class_id[class_name]
                            sections = sql.select_section(class_id)

                            if sections:
                                section_name = fn.dropdown("Section", sections)
                                section_id = sections[section_name]
                                subjects = sql.select_by_branch(table="subject", branch_id=branch_id)
                                subject = {}

                                cursor.execute("""SELECT * FROM `subject_class_assign` WHERE                   
                                                 `branch_id` = %s and `class_id` = %s and `section_id` = %s""",
                                                 (branch_id, class_id, section_id))                            
                                exist_subject = cursor.fetchall()

                                exist = []

                                for x in exist_subject:
                                    exist.append(x["subject_id"])

                                if subjects:
                                    if type(subjects) == type([]):
                                        for sub in subjects:
                                            if sub["id"] not in exist:
                                                subject[sub["subject_name"]] = sub["id"]
                                    else:
                                        if subjects["id"] not in exist:
                                            subject[subjects["subject_name"]] = subjects["id"]


                                    if subject:
                                        subject_name = fn.checkbox("Subject", subject)
                                        subject_id = []

                                        for sub in subject_name:
                                            subject_id.append(subject[sub])

                                        for id in subject_id:
                                            try:
                                                cursor.execute("""INSERT INTO `subject_class_assign`(`subject_id`, 
                                                                `class_id`, `section_id`, `branch_id`) VALUES (%s, %s, %s, %s)""",
                                                                (id, class_id, section_id, branch_id))
                                                db.commit() 
                                            except mysql.connector.Error as error:
                                                print(f"\n{error}")                        
                                        print(f"\nAllocation Is Completed!")
                                    else:
                                        print("\nAll Subject Is Allocated! No Remain Subject!")
                                else:
                                    print(fn.not_found("Subject"))
                            else:
                                print(fn.not_found("Section In This Class!"))
                        else:
                            print(fn.not_found("Class"))
                    else:
                        print(fn.not_found("Branch"))

                elif choice == 3:
                    break

                else:
                    print(fn.invalid())

        elif choice == 3:
            while True:
                print("\n===============================")
                print("/Main/Academic/Class-Schedule")                          
                print("===============================")
                print()      
                print("1. View Schedule")                           
                print("2. Add Schedule")                   
                print("3. Edit Schedule")                      
                print("4. Return\n") 

                choice = fn.inputs("choice", "int")      

                if choice == 1:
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

                            fn.table_view(title="Class Schedule", headers=headers, datas=datas)

                        else:
                            print(fn.not_found("Schedule In This Class!"))
                    
                elif choice == 2:

                    filters = fn.filters()

                    if filters:
                        branch_id, class_id, section_id = filters

                        day = fn.dropdown("Select Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])

                        try:
                            cursor.execute("""SELECT * FROM `class_schedule` WHERE
                                            `branch_id` = %s and `class_id` = %s and `section_id` = %s
                                            and `day` = %s""",
                                            (branch_id, class_id, section_id, day))
                            schedule = cursor.fetchone()

                        except mysql.connector.Error as error:
                            print(f"\n{error}")

                        if schedule:
                            print("\n#===========================================#")
                            print(f"A Class Schedule Already Exists For {day}.")
                            print("Try To Edit It Instead.")
                            print("#===========================================#\n")

                        else:
                            try:
                                cursor.execute("""SELECT `subject_id` FROM `subject_class_assign` WHERE
                                                `branch_id` = %s and `class_id` = %s and `section_id` = %s""",
                                                (branch_id, class_id, section_id))
                                subjects = cursor.fetchall()

                                count = len(subjects)

                            except mysql.connector.Error as error:
                                print(f"\n{error}")
                                subjects = []
                                count = 0

                            if count >= 7:
                                subject = {}

                                try:
                                    for sub in subjects:
                                        cursor.execute("""SELECT * FROM `subject` WHERE `id` = %s""",
                                                        (sub["subject_id"],))
                                        sub = cursor.fetchone()
                                        subject[sub["subject_name"]] = sub["id"]

                                except mysql.connector.Error as error:
                                    print(f"\n{error}")

                                selected_subjects = {}

                                period_1 = fn.dropdown("Period 1", subject)
                                selected_subjects[period_1] = subject[period_1]
                                del subject[period_1]

                                period_2 = fn.dropdown("Period 2", subject)
                                selected_subjects[period_2] = subject[period_2]
                                del subject[period_2]

                                period_3 = fn.dropdown("Period 3", subject)
                                selected_subjects[period_3] = subject[period_3]
                                del subject[period_3]

                                period_4 = fn.dropdown("Period 4", subject)
                                selected_subjects[period_4] = subject[period_4]
                                del subject[period_4]

                                period_5 = fn.dropdown("Period 5", subject)
                                selected_subjects[period_5] = subject[period_5]
                                del subject[period_5]

                                period_6 = fn.dropdown("Period 6", subject)
                                selected_subjects[period_6] = subject[period_6]
                                del subject[period_6]

                                period_7 = fn.dropdown("Period 7", subject)
                                selected_subjects[period_7] = subject[period_7]
                                del subject[period_7]

                                print()
                                print(f"Day: {day}")
                                print("Please Review The Periods!\n")

                                ask = fn.dropdown("Do You Want To Continue....", ["Yes", "No"])

                                if ask == "Yes":
                                    try:
                                        cursor.execute("""INSERT INTO `class_schedule`(`class_id`, `section_id`,
                                                        `branch_id`, `day`, `period_1`, `period_2`, `period_3`, `period_4`,
                                                        `period_5`, `period_6`, `period_7`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                                        (class_id, section_id, branch_id, day, selected_subjects[period_1],
                                                        selected_subjects[period_2], selected_subjects[period_3],
                                                        selected_subjects[period_4], selected_subjects[period_5],
                                                        selected_subjects[period_6], selected_subjects[period_7]))

                                        db.commit()

                                        print("\nSchedule Is Added!")

                                    except mysql.connector.Error as error:
                                        print(f"\n{error}")

                                else:
                                    print("\nOperation Canceled!")

                            else:
                                print("\n#===========================================#")
                                print(f"The Total Amount Of Subject In This Class And Section Is {count}")
                                print("But The Minimum Amount Of Subject In One Class Must Be 7 And More!")
                                print("Try To Create Subject Or Allocate To This Class")
                                print("To Add Or Allocate Use [Main/Acadamic/Class-And-Section]")
                                print("#===========================================#\n")

                elif choice == 3:

                    filters = fn.filters()

                    if filters:
                        branch_id, class_id, section_id = filters

                        day = fn.dropdown("Select Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])

                        try:
                            cursor.execute("""SELECT * FROM `class_schedule` WHERE
                                            `branch_id` = %s AND `class_id` = %s AND `section_id` = %s
                                            AND `day` = %s""",
                                            (branch_id, class_id, section_id, day))
                            schedule = cursor.fetchone()

                        except mysql.connector.Error as error:
                            print(f"\n{error}")
                            schedule = None

                        if not schedule:
                            print("\n#===========================================#")
                            print(f"There Is No Class Schedule Created For {day}.")
                            print("Please Create A Class Schedule First.")
                            print("#===========================================#\n")

                        else:
                            try:
                                cursor.execute("""SELECT `subject_id` FROM `subject_class_assign` WHERE
                                                `branch_id` = %s AND `class_id` = %s AND `section_id` = %s""",
                                                (branch_id, class_id, section_id))
                                subjects = cursor.fetchall()

                                subject = {}

                                for sub in subjects:
                                    cursor.execute("""SELECT * FROM `subject` WHERE `id` = %s""",
                                                    (sub["subject_id"],))
                                    sub = cursor.fetchone()

                                    subject[sub["subject_name"]] = sub["id"]

                                if len(subject) >= 7:

                                    selected_subjects = {}

                                    period_1 = fn.dropdown("Period 1", subject)
                                    selected_subjects[period_1] = subject[period_1]
                                    del subject[period_1]

                                    period_2 = fn.dropdown("Period 2", subject)
                                    selected_subjects[period_2] = subject[period_2]
                                    del subject[period_2]

                                    period_3 = fn.dropdown("Period 3", subject)
                                    selected_subjects[period_3] = subject[period_3]
                                    del subject[period_3]

                                    period_4 = fn.dropdown("Period 4", subject)
                                    selected_subjects[period_4] = subject[period_4]
                                    del subject[period_4]

                                    period_5 = fn.dropdown("Period 5", subject)
                                    selected_subjects[period_5] = subject[period_5]
                                    del subject[period_5]

                                    period_6 = fn.dropdown("Period 6", subject)
                                    selected_subjects[period_6] = subject[period_6]
                                    del subject[period_6]

                                    period_7 = fn.dropdown("Period 7", subject)
                                    selected_subjects[period_7] = subject[period_7]
                                    del subject[period_7]

                                    print()
                                    print(f"Day: {day}")
                                    print("Please Review The Periods!\n")

                                    ask = fn.dropdown("Do You Want To Continue....", ["Yes", "No"])

                                    if ask == "Yes":
                                        try:
                                            cursor.execute("""UPDATE `class_schedule` SET `period_1` = %s, `period_2` = %s,
                                                            `period_3` = %s, `period_4` = %s, `period_5` = %s,
                                                            `period_6` = %s, `period_7` = %s WHERE `class_id` = %s
                                                            AND `section_id` = %s AND `branch_id` = %s AND `day` = %s""",
                                                            (selected_subjects[period_1], selected_subjects[period_2],
                                                            selected_subjects[period_3], selected_subjects[period_4],
                                                            selected_subjects[period_5], selected_subjects[period_6],
                                                            selected_subjects[period_7], class_id, section_id, branch_id, day))

                                            db.commit()

                                            print("\nSchedule Is Updated!")

                                        except mysql.connector.Error as error:
                                            print(f"\n{error}")

                                    else:
                                        print("\nOperation Canceled!")

                                else:
                                    print("\n#===========================================#")
                                    print(f"The Total Amount Of Subject In This Class And Section Is {len(subject)}")
                                    print("But The Minimum Amount Of Subject In One Class Must Be 7 Or More!")
                                    print("#===========================================#\n")

                            except mysql.connector.Error as error:
                                print(f"\n{error}")
            
                elif choice == 4:
                    break

                else:
                    print(fn.invalid())

        elif choice == 4:
            break

        else:
            print("\nInvalid Choice!")
        
                                    