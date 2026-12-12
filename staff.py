from database import *  # database connection and cursor
import functions as fn  # shared input, menu, and helper functions
import sql  # staff and role lookup queries
from prompt_toolkit import prompt as pr  # edit a field with its current value

def Staff():
    while True:
        print()                                   
        print("===============================")  
        print("/Main/Staff")                   
        print("===============================\n")
        print("1. View Staff")
        print("2. Search Staff")            
        print("3. Add Staff")                       
        print("4. Edit Staff")                
        print("5. Delete Staff")                    
        print("6. Return\n")                      
                                                  
        choice = fn.inputs("choice", "int")

        if choice == 1:
            while True:
                print()                                   
                print("===============================")  
                print("/Main/Staff/View-Staff")            
                print("===============================\n")
                print("1. View All Staff")
                print("2. Filter Staff By Role")
                print("3. Return\n")

                choice = fn.inputs("choice", "int")

                if choice == 1:
                    branch = fn.branch_select()

                    if branch:                                
                        branch_id, branch_name = branch
                        role = sql.select_all("Role") 

                        if role:
                            cursor.execute("SELECT * FROM `staff` WHERE `branch_id` = %s", (branch_id,))
                            staffs = cursor.fetchall()

                            if staffs:
                                headers = ["No", "Staff Role", "Staff ID", "Name", "Age", "Email", "Sex", "DOB"]
                                datas = []
                                No = 1

                                for sta in staffs:
                                    cursor.execute("SELECT `role_name` FROM `role` WHERE `id` = %s", (sta["role_id"],))
                                    role = cursor.fetchone()

                                    role_name = role["role_name"]
                                    full_name = sta["first_name"] + " " + sta["middle_name"] + " " + sta["last_name"]
                                    if sta["staff_id"] != 1:
                                        datas.append([No, role_name, sta["staff_id"], full_name, sta["age"], sta["email"], sta["gender"], sta["dob"]])
                                    No += 1
                                fn.table_view(title="Staff", headers=headers, datas=datas)
                            else:
                                print(fn.not_found("Staff")) 
                        else:
                            print(fn.not_found("Role"))       

                elif choice == 2:
                    branch = fn.branch_select() 

                    if branch:                         
                        branch_id, branch_name = branch
                        role = fn.role_select()      

                        if role:                       
                            role_id, role_name = role

                            cursor.execute("SELECT * FROM `staff` WHERE `role_id` = %s and `branch_id` = %s", (role_id, branch_id))
                            staffs = cursor.fetchall()

                            if staffs:
                                headers = ["No", "Staff ID", "Name", "Age", "Email", "Sex", "DOB"]                                      
                                datas = []                                                                                                            
                                No = 1    

                                for sta in staffs: 
                                    try:                                                                                                   
                                        cursor.execute("SELECT `role_name` FROM `role` WHERE `id` = %s", (sta["role_id"],))    
                                        full_name = sta["first_name"] + " " + sta["middle_name"] + " " + sta["last_name"]
                                        consume = cursor.fetchall()
                                    except mysql.connector.Error as error:
                                        print(f"\n{error}")

                                    if sta["staff_id"] != 1:                                                                                          
                                        datas.append([No, sta["staff_id"], full_name, sta["age"], sta["email"], sta["gender"], sta["dob"]])
                                    No += 1                                                                                                           
                                fn.table_view(title="Staff", headers=headers, datas=datas)

                            else:
                                print(fn.not_found("Staff In This Role!"))
                        else:
                            print(fn.not_found("Role")) 

                elif choice == 3:
                    break

                else:
                    print(fn.invalid())

        elif choice == 2:
            branch = fn.branch_select()

            if branch:
                branch_id, branch_name = branch

                search = fn.inputs("Search Staff", "str")

                if search:
                    cursor.execute("""
                        SELECT * FROM `staff`
                        WHERE `branch_id` = %s
                        AND (`staff_id` LIKE %s OR `first_name` LIKE %s OR `middle_name` LIKE %s OR `last_name` LIKE %s
                            OR `email` LIKE %s OR `username` LIKE %s)""", 
                            (branch_id, f"%{search}%", f"%{search}%", f"%{search}%", f"%{search}%", f"%{search}%",
                            f"%{search}%"))

                    staffs = cursor.fetchall()

                    if staffs:
                        headers = ["No", "ID", "Name", "Email", "Age", "Gender", "DOB", "Username"]
                        datas = []
                        No = 1
                        for sta in staffs:
                            datas.append([No, sta['staff_id'], f"{sta['first_name']} {sta['middle_name']} {sta['last_name']}",
                                          sta['email'], sta['age'], sta['gender'], sta['dob'], sta['username']])
                            No += 1

                        fn.table_view(title=f"Search Result For: {search}", headers=headers, datas=datas)
                    else:
                        print(fn.not_found("Staff"))
                        
        elif choice == 3:
            print()                                        
            print("===============================")  
            print("/Main/Staff/Add-Staff")                   
            print("===============================\n")

            branch = fn.branch_select()

            if branch:
                branch_id, branch_name = branch
                role = fn.role_select()

                if role:
                    role_id, role_name = role

                    first_name =  fn.inputs("Staff First Name*", "str")
                    first_name = fn.text_corrector(text=first_name)
                    middle_name = fn.inputs("Staff Middle Name*", "str")
                    middle_name = fn.text_corrector(text=middle_name)
                    last_name = fn.inputs("Staff Last Name*", "str")
                    last_name = fn.text_corrector(text=last_name)
                    age = fn.inputs("Staff Age*", "int")
                    gender = fn.dropdown("Staff Gender*", ["Male", "Female"])
                    dob_date = fn.inputs("Staff DOB (Date)*", "int")

                    if dob_date in range(0, 31):
                        dob_date = str(dob_date)
                        months = ["January", "February", "March", "April", "May", "June",
                                  "July", "August", "September", "October", "November", "December"]
                        dob_month = fn.dropdown("Staff DOB (Month)*", months)
                        dob_year = fn.inputs("Staff DOB (Year)*", "int")
                        dob_year = str(dob_year)
                        dob = f"{dob_date}/{dob_month}/{dob_year}"
                        email = fn.inputs("Staff Email", "str")

                        if email:
                            emails = sql.select_all("staff")
                            exist_email = []

                            for em in emails:
                                exist_email.append(em["email"])
                            if email in exist_email:
                                while True:
                                    print("\nEmail Alredy Exist!")
                                    email = fn.inputs("Staff Email", "str")
                                    if email not in exist_email:
                                        if "@gmail.com" in email:
                                            break
                                        else:
                                            print("\nInvalid Email!")
                                    
                            print()
                            print("#===========================#")
                            print("#===========================#")
                            print()

                            def add_staff():
                                usernames = sql.select_all("staff")
                                exist_username = []

                                for user in usernames:
                                    exist_username.append(user["username"])

                                while True:
                                    username = fn.inputs("Username", "str")
                                    if username not in exist_username:
                                        if len(username) >= 6:
                                            break
                                        else:
                                            print("\nusername must be at least 6 digit")
                                    else:
                                        print("\nusername alredy exist!")

                                while True:                                             
                                    password = fn.inputs("Password", "str")                 
                                    if len(password) >= 6:                          
                                        break                                       
                                    else:                                           
                                        print("\npassword must be at least 6 digit")

                                old_password = password
                                password = fn.hash_password(password)
                                cursor.execute("SELECT * FROM `branch` WHERE `id` = %s", (branch_id,))
                                branch_name = cursor.fetchone()
                                staff_id = fn.generate_staff_id(branch_id=branch_id, 
                                                                prifix=branch_name["branch_code"].upper(),
                                                                len_digit=5)
                                
                                if first_name and middle_name and last_name and age and gender and dob: 
                                    try:
                                        cursor.execute("""INSERT INTO `staff`(`staff_id`, `first_name`, 
                                                    `middle_name`, `last_name`, `email`, `age`, `gender`, 
                                                    `dob`, `role_id`, `username`, `password`, `branch_id`) 
                                                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                                    (staff_id, first_name, middle_name, last_name, email, age,
                                                     gender, dob, role_id, username, password, branch_id))
                                        db.commit()

                                        print("\n#===============================#")
                                        print(f"Staff Name: {first_name} {last_name}")
                                        print(f"Staff ID: {staff_id}")
                                        print(f"Staff Username: {username}")
                                        print(f"Staff Password: {old_password}")
                                        print(f"Added Successfully!")
                                        print("#=================================#")
                                        
                                        if email:
                                            fn.email_register_staff(branch_id=branch_id, branch_name=branch_name, 
                                                                    receiver_email=email, receiver_name=first_name,
                                                                    receiver_role=role_name, username=username, 
                                                                    password=old_password)
                                    except mysql.connector.Error as error:
                                        print(f"\n{error}") 
                                else:
                                    print("\nPlease Fill All Required Field!")
                            add_staff()
                        else:
                            def add_staff():                                                                       
                                usernames = sql.select_all("staff")                                                
                                exist_username = []                                                                
                                for user in usernames:                                                             
                                    exist_username.append(user["username"])                                     
                                while True:                                                                        
                                    username = fn.inputs("Username", "str")                                        
                                    if username not in exist_username:                                             
                                        if len(username) >= 6:                                                     
                                            break                                                                  
                                        else:                                                                      
                                            print("\nusername must be at least 6 digit")                           
                                    else:                                                                          
                                        print("\nusername alredy exist!")                                          
                                while True:                                                                        
                                    password = fn.inputs("Password", "str")                                        
                                    if len(password) >= 6:                                                         
                                        break                                                                      
                                    else:                                                                          
                                        print("\npassword must be at least 6 digit")                               
                                old_password = password                                                            
                                password = fn.hash_password(password)                                              
                                staff_id = fn.generate_staff_id(branch_id=branch_id, prifix=branch_name,           
                                                                len_digit=5)                                       
                                                                                                                   
                                if first_name and middle_name and last_name and age and gender and dob:            
                                    try:                                                                           
                                        cursor.execute("""INSERT INTO `staff`(`staff_id`, `first_name`,            
                                                    `middle_name`, `last_name`, `email`, `age`, `gender`,          
                                                    `dob`, `role_id`, `username`, `password`, `branch_id`)         
                                                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",    
                                                    (staff_id, first_name, middle_name, last_name, email, age,     
                                                     gender, dob, role_id, username, password, branch_id))         
                                        db.commit()                                                                
                                        print("\n#===============================#")                               
                                        print(f"Staff Name: {first_name} {last_name}")                             
                                        print(f"Staff ID: {staff_id}")                                             
                                        print(f"Staff Username: {username}")                                       
                                        print(f"Staff Password: {old_password}")                                   
                                        print(f"Added Successfully!")                                              
                                        print("#=================================#")                               
                                                                                                                   
                                        if email:                                                                  
                                            fn.email_register_staff(branch_id=branch_id, branch_name=branch_name,  
                                                                    receiver_email=email, receiver_name=first_name,
                                                                    receiver_role=role_name, username=username,    
                                                                    password=old_password)                         
                                    except mysql.connector.Error as error:                                         
                                        print(f"\n{error}")                                                        
                                else:                                                                              
                                    print("\nPlease Fill All Required Field!")                                     
                            add_staff()
                    else:
                        print("\nInvalid Date!")

        elif choice == 4:
            branch = fn.branch_select() 

            if branch:                                                                                                  
                branch_id, branch_name = branch                                                                         
                role = fn.role_select()   

                if role:                                                                                                
                    role_id, role_name = role                                                                           
                    cursor.execute("SELECT * FROM `staff` WHERE `role_id` = %s and `branch_id` = %s", (role_id, branch_id))
                    staffs = cursor.fetchall()        

                    if staffs:                                                                                          
                        staff = {}
                        for sta in staffs:
                            staff[sta["first_name"] + " " + sta["last_name"]] = sta["id"]

                        staff_name = fn.dropdown("Staff", staff)
                        staff_id = staff[staff_name]

                        cursor.execute("SELECT * FROM `staff` WHERE `id` = %s", (staff_id,))
                        staffs = cursor.fetchone()

                        first_name =  pr("Staff First Name* ", default=staffs["first_name"])                                            
                        first_name = fn.text_corrector(text=first_name)                                                
                        middle_name = pr("Staff Middle Name* ", default=staffs["middle_name"])                                           
                        middle_name = fn.text_corrector(text=middle_name)                                              
                        last_name = pr("Staff Last Name* ", default=staffs["last_name"])                                               
                        last_name = fn.text_corrector(text=last_name)
                        staffs["age"] = str(staffs["age"])                                                 
                        age = pr("Staff Age* ", default=staffs["age"])
                        age =int(age)
                        print(f"\nThe Defaultt Gender Is {staffs["gender"]}\n")                                                        
                        gender = fn.dropdown("Staff Gender*", ["Male", "Female"])
                        dob_date, dob_month, dob_year = staffs["dob"].split("/")                                      
                        dob_date = pr("Staff DOB (Date)* ", default=str(dob_date))
                        dob_date = int(dob_date)   

                        if dob_date in range(0, 31):                                                                   
                            dob_date = str(dob_date)                                                                   
                            months = ["January", "February", "March", "April", "May", "June",                          
                                      "July", "August", "September", "October", "November", "December"]
                            print(f"\nThe Default Month is: {dob_month}\n")                
                            dob_month = fn.dropdown("Staff DOB (Month)*", months)                                      
                            dob_year = pr("Staff DOB (Year)* ", default=str(dob_year))                                                                   
                            dob = f"{dob_date}/{dob_month}/{dob_year}"                                                 
                            email = pr("Staff Email ", default=staffs["email"])  

                            if email:                                                                                  
                                emails = sql.select_all("staff")                                                       
                                exist_email = []     

                                for em in emails:
                                    if staffs["email"] != em["email"]:                                                                  
                                        exist_email.append(em["email"]) 

                                if email in exist_email:        

                                    while True:                                                                        
                                        print("\nEmail Alredy Exist!")                                                 
                                        email = fn.inputs("Staff Email", "str")                                        
                                        if email not in exist_email:                                                   
                                            if "@gmail.com" in email:                                                  
                                                break                                                                  
                                            else:                                                                      
                                                print("\nInvalid Email!")                                              
                                                                                                                       
                                print()                                                                                
                                print("#===========================#")                                                 
                                print("#===========================#")                                                 
                                print() 


                                def add_staff():                                                                               
                                    usernames = sql.select_all("staff")                                                
                                    exist_username = []     

                                    for user in usernames:
                                        if staffs["username"] != user["username"]:                                                            
                                            exist_username.append(user["username"])  

                                    while True:                                                                        
                                        username = pr("Username:* ", default=staffs["username"])                                        
                                        if username not in exist_username:                                             
                                            if len(username) >= 6:                                                     
                                                break                                                                  
                                            else:                                                                      
                                                print("\nusername must be at least 6 digit")                           
                                        else:                                                                          
                                            print("\nusername alredy exist!")

                                    ask = fn.dropdown("\nDO YOU WENT TO CHANGE THE PASSWORD!", ["Yes", "No"])

                                    if ask == "Yes":                                     
                                        while True:                                                                        
                                            password = fn.inputs("Password", "str")                                        
                                            if len(password) >= 6:                                                         
                                                break                                                                      
                                            else:                                                                          
                                                print("\npassword must be at least 6 digit")                               
                                        old_password = password                                                            
                                        password = fn.hash_password(password)                                    
                                                                                                                        
                                        if first_name and middle_name and last_name and age and gender and dob:            
                                            try:                   
                                                cursor.execute("""UPDATE `staff` SET `first_name` = %s, `middle_name` = %s, `last_name` = %s, `email` = %s,
                                                                    `age` = %s, `gender` = %s, `dob` = %s, `role_id` = %s, `username` = %s,
                                                                    `password` = %s, `branch_id` = %s WHERE `id` = %s""",
                                                                    (first_name, middle_name, last_name, email, age, gender, dob, 
                                                                    role_id, username, password, branch_id, staff_id))
                                                db.commit()                                                                
                                                print("\n#===============================#")                               
                                                print(f"Staff Name: {first_name} {last_name}")                                            
                                                print(f"Staff Username: {username}")                                       
                                                print(f"Staff Password: {old_password}")                                   
                                                print(f"Edited Successfully!")                                              
                                                print("#=================================#")                               
                                                                                                                                                 
                                            except mysql.connector.Error as error:                                         
                                                print(f"\n{error}")                                                        
                                        else:                                                                              
                                            print("\nPlease Fill All Required Field!")
                                    else:
                                        if first_name and middle_name and last_name and age and gender and dob:        
                                            try:                                                                       
                                                cursor.execute("""UPDATE `staff` SET `first_name` = %s, `middle_name` = %s, `last_name` = %s, `email` = %s,
                                                                `age` = %s, `gender` = %s, `dob` = %s, `role_id` = %s, `username` = %s,                     
                                                                `branch_id` = %s WHERE `id` = %s""",                                                 
                                                               (first_name, middle_name, last_name, email, age, gender,                                    
                                                                dob, role_id, username, branch_id, staff_id))   
                                                
                                                db.commit()                                                            
                                                print("\n#===============================#")                           
                                                print(f"Staff Name: {first_name} {last_name}")                                        
                                                print(f"Staff Username: {username}")                               
                                                print(f"Edited Successfully!")                                         
                                                print("#=================================#")                           
                                                                                                                       
                                            except mysql.connector.Error as error:                                     
                                                print(f"\n{error}")                                                    
                                        else:                                                                          
                                            print("\nPlease Fill All Required Field!")                    
                            
                            usernames = sql.select_all("staff")                                                                          
                            exist_username = [] 

                            for user in usernames:
                                if staffs["username"] != user["username"]:                                                                                       
                                    exist_username.append(user["username"]) 

                            while True:                                                                                                  
                                username = pr("Username:* ", default=staffs["username"])         

                                if username not in exist_username:                                                                       
                                    if len(username) >= 6:                                                                               
                                        break                                                                                            
                                    else:                                                                                                
                                        print("\nusername must be at least 6 digit")                                                     
                                else:                                                                                                    
                                    print("\nusername alredy exist!")              

                            ask = fn.dropdown("\nDO YOU WENT TO CHANGE THE PASSWORD!", ["Yes", "No"])                                      
                            if ask == "Yes":                                                                                             
                                while True:                                                                                              
                                    password = fn.inputs("Password", "str")                                                              
                                    if len(password) >= 6:                                                                               
                                        break                                                                                            
                                    else:                                                                                                
                                        print("\npassword must be at least 6 digit")                                                     
                                old_password = password                                                                                  
                                password = fn.hash_password(password)                                                           
                                                                                                                                         
                                if first_name and middle_name and last_name and age and gender and dob:                                  
                                    try:                                                                                                 
                                        cursor.execute("""UPDATE `staff` SET `first_name` = %s, `middle_name` = %s, `last_name` = %s, `email` = %s,
                                                        `age` = %s, `gender` = %s, `dob` = %s, `role_id` = %s, `username` = %s,
                                                        `password` = %s, `branch_id` = %s WHERE `id` = %s""",
                                                        (first_name, middle_name, last_name, email, age, gender, dob, 
                                                         role_id, username, password, branch_id, staff_id))                                
                                        db.commit()                                                                                      
                                        print("\n#===============================#")                                                     
                                        print(f"Staff Name: {first_name} {last_name}")                                                                 
                                        print(f"Staff Username: {username}")                                                             
                                        print(f"Staff Password: {old_password}")                                                         
                                        print(f"Edited Successfully!")                                                                   
                                        print("#=================================#")                                                     
                                                                                                                                         
                                    except mysql.connector.Error as error:                                                               
                                        print(f"\n{error}")                                                                              
                                else:                                                                                                    
                                    print("\nPlease Fill All Required Field!")                                                           
                            else:                                                                                                        
                                if first_name and middle_name and last_name and age and gender and dob:                                  
                                    try:                                                                                                 
                                        cursor.execute("""UPDATE `staff` SET `first_name` = %s, `middle_name` = %s, `last_name` = %s, `email` = %s,
                                                        `age` = %s, `gender` = %s, `dob` = %s, `role_id` = %s, `username` = %s,
                                                        `branch_id` = %s WHERE `id` = %s""",
                                                       (first_name, middle_name, last_name, email, age, gender, 
                                                        dob, role_id, username, branch_id, staffs["id"]))                                          
                                        db.commit()                                                                                      
                                        print("\n#===============================#")                                                     
                                        print(f"Staff Name: {first_name} {last_name}")                                                                
                                        print(f"Staff Username: {username}")                                                             
                                        print(f"Edited Successfully!")                                                                   
                                        print("#=================================#")                                                     
                                                                                                                                         
                                    except mysql.connector.Error as error:                                                               
                                        print(f"\n{error}")                                                                              
                                else:                                                                                                    
                                    print("\nPlease Fill All Required Field!") 

        elif choice == 5:
            branch = fn.branch_select()

            if branch:
                branch_id, branch_name = branch
                role = fn.role_select()
                if role:
                    role_id, role_name = role
                    cursor.execute("SELECT * FROM `staff` WHERE `role_id` = %s AND `branch_id` = %s",
                                (role_id, branch_id))
                    staffs = cursor.fetchall()

                    if staffs:
                        staff = {}
                        for sta in staffs:
                            staff[sta["first_name"] + " " + sta["last_name"]] = sta["id"]

                        staff_name = fn.dropdown("Staff", staff)
                        staff_id = staff[staff_name]

                        cursor.execute("SELECT * FROM `staff` WHERE `id` = %s", (staff_id,))
                        staffs = cursor.fetchone()

                        print("\n#===============================#")
                        print(f"Staff Name: {staffs['first_name']} {staffs['last_name']}")
                        print(f"Staff ID: {staffs['staff_id']}")
                        print(f"Staff Username: {staffs['username']}")
                        print("#===============================#")

                        ask = fn.dropdown("\nDO YOU WANT TO DELETE THIS STAFF?", ["Yes", "No"])

                        if ask == "Yes":
                            try:
                                cursor.execute("""DELETE FROM `staff` WHERE `id` = %s""",
                                            (staffs["id"],))
                                db.commit()

                                print("\n#===============================#")
                                print("Staff Deleted Successfully!")
                                print("#===============================#")

                            except mysql.connector.Error as error:
                                print(f"\n{error}")

                        else:
                            print("\nStaff Deletion Cancelled!")

                    else:
                        print(fn.not_found("Staff"))
        
        elif choice == 6:
            break

        else:
            print(fn.invalid())