import mysql.connector

# Connect to the database
conn = mysql.connector.connect(
    host="localhost",        # your database server
    user="root",    # your MySQL username
    password="qudmah3234",# your MySQL password
    database="digital_health"
)

cursor = conn.cursor()

# Example: Insert a new patient record
sql = "INSERT INTO patients (name, age, weight, symptoms) VALUES (%s, %s, %s, %s)"
values = ("John Doe", 30, 70.5, "cough, fever")

cursor.execute(sql, values)
conn.commit()  # Save changes

print("Patient record inserted successfully!")

# Close connection
cursor.close()
conn.close()
