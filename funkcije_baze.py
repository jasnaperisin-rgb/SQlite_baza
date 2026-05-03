import sqlite3

def prikaz_sve():
    conn.commit()
    conn.close()
def dodaj_jedan(ime,prezime,email):
    
    c=conn.cursor()
    c.execute("INSERT INTO klijenti VALUES (?,?,?)",(ime,prezime,email))
    print("Komanda izvršena uspješno...")
    conn.commit()
    conn.close()
def obrisi(id):
    conn=sqlite3.connect("klijent.db")

    c=conn.cursor()

    c.execute("INSERT INTO klijent VALUES (?)",id)
    print(f"Zapis pod brojem {id}. uspješno obrisan.")

    conn.commit()
    conn.close()