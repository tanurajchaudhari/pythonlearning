import sqlite3
conn=sqlite3.connect("ipl_teams.db")
cursorObj=conn.cursor()
cursorObj.execute('''delete from Player where gender="F"''')
conn.commit()
conn.close()













