import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()


# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()