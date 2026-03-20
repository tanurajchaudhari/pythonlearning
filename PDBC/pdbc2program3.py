#inserting data
import mysql.connector
conn=mysql.connector.connect(host="localhost",user="root",password="",database="ppl_teams")
cursorObj=conn.cursor()
player1="insert into Player values(18,'virat','RCB','M','IND')"
player2="insert into Player values(20,'harman','MI','F','IND')"
player3="insert into Player values(35,'warner','DC','M','AUS')"
cursorObj.execute(player1)
cursorObj.execute(player2)
cursorObj.execute(player3)
conn.commit()
conn.close()






























