import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Redosljed

c.execute("SELECT rowid, * FROM klijenti ORDER BY rowid DESC")
#c.execute("SELSCT rowid, * FROM klijenti ORDER BY rowid ASC ")
c.execute("SELECT rowid, * FROM klijenti ORDER BY ime")

#AND/OR
c.execute("SELECT rowid, * FROM klijenti WHERE prezime LIKE 'Mir' OR rowid=1")

items=c.fetchall()

for item in items:
    print(item)

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()