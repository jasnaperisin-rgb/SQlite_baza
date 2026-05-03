import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Brisanje tablice
c.execute("DROP TABLE klijenti")
# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()