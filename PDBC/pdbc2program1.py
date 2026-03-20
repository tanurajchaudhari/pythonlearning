#creating database in python
import  mysql.connector
conn=mysql.connector.connect(host="localhost",user="root",password="")
cursorObj=conn.cursor()
createDatabase="create database if not exists ppl_teams "
cursorObj.execute(createDatabase)
print("Database Created ")
conn.close()




































