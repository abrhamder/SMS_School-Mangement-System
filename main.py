from database import *  # database connection and cursor
import functions as fn  # shared input, menu, and helper functions
import branch as bra  # branch menu
import role as rol  # role menu
import academic as acad  # academic menu
import school_setting as ss  # school settings menu
import staff as sta  # staff menu
import admission as adm # admission menus
import student_detail as std # student detail menus
import id_management as idm # id managemnet
import report as rep
import dashboard as dash
from prompt_toolkit import prompt as pr  # edit a field with its current value

def main():
    if staff["role_name"] == "superadmin":
        while True:
            print("\n===============================")
            print("/Main")                          
            print("===============================")
            print()                                 
            print("1. Dashboard")
            print("2. Branch")
            print("3. Role")
            print("4. Admission")
            print("5. Student Deatil")
            print("6. Staff")
            print("7. Academic")
            print("8. ID Management")
            print("9. School Setting")
            print("10. Reports\n")

            choice = fn.inputs("choice", "int")

            if choice == 1:
                dash.Dashboard()

            elif choice == 2:
                bra.Branch()

            elif choice == 3:
                rol.Roles()

            elif choice == 4:
                adm.Admission()

            elif choice == 5:
                std.Student_Detail()
            
            elif choice == 6:
                sta.Staff()                           

            elif choice == 7:
                acad.Academic(staff) 

            elif choice == 8:
                idm.Id_Management()                           
            
            elif choice == 9:                          
                ss.School_Setting(staff)

            elif choice == 10:
                rep.Reports()

            else:
                print()
                print(fn.invalid())

if db.is_connected:
    print("\n===============================")
    print("Please Login to acess the school!")
    print("===============================\n")

    while True:
        username = fn.inputs("Your username", "str")
        password = fn.inputs("Password", "str")

        query = """SELECT * FROM `staff` WHERE `username` = %s"""
        

        try:
            cursor.execute(query, (username,))
            staff = cursor.fetchone()
        except mysql.connector.Error as error:
            print(f"\n{error}")   
        
        found = False
        if staff:
            if fn.check_password(password, staff["password"]):
                    found = True

                    try:
                        query = "SELECT * FROM `role` WHERE `id` = %s"
                        cursor.execute(query, (staff["role_id"],))          

                        role = cursor.fetchone()
                        staff["role_name"] = role["prifix"]
                    except mysql.connector.Error as error:
                        print(f"\n{error}")                      
                    
                    print()
                    print("===============================")
                    print(f"Name: {staff["first_name"]} {staff["middle_name"]}")
                    print(f"Role: {staff["role_name"]} login sucessfully!")
                    print("===============================")
                    print()
                    main()


        if not found:
            print()
            print("===============================")
            print("username or password incorrect!")
            print("===============================\n")
else:
    print("Please Connect The Database First!")



