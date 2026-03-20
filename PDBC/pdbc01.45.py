 #Creating table in sqlite
'''
import sqlite3

conn=sqlite3.connect("ipl_teams.db")
cursorObj=conn.cursor()
creatTable='''
#create table Player(jerNo integer primary key,
#    playerName varchar(20),
#    teamName varchar(15),
#    gender char(1),
#    country varchar(20)
#  )'''

#cursorObj.execute(creatTable)
#conn.close()
'''
#insert into table Player

import sqlite3
conn=sqlite3.connect("ipl_teams.db")
cursorObj=conn.cursor()
player1='''insert into player values(18,"Virat","RCB","M","IND")'''
player2='''insert into player values(7,"MS","CSK","M","IND")'''
player3='''insert into player values(45,"Rohit","MI","M","IND")'''
player4='''insert into player values(9,"Smriti","RCB","F","IND")'''
player5='''insert into player values(5,"jenny","MI","F","IND")'''

cursorObj.execute(player1)
cursorObj.execute(player2)
cursorObj.execute(player3)
cursorObj.execute(player4)
cursorObj.execute(player5)

conn.commit()
conn.close()





























