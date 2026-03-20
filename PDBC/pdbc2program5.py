#delet
import mysql.connector
conn=mysql.connector.connect(host="localhost",user="root",password="",database="ppl_teams")
cursorObj=conn.cursor()
cursorObj.execute("delete from Player where country='AUS'")
conn.commit()
conn.close()

