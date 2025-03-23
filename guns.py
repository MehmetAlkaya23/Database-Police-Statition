import sqlite3


class Guns:

    def __init__(self, serial_number="", brand="", model="", caliber=""):
        self.serial_number = serial_number
        self.brand = brand
        self.model = model
        self.caliber = caliber
        self.connection = sqlite3.connect('guns.db')
        self.cursor = self.connection.cursor()

    def load_gun(self, serial_number):
        self.cursor.execute("""
        SELECT * FROM guns WHERE serial_number = ?
        """, (serial_number,))
        results = self.cursor.fetchone()
        if results:
            self.serial_number = results[0]
            self.brand = results[1]
            self.model = results[2]
            self.caliber = results[3]

    def insert_gun(self):
        self.cursor.execute("""
        INSERT INTO guns VALUES (?, ?, ?, ?)
        """, (self.serial_number, self.brand, self.model, self.caliber))

        self.connection.commit()
        self.connection.close()



gun1 = Guns("SN123456", "Glock", "19", "9mm")
gun1.insert_gun()
gun2 = Guns("SN789012", "Colt", "M1911", ".45 ACP")
gun2.insert_gun()
gun3 = Guns(" P320-9X4827B","Sig Sauer"," P320","9mm")
gun3.insert_gun()
gun4 = Guns("GL17-5G8124M","Glock","17 Gen 5","9mm")
gun4.insert_gun()
gun5 = Guns("SWMP9-2023FJ48"," Smith & Wesson","M&P9 M2.0","9mm")
gun5.insert_gun()
gun6 = Guns("B92FS-XF98732","Beretta"," 92FS","9mm")
gun6.insert_gun()
gun7 = Guns(" HKVP9-CH56127","Heckler & Koch","VP9","9mm")
connection = sqlite3.connect('guns.db')
cursor = connection.cursor()
