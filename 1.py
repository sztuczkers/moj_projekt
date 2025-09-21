import sqlite3

# Połączenie z bazą
conn = sqlite3.connect("osoby.db")
conn.row_factory = sqlite3.Row  # pozwala używać r['id'], r['imie'], r['wiek']
cursor = conn.cursor()

# Tworzenie tabeli (jeśli nie istnieje)
cursor.execute("""
CREATE TABLE IF NOT EXISTS osoby (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    imie TEXT,
    wiek INTEGER
)
""")

# Dodanie przykładowych osób
cursor.execute("INSERT INTO osoby (imie, wiek) VALUES (?, ?)", ("Ala", 25))
cursor.execute("INSERT INTO osoby (imie, wiek) VALUES (?, ?)", ("Jan", 30))
conn.commit()


#--------------------------------------------------------------
# Funkcja usuwania osoby
def usun_osobe(id):
    cursor.execute("DELETE FROM osoby WHERE id = ?", (id,))
    conn.commit()
    print(f"Usunięto osobę o ID {id}")


# Funkcja modyfikacji osoby
def modyfikuj_osobe(id, nowe_imie=None, nowy_wiek=None):
    if nowe_imie:
        cursor.execute("UPDATE osoby SET imie = ? WHERE id = ?", (nowe_imie, id))
    if nowy_wiek:
        cursor.execute("UPDATE osoby SET wiek = ? WHERE id = ?", (nowy_wiek, id))
    conn.commit()
    print(f"Zmieniono dane osoby o ID {id}")


#--------------------------------------------------------------
# Wypisanie rekordów
cursor.execute("SELECT * FROM osoby")
rekordy = cursor.fetchall()

print("Osoby w bazie:")
for r in rekordy:
    print(f"ID: {r['id']} | Imię: {r['imie']} | Wiek: {r['wiek']}")

# Przykład działania nowych funkcji
modyfikuj_osobe(1, nowe_imie="Alicja", nowy_wiek=26)
usun_osobe(2)

# Ponowne sprawdzenie bazy
cursor.execute("SELECT * FROM osoby")
rekordy = cursor.fetchall()

print("\nPo zmianach:")
for r in rekordy:
    print(f"ID: {r['id']} | Imię: {r['imie']} | Wiek: {r['wiek']}")

conn.close()