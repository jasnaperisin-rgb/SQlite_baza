import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Kreiraj tablicu
c.execute("""CREATE TABLE klijenti(
          ime DATATYPE,
          prezime DATATYPE,
          email DATATYPE
          )""")
#c.execute ("CREATE TABLE klijenti(ime DATATYPE, prezime DATATYPE, email DATATYPE)")

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()