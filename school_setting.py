from database import *  # database connection and cursor
import functions as fn  # shared input, menu, and helper functions
import datetime  # current year for academic year checks
import sql  # branch and settings queries
from prompt_toolkit import prompt as pr  # edit a field with its current value

current_year = datetime.datetime.now().year

def School_Setting(staff):
    if staff["role_name"] == "superadmin":
        while True:
            print()                                   
            print("===============================")  
            print("/Main/School-Setting")                   
            print("===============================\n")
            print("1. Academic Year")             
            print("2. Email Setting")                     
            print("3. Return\n")

            choice = fn.inputs("choice", "int")
            
            if choice == 1:
                while True:
                    print()                                   
                    print("===============================")  
                    print("/Main/School-Setting/Academic-Year")             
                    print("===============================\n")
                    print("1. View Academic Year")                 
                    print("2. Add Academic Year")            
                    print("3. Assign Default Academic year")            
                    print("4. Edit Academic Year")            
                    print("5. Delete Academic Year")            
                    print("6. Return\n")  

                    choice = fn.inputs("choice", "int")

                    if choice == 1:
                        print()                                   
                        print("===============================")  
                        print("/Main/School-Setting/View-Academic_year")             
                        print("===============================\n")
                        
                        branch = fn.branch_select()

                        if branch:
                            branch_id, branch_name = branch

                            academic_year = sql.select_by_branch(table="academic_year", branch_id=branch_id)

                            if academic_year:
                                headers = ["No.", "Academic Year", "Status"]
                                datas = []
                                No = 1

                                if type(academic_year) == type([]):
                                    for year in academic_year:
                                        datas.append([No, year["academic_year"], year["status"]])
                                        No += 1
                                else:
                                    datas.append([No, academic_year["academic_year"], academic_year["status"]])


                                fn.table_view(title="Academic Year", datas=datas, headers=headers)

                            else:
                                print(fn.not_found("Academic Year"))

                    elif choice == 2:
                        print()                                         
                        print("===============================")        
                        print("/Main/School-Setting/Add-Academic_year")
                        print("===============================\n")

                        branch = fn.branch_select()       

                        if branch:                                      
                            branch_id, branch_name = branch
                            academic_years = sql.select_by_branch(table="academic_year", branch_id=branch_id)

                            academic_year = {}
                            academic_year_name = []

                            if type(academic_years) == type([]):
                                for year in academic_years:
                                    academic_year[year["academic_year"]] = year["status"]
                                    academic_year_name.append(year["academic_year"])
                            else:
                                academic_year[academic_years["academic_year"]] = academic_years["status"]
                                academic_year_name.append(academic_years["academic_year"])


                            start_year = fn.inputs("Start Year", "int")
                            end_year = fn.inputs("End Year", "int")
                            sta_end = f"{start_year}/{end_year}"

                            if sta_end not in academic_year_name:
                                if start_year < 3000:
                                    if end_year < 3000:
                                        if end_year > current_year:
                                            if start_year != end_year:
                                                if start_year > 1900:
                                                    if start_year < end_year:
                                                        try:
                                                            cursor.execute("""INSERT INTO `academic_year`(
                                                                        `academic_year`, `status`, 
                                                                        `branch_id`) VALUES (%s, %s, %s)""",
                                                                        (sta_end, "not_default", branch_id))
                                                            db.commit()
                                                            print(f"\n{sta_end} Added Successfully!")
                                                        except mysql.connector.Error as error:
                                                            print(f"\n{error}")
                                                    else:
                                                        print("\nEnd Year Must Be Greater!")
                                                else:
                                                    print("\nPlease Insert A Year Above 1900")
                                            else:
                                                print("S\ntart And End Year Can't Be Equal!")
                                        else:
                                            print(f"\nEnd Year Can't Be Less Than {current_year} Year!")
                                    else:
                                        print(f"\nInvalid End Year!")
                                else:
                                    print(f"\nInvalid Start Year!")
                            else:
                                print(f"\nAcademic Year Is Taken!")
                        else:
                            print(fn.not_found("Branch")) 

                    elif choice == 3:
                        print()                                                                              
                        print("===============================")                                             
                        print("/Main/School-Setting/Assign-Default-Academic_year")                                      
                        print("===============================\n") 

                        academic_year = fn.get_academic_year()

                        if academic_year:
                            branch_id, academic_id, academic_year = academic_year 

                            print(f"\nDo You Went To Make {academic_year} Default Academic Year!")
                            options = ["Yes", "No"]
                            print()
                            option = fn.dropdown("Yes/No", options)

                            if option == "Yes":
                                try:
                                    cursor.execute("""UPDATE `academic_year` SET `status` = "not_default"
                                                    WHERE 1""")
                                    db.commit()
                                    
                                    cursor.execute("""UPDATE `academic_year` SET `status` = %s 
                                                      WHERE `id` = %s""", ("default", academic_id))
                                    db.commit()

                                    print(f"\n{academic_year} Now Default Year!")
                                except mysql.connector.Error as error:
                                    print(f"\n{error}")
                            else:
                                print("\nOperation Canceled!")
                                break

                    elif choice == 4:
                        print()                                                  
                        print("===============================")                                                              
                        print("/Main/School-Setting/Edit-Academic_year")
                        print("===============================\n")

                        academic_year = fn.get_academic_year()          

                        if academic_year:                                        
                            branch_id, academic_id, academic_year = academic_year

                            academic_year = pr("Academic Year: ", default=academic_year)

                            if "/" in academic_year:
                                start_year, end_year = academic_year.split("/")
                                start_year = int(start_year)
                                end_year = int(end_year)

                                academic_years = sql.select_by_branch(table="academic_year", branch_id=branch_id)                                                            
                                academic_year_name = []            

                                if type(academic_years) == type([]):
                                    for year in academic_years:
                                        if academic_year != year["academic_year"]:
                                            academic_year_name.append(year["academic_year"])
                                else:
                                    if academic_year != academic_years["academic_year"]:          
                                        academic_year_name.append(academic_years["academic_year"])

                                if academic_year not in academic_year_name:                                           
                                    if start_year < 3000:                                                       
                                        if end_year < 3000:                                                     
                                            if end_year > current_year:                                         
                                                if start_year != end_year:                                      
                                                    if start_year > 1900:                                       
                                                        if start_year < end_year:
                                                            try:                                                                                             
                                                                cursor.execute("""UPDATE `academic_year` SET `academic_year` = %s
                                                                                WHERE `id` = %s""", (academic_year, academic_id))
                                                                db.commit()                                                      
                                                                print(f"\n{academic_year}: Edited Successfully")                 
                                                            except mysql.connector.Error as error:                               
                                                                print(f"\n{error}")
                                                        else:                                                   
                                                            print("\nEnd Year Must Be Greater!")                
                                                    else:                                                       
                                                        print("\nPlease Insert A Year Above 1900")              
                                                else:                                                           
                                                    print("S\ntart And End Year Can't Be Equal!")               
                                            else:                                                               
                                                print(f"\nEnd Year Can't Be Less Than {current_year} Year!")    
                                        else:                                                                   
                                            print(f"\nInvalid End Year!")                                       
                                    else:                                                                       
                                        print(f"\nInvalid Start Year!")                                         
                                else:                                                                           
                                    print(f"\nAcademic Year Is Taken!")                                         
                            else:
                                print("\nInvalid Date! hint: Dont Forgot! /")

                    elif choice == 5:
                        print()                                                  
                        print("===============================")                 
                        print("/Main/School-Setting/Delete-Academic_year")         
                        print("===============================\n")  

                        academic_year = fn.get_academic_year() 

                        if academic_year:                                        
                            branch_id, academic_id, academic_year = academic_year

                            try:
                                cursor.execute("DELETE FROM `academic_year` WHERE `id` = %s", (academic_id,))
                                db.commit()
                                print(f"\n{academic_year}: Deleted Successfully!")
                            except mysql.connector.Error as error:
                                print(f"\n{error}")

                    elif choice == 6:
                        break

                    else:
                        print(fn.invalid())

            elif choice == 2:
                while True:
                    print()                                   
                    print("===============================")  
                    print("/Main/School-Setting/Email-Setting")             
                    print("===============================\n")
                    print("1. Add Email Setting")                 
                    print("2. Edit Email Setting")
                    print("3. Send Test Email")                
                    print("4. Return\n")

                    choice = fn.inputs("choice", "int")

                    if choice == 1:
                        branch = fn.branch_select()

                        if branch:
                            branch_id, branch_name = branch
                            email_settings = sql.select_by_branch(table="email_settings", branch_id= branch_id)

                            if not email_settings:
                                sender_email = pr("Sender Email*: ", placeholder="all message send from this email!")
                                if "@gmail.com" in sender_email:
                                    protocol = fn.dropdown("Protocol*", ["SMTP"])
                                    smtp_host = pr("SMTP HOST: ", default="smtp.gmail.com")
                                    smtp_username = fn.inputs("Your username*", "str")

                                    if "@gmail.com" in smtp_username:
                                        smtp_password = pr("SMTP Password*: ", placeholder="App Pasword From Gmail!")
                                        smtp_port = fn.dropdown("SMTP Port*", ["465"])
                                        smtp_encryption = fn.dropdown("SMTP Encryption*", ["SSL"])
                                        smtp_auth = fn.dropdown("SMTP Authentication*", ["Enable", "Disable"])

                                        try:
                                            cursor.execute("""INSERT INTO `email_settings`(`email`, `protocol`, 
                                                            `smtp_host`, `smtp_user`, `smtp_pass`, `smtp_port`, 
                                                            `smtp_encryption`, `smtp_auth`, `branch_id`) VALUES 
                                                            (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                                            (sender_email, protocol, smtp_host, smtp_username,
                                                            smtp_password, smtp_port, smtp_encryption, smtp_auth, branch_id))
                                            db.commit()
                                            print(f"\nEmail Setting Saved!")
                                        except mysql.connector.Error as error:
                                            print(f"\n{error}")
                                    else:
                                        print("\nInvalid Email!")
                                else:
                                    print("\nInvalid Email!")
                            else:
                                print("\nThere Is email setting for this branch.")
                                print("Try to edit it")

                    elif choice == 2:
                        branch = fn.branch_select() 

                        if branch:                                                                                       
                            branch_id, branch_name = branch 

                            email_settings = sql.select_by_branch(table="email_settings", branch_id= branch_id)
                            if email_settings:
                                sender_email = pr("Sender Email*: ", default=email_settings["email"])   

                                if "@gmail.com" in sender_email:                                                             
                                    protocol = fn.dropdown("Protocol*", ["SMTP"])                                            
                                    smtp_host = pr("SMTP HOST: ", default=email_settings["smtp_host"])                                  
                                    smtp_username = pr("Sender Username*: ", default=email_settings["smtp_user"])                                       
                                    if "@gmail.com" in smtp_username:                                                        
                                        smtp_password = pr("SMTP Password*: ", default=email_settings["smtp_pass"])        
                                        smtp_port = fn.dropdown("SMTP Port*", ["465"])                                       
                                        smtp_encryption = fn.dropdown("SMTP Encryption*", ["SSL"])                           
                                        smtp_auth = fn.dropdown("SMTP Authentication*", ["Enable", "Disable"])               
                                        try:                                                                                 
                                            cursor.execute("""UPDATE `email_settings` SET `email` = %s, `protocol` = %s,
                                                    `smtp_host` = %s, `smtp_user` = %s, `smtp_pass` = %s, `smtp_port` = %s,
                                                    `smtp_encryption` = %s, `smtp_auth` = %s WHERE `branch_id` = %s """, 
                                                    (sender_email, protocol, smtp_host, smtp_username, smtp_password,
                                                    smtp_port, smtp_encryption, smtp_auth, branch_id ))

                                            db.commit()                                                                     
                                            print(f"\nEmail Setting Saved!")                                                 
                                        except mysql.connector.Error as error:                                               
                                            print(f"\n{error}")                                                              
                                    else:                                                                                    
                                        print("\nInvalid Email!")                                                            
                                else:                                                                                        
                                    print("\nInvalid Email!")         
                            else:
                                print(fn.not_found("Email Setting In This Branch!"))
                    
                    elif choice == 3:

                        branch = fn.branch_select()

                        if branch:
                            branch_id, branch_name = branch
                            email_setting = sql.select_by_branch(table="email_settings", branch_id=branch_id)

                            if email_setting:
                                receiver_email = fn.inputs("Receiver Email", "str")
                                if "@gmail.com" in receiver_email:
                                    subject = f"Hi, From {branch_name}"
                                    body = f"Hello, This is a test email sent from the School Management System. \n\nYour email configuration is working correctly, and the SMTP connection has been successfully established. \n\nTest Details: \n\nSystem: School Management System \n\nPurpose: SMTP Configuration Test \n\nStatus: Successful \n\nDate: {datetime.date.today()}. \n\nThank you. \nBest regards. \nSystem Administrator, School Management System."

                                    if subject:
                                        if body:
                                            status = fn.send_emails(branch_id=branch_id, 
                                                        receiver_email=receiver_email, 
                                                        subject=subject, body=body)
                                            if status:
                                                print("\nSend Successfully!")
                                            else:
                                                print("\nNot Send, Something Went Wrong!")
                                        else:
                                            print("\nBody Required!")
                                    else:
                                        print("\nSubject Required!")
                                else:
                                    print("\nInvalid Email!")
                            else:
                                print(fn.not_found("Email Setting In This Branch!"))

                    elif choice == 4:
                        break

                    else:
                        print(fn.invalid())

            elif choice == 3:
                break

            else:
                print(fn.invalid())


