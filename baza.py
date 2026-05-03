import sqlite3

#Spojiti na bazu
conn=sqlite3.connect("klijent.db")

#Kreiraj kursor
c=conn.cursor()

#Kreiraj mnogo zapisa
zapisi=[('Mirko', 'Mirić', 'mirko@hotmail.com'), 
        ('Ante', 'Antić', 'ante@yahoo.com'),
        ('Hugo', 'Jurić', 'hugo@hr.hr')]
c.executemany("INSERT INTO klijenti VALUES (?,?,?)", zapisi)
          
print("Komanda izvršena uspješno...")

# Potvrda naredbe
conn.commit()

#Zatvori konekciju
conn.close()