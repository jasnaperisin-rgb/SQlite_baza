import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Query database
c.execute("SELECT * FROM klijenti WHERE prezime LIKE 'Pe%'")
c.execute("SELECT * FROM KLIJENTI WHERE email LIKE '%gmail.com'")
items=c.fetchall()

for item in items:
    print(item)

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()