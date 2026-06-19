import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vivek@2004",
    database="smart_pm_db"
)

cursor = db.cursor()

print("Database Connected Successfully")
SECRET_KEY = "Vivek@123SmartPM"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60