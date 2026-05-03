import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Query database
c.execute(""" UPDATE klijenti SET ime= 'Kruno'
          WHERE prezime='Vitić'
          """)
conn.commit()

c.execute("SELECT * FROM klijenti")

items=c.fetchall()

for item in items:
    print(item)

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()