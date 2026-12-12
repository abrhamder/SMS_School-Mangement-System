from database import *  # database connection and cursor
import sql as sql  # role insert, update, and delete queries
import functions as fn  # shared input, menu, and helper functions
import branch as branch  # branch menu
from prompt_toolkit import prompt as pr  # edit a field with its current value


def Roles():
    while True:                                                                                                    
        print()                                                                                                    
        print("===============================")                                                                   
        print("/Main/Role")                                                                                        
        print("===============================\n")                                                                 
        print("1. View Roles")                                                                                     
        print("2. Add Role")                                                                                       
        print("3. Edit Role")                                                                                      
        print("4. Delete Role")                                                                                    
        print("5. Return\n")     

        choice = fn.inputs("choice", "int")  

        if choice == 1:                                                                                            
            print()                                                                                                
            print("===============================")                                                               
            print("/Main/Role/View Roles")                                                                         
            print("===============================\n") 

            roles = sql.select_all("role")
            headers = ["NO.", "Role Name", "Role Prifix"]
            data = []
            No = 1
            for role in roles:                                                                                     
                data.append([No, role["role_name"], role["prifix"]])
                No += 1
            fn.table_view(title="Roles", datas=data, headers=headers)

        elif choice == 2:                                                                                          
            print()                                                                                                
            print("===============================")                                                               
            print("/Main/Role/Add Role")                                                                           
            print("===============================\n") 

            role_name = fn.inputs("Role Name", "str")                                                              
            role_name = fn.text_corrector(role_name)                                                               
            prifix = fn.inputs("Prifix", "str")                                                                    
            prifix = prifix.strip().lower()     

            roles = sql.select_all("role")

            role_ids = []     

            for role in roles:                                                                                     
                role_ids.append(role["prifix"])   

            if prifix in role_ids:                                                                                 
                print("\nThe role prifix is taken!") 

            else:                                                                                                  
                sql.insert_role(role_name=role_name, prifix=prifix)                 

        elif choice == 3:                                                                                          
            print()                                                                                                
            print("===============================")                                                               
            print("/Main/Role/Edit Role")                                                                          
            print("===============================\n")  

            roles = sql.select_all("role")

            role = {}      

            for ro in roles:                                                                                     
                if ro["id"] != 1 and ro["id"] != 2:                                                                                
                    role[ro["role_name"]] = ro["id"]                                            
            print()        

            if role:
                role_name = fn.dropdown("Role", role)                                                           
                print()

                for ro in roles:                                                                                     
                    if role[role_name] == ro["id"] and role[role_name] != 1:                                                      
                        print("===============================")                                                       
                        print(f"{ro["role_name"]}: is under editing!")                                               
                        print("===============================\n") 

                        roles = pr("Role Name*: ", default=ro["role_name"])                                      
                        prifix = pr("Prifix*: ", default=ro["prifix"])                                               
                        prifix = prifix.strip().lower()

                        sql.update_role(role_name=roles, prifix=prifix, id=role[role_name])
            else:
                print(fn.not_found("Role"))                                                                                                   
                                                                                                                   
        elif choice == 4:                                                                                          
            print()                                                                                                
            print("===============================")                                                               
            print("/Main/Role/Delete Role")                                                                        
            print("===============================\n")                                                             

            roles = sql.select_all("role")

            role = {}

            if roles:                                                                                              
                for ro in roles:
                    if ro["id"] != 1 and ro["id"] != 2:                                                                               
                        role[ro["role_name"]]= ro["id"]                                      
                        
                if role:
                    role_name = fn.dropdown("Role", role)
                                                                
                    if role[role_name] != 1:
                        sql.delete_role(role_name=ro["role_name"], id=role[role_name])                                                           
                    else:                                                                                  
                        print("\nYou can not delete the superadmin!")
                else:
                    print(fn.not_found("Role"))                                                
            else:                                                                                                  
                print("\nThere is no role!")                                                                       
       
        elif choice == 5:                                                                                          
            break                                                                                                  
        
        else:                                                                                                      
            print(fn.invalid())                                                                                    