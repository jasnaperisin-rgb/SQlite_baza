import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Kreiraj prvi jednostruki zapis
c.execute("INSERT INTO klijenti VALUES ('Pero', 'Petrić','pero@gmail.com')")
          
print("Komanda izvršena uspješno...")

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()