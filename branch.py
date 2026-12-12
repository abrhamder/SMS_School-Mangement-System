from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import sql  # branch insert, update, and delete queries


def Branch():
    while True:                                                                                                                                                        
            print()                                                                                                                                                    
            print("===============================")                                                                                                                   
            print("/Main/Branch")                                                                                                                                      
            print("===============================\n")                                                                                                                 
            print("1. View Branchs")                                                                                                                                   
            print("2. Add Branch")                                                                                                                                     
            print("3. Edit Branch")                                                                                                                                    
            print("4. Delete Branch")                                                                                                                                  
            print("5. Return\n")                                                                                                                                       
            choice = fn.inputs("choice", "int")

            if choice == 1:                                                                                                                                            
                print()                                                                                                                                                
                print("===============================")                                                                                                               
                print("/Main/Branch/View Branchs")                                                                                                                     
                print("===============================\n")                                                                                                             

                branchs = sql.select_all("branch")                                                                                                                               
                                                                                                                                                                       
                if branchs:
                    headers = ["No.", "Branch Name", "Branch Code", "Address", "Phone", "Email", "Status"]
                    data = []
                    No = 1                                                                                                                                           
                    for branch in branchs:                                                                                                                             
                        data.append([No, branch["branch_name"], branch["branch_code"], 
                                     branch["address"], 
                                     branch["phone"] if branch["phone"] else "NG", 
                                     branch["email"] if branch["email"] else "NG", 
                                     branch["status"]])
                        No += 1                                                                                   
                    print()

                    fn.table_view(title="Branchs", datas=data, headers=headers)                                                                                                                                     
                else:                                                                                                                                                  
                    print(f"\n{fn.not_found("Branch")}")                                                                                                               
           
            elif choice == 2:                                                                                                                                          
                print()                                                                                                                                                
                print("===============================")                                                                                                               
                print("/Main/Branch/Add Branchs")                                                                                                                      
                print("===============================\n")                                                                                                             
                branch_name = fn.inputs("Branch Name*", "str")                                                                                                         
                branch_name = fn.text_corrector(branch_name)                                                                                                           
                branch_code = fn.inputs("Branch Code*", "str")                                                                                                         
                address = fn.inputs("Branch Address*", "str")                                                                                                          
                address = fn.text_corrector(address)                                                                                                                   
                phone = fn.inputs("Branch Phone", "str")                                                                                                               
                email = fn.inputs("Branch Email", "str")                                                                                                               
                email = email.strip()                                                                                                                                  
                status = fn.inputs("Branch Status(active, inactive)*", "str")                                                                                          
                status = status.strip().lower()                                                                                                                        
                print()                  

                branchs = sql.select_all("branch")
                branch_names = []
                branch_codes = []

                for bra in branchs:
                    branch_names.append(bra["branch_name"]) 
                    branch_codes.append(bra["branch_code"])     

                if branch_name:
                    if branch_code:
                        if address:
                            if branch_name not in branch_names:
                                if branch_code not in branch_codes:                                                                                                                                                       
                                    if "@" in email or not email:                                                                                                                          
                                        if status not in ("active", "inactive"):                                                                                                           
                                            print("===============================")                                                                                                       
                                            print("Status must be either active or inactive!")                                                                                             
                                            print("===============================\n")                                                                                                     
                                        else:
                                            sql.insert_branch(branch_name=branch_name, branch_code=branch_code,
                                                              address=address, status=status, phone=phone, email=email)
                                    else:                                              
                                        print("===============================")       
                                        print("Invalid Email (email must contain '@')")
                                        print("===============================\n")     
            
                                else:
                                    print("\nBranch code taken!")
                            else:
                                print("\nBranch name taken!")     
                        else:
                            print("Address Field Required!")
                    else:
                        print("Branch Code Field Required!") 
                else:
                    print("Branch Name Field Required!")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
            
            elif choice == 3:                                                                                                                                          
                print()                                                                                                                                                
                print("===============================")                                                                                                               
                print("/Main/Branch/Edit Branchs")                                                                                                                     
                print("===============================\n")    

                branchs = sql.select_all("branch")

                branch = {}
                if branchs:                                                                                                                                            
                    for bra in branchs:                                                                                                                             
                        branch[bra["branch_name"]] = bra["id"]                                                                                     
                        print()                                                                                                                                            
                    branch_name = fn.dropdown("Branch", branch)   
                    for bra in branchs:
                        if branch[branch_name] == bra["id"]:                                                                                                                  
                            print()                                                                                                                                    
                            print("===============================")                                                                                                   
                            print(f"{bra["branch_name"]}: under editing!")                                                                                          
                            print("===============================\n")                                                                                                                                                                                                    

                            branch_name = pr("Branch Name*: ", default=bra["branch_name"])                                                                          
                            branch_name = fn.text_corrector(branch_name)                                                                                               
                            branch_code = pr("Branch Code*: ", default=bra["branch_code"])                                                                          
                            address = pr("Branch Address*: ", default=bra["address"])                                                                               
                            address = fn.text_corrector(address)                                                                                                       
                            phone = pr("Branch Phone: ", default=bra["phone"] or "")                                                                                
                            email = pr("Branch Email: ", default=bra["email"] or "")                                                                                
                            email = email.strip()                                                                                                                      
                            status = pr("Branch Status (active, inactive)*: ", default=bra["status"])                                                               
                            status = status.strip().lower()  

                            if not email or "@" in email:                                                                                                                           
                                if status not in ("active", "inactive"):                                                                                               
                                    print("===============================")                                                                                           
                                    print("Status must be either active or inactive!")                                                                                 
                                    print("===============================\n")                                                                                         
                                else:
                                    sql.update_branch(branch_name=branch_name, branch_code=branch_code,
                                                        address=address, status=status, phone=phone, email=email, id=bra["id"])                                                                                                           

                            else:                                                                                                                                      
                                print("\n===============================")                                                                                               
                                print("Invalid Email (email must contain '@')")                                                                                        
                                print("===============================\n")

                            break                                                                                        
                else:                                                                                                                                                  
                    print(f"\n{fn.not_found("Branch")}")                                                                                                               
           
            elif choice == 4:                                                                                                                                          
                print()                                                                                                                                                
                print("===============================")                                                                                                               
                print("/Main/Branch/Delete Branchs")                                                                                                                   
                print("===============================\n")                                                                                                             

                branchs = sql.select_all("branch")

                branch = {}    

                if branchs:                                                                                                                                            
                    for bra in branchs:                                                                                                                             
                        branch[bra["branch_name"]] = bra["id"]                                                                                   
                    print()    
                    branch_name = fn.dropdown("Branch", branch) 

                    sql.delete_branch(branch_name=branch_name, id=branch[branch_name])
                else:                                                                                                                                                  
                    print(fn.not_found("Branch"))    

            elif choice == 5:                                                                                                                                          
                break         

            else:                                                                                                                                                      
                print()                                                                                                                                                
                print(fn.invalid())                                                                                                                                    