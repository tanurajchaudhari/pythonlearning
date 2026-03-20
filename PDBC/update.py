import sqlite3
conn=sqlite3.connect("ipl_teams.db")
cursorObj=conn.cursor()

cursorObj.execute('''update Player set playerName="Viratt kohli" where jerNo=18''')
conn.commit()
conn.close()









































