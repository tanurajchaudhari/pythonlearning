#creating tables
import mysql.connector
conn=mysql.connector.connect(host="localhost",user="root",password="",database="ppl_teams")
cursorObj=conn.cursor()
createtable='''
create table Player(
    jerNo integer primary key,
    playerName varchar(20),
    teamname varchar(20),
    gender char(1),
    country  varchar(20)
)'''
cursorObj.execute(createtable)
conn.commit()
conn.close()


















