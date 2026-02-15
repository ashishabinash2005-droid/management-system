import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="ashu",
  database="hospital"
  )

mycursor = mydb.cursor()

mycursor.execute("CREATE TABLE patients (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), age INT, gender VARCHAR(10), condition VARCHAR(255))")

def add_patient(name, age, gender, condition):
    sql = "INSERT INTO patients (name, age, gender, condition) VALUES (%s, %s, %s, %s)"
    val = (name, age, gender, condition)
    mycursor.execute(sql, val)
    mydb.commit()
    print("Patient added successfully")

def view_patients():
    mycursor.execute("SELECT * FROM patients")
    result = mycursor.fetchall()
    for row in result:
        print(row)

def search_patient(name):
    sql = "SELECT * FROM patients WHERE name = %s"
    val = (name,)
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    for row in result:
        print(row)

def delete_patient(id):
    sql = "DELETE FROM patients WHERE id = %s"
    val = (id,)
    mycursor.execute(sql, val)
    mydb.commit()
    print("Patient deleted successfully")
    
print("HOSPITAL MANAGEMENT SYSTEM")
print("1.Admin Login")
print("2.Docter Login")
inpsave = int(input("Choose Your Option"))
if inpsave == 1:
  print("1.Add Patient")
  print("2.View Patient")
  print("3.Search Patient")
  print("4.Delete Patient")
  adminp=int(input("Enter Your Option"))
  if adminp==1:
    name=input("Enter Patient's Name")
    age=input("Enter Patient's Age")
    gender=input("Enter Patient's Gender")
    condition=input("Patient's Diagnosed Condition")
    add_patient(name, age, gender, condition)
    
  elif adminp==2:
    view_patients()
     
  elif adminp==3:
    name=input("Enter Patient's Name")
    search_patient(name)
   
  elif adminp ==4:
    id=input("Enter Patient's ID")
    delete_patient(id)
     
if inpsave==2:
  print("View Patients")
  view_patients()
     
     