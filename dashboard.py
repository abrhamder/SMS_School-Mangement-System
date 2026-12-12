from database import *  # database connection and cursor
import classs as cl  # person, student, and staff classes
import functions as fn  # shared input, menu, and helper functions
from prompt_toolkit import prompt as pr  # edit a field with its current value
import sql  # branch insert, update, and delete queries

def Dashboard():
    branch = fn.branch_select()

    if branch:
        branch_id , branch_name = branch

        cursor.execute("SELECT COUNT(*) FROM `student` WHERE `branch_id` = %s", (branch_id,))
        count = cursor.fetchone()
        total_student = count["COUNT(*)"]

        cursor.execute("SELECT COUNT(*) FROM `staff` WHERE `branch_id` = %s", (branch_id,))
        count = cursor.fetchone()                                                            
        total_staff = count["COUNT(*)"]

        cursor.execute("SELECT COUNT(*) FROM `class` WHERE `branch_id` = %s", (branch_id,))                                                       
        count = cursor.fetchone()                                                            
        total_class = count["COUNT(*)"] 

        cursor.execute("SELECT COUNT(*) FROM `section` WHERE `branch_id` = %s", (branch_id,))                                                      
        count = cursor.fetchone()                                                            
        total_section = count["COUNT(*)"] 

        cursor.execute("SELECT COUNT(*) FROM `subject` WHERE `branch_id` = %s", (branch_id,))                                                      
        count = cursor.fetchone()                                                            
        total_subject = count["COUNT(*)"]

        cursor.execute("SELECT COUNT(*) FROM `role` WHERE 1")                                                       
        count = cursor.fetchone()                                                            
        total_role = count["COUNT(*)"]       

        headers = ["Total Student", "Total Staff", "Total Class", "Total Section", "Total Subject", "Total Role"]       
        datas = [[total_student, total_staff, total_class, total_section, total_subject, total_role]]
        title = f"{branch_name}- Dashboard"

        fn.table_view(title=title, datas=datas, headers=headers)                                         