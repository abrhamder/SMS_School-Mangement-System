import mysql.connector  # connect to the MySQL database

try:
    db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "database"
    )
    cursor = db.cursor(dictionary=True)
    
except mysql.connector.Error as error:
    print(f"\n{error}")