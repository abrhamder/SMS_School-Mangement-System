from database import *  # database connection and cursor


def select_all(table):
    try:
        data = cursor.execute(f"SELECT * FROM {table} WHERE 1")
        data = cursor.fetchall()
        return data
    except mysql.connector.Error as error: 
        print(f"\n{error}")



def insert_role(role_name, prifix):
    try:
        cursor.execute("INSERT INTO `role`(`role_name`, `prifix`) VALUES (%s, %s)",
                        (role_name, prifix))
        db.commit()
        print(f"\n{role_name}: added sussefully!")
    except mysql.connector.Error as error:
        print(f"\n{error}")


def update_role(role_name, prifix, id):
    try:                                                                        
        cursor.execute("UPDATE `role` SET `role_name` = '%s', `prifix` = '%s' WHERE `id` = %s", 
                       (role_name, prifix, id))
        db.commit()           
        print()                       
        print(f"{role_name}: Edited Successfully!")                                                   
    except mysql.connector.Error as error:                                      
        print(f"\n{error}")


def delete_role(role_name, id):
    try:                                                                    
        cursor.execute("DELETE FROM `role` WHERE `id` = %s", (id,))                               
        print(f"\n{role_name}: Deleted Successfully!")                
        db.commit()                                                         
    except mysql.connector.Error as error:                                  
        print(f"\n{error}")                                                 




def insert_branch(branch_name, branch_code, address, status, phone, email):
    try:
        cursor.execute("""
            INSERT INTO `branch`
            (`branch_name`, `branch_code`, `address`, `status`, `phone`, `email`)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (branch_name, branch_code, address, status, phone, email))

        db.commit()
        print("\n===============================")
        print(f"{branch_name}: Created Successfully!")
        print("===============================\n")

    except mysql.connector.Error as error:
        print(f"\n{error}")



def update_branch(branch_name, branch_code, address, phone, email, status, id):
    try:
        cursor.execute("""
            UPDATE `branch` SET
            `branch_name` = %s,
            `branch_code` = %s,
            `address` = %s,
            `phone` = %s,
            `email` = %s,
            `status` = %s
            WHERE `id` = %s
        """, (branch_name, branch_code, address, phone, email, status, id))

        db.commit()
        print(f"\n{branch_name}: Edited Successfully!")

    except mysql.connector.Error as error:
        print(f"\n{error}")



def delete_branch(branch_name, id):
    try:
        cursor.execute("DELETE FROM `branch` WHERE `id` = %s", (id,))
        db.commit()
        print(f"\n{branch_name}: Deleted Successfully!")

    except mysql.connector.Error as error:
        print(f"\n{error}")



def select_by_branch(table, branch_id):
    try:
        cursor.execute(f"SELECT * FROM {table} WHERE `branch_id` = {branch_id}")
        data = cursor.fetchall()
        if len(data) > 1:
            return data
        elif len(data) == 1: 
            return data
        else:
            return data
    except mysql.connector.Error as error:
        print(f"\n{error}")



def insert_subject(subject_name, subject_code, subject_author, branch_id):
    try:
        cursor.execute("""INSERT INTO `subject`(`subject_name`, `subject_code`, `subject_author`, branch_id) 
                          VALUES (%s, %s, %s, %s)""", 
                          (subject_name, subject_code, subject_author, branch_id))

        db.commit()                                   
        print("\n===============================")      
        print(f"{subject_name}: Created Successfully!")
        print("===============================\n")    
    except mysql.connector.Error as error:
        print(f"\n{error}")



def update_subject(subject_name, subject_code, subject_author, id):
    try:                                                                        
        cursor.execute("UPDATE `subject` SET `subject_name`=%s,`subject_code`=%s,`subject_author`=%s WHERE `id` = %s", 
                       (subject_name, subject_code, subject_author, id))
        db.commit()           
        print()                       
        print(f"{subject_name}: Edited Successfully!")                                                   
    except mysql.connector.Error as error:                                      
        print(f"\n{error}")


def delete_subject(subject_name, id):
    try:                                                                        
        cursor.execute("DELETE FROM `subject` WHERE `id` = %s", 
                       (id,))
        db.commit()           
        print()                       
        print(f"{subject_name}: Deleted Successfully!")                                                   
    except mysql.connector.Error as error:                                      
        print(f"\n{error}")


def select_section(class_id):
    try:                                                                        
        cursor.execute(f"SELECT * FROM `section_allocation` WHERE `class_id` = {class_id}")
        section = cursor.fetchall()
        sections ={}

        for sec in section:
            cursor.execute(f"SELECT * FROM `section` WHERE `id` = {sec["section_id"]}")
            sec = cursor.fetchone()
            sections[sec["section_name"]] = sec["id"]

        return sections                                                             
    except mysql.connector.Error as error:                                      
        print(f"\n{error}")                                                     