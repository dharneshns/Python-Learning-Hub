import mysql.connector

#mydb = mysql.connector.connect(host = "localhost", user = "Dharnesh", passwd = "dnsr_1234567890", database = "GTPL")

con=mysql.connector.connect(
    host='localhost',
    user="Dharnesh",
    password="dnsr_1234567890",
    database="gtpl"
    
    )

my_cursor=con.cursor() #It will give a access or a cursor to database

my_cursor.execute('show databases')

print("Connection is Open")

for i in my_cursor:
    print(i)