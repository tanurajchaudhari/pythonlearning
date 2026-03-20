import sqlite3
conn=sqlite3.connect("ipl_teams.db")
cursorObj=conn.cursor()
cursorObj.execute("select * from player where teamName='RCB'")
playerData=cursorObj.fetchall()
print(type(playerData))
for i in playerData:
    print(i)






































