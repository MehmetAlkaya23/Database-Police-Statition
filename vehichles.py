import sqlite3


class PoliceCars:

    def __init__(self, plate_number="", brand="", model="", year=-1):
        self.plate_number = plate_number
        self.brand = brand
        self.model = model
        self.year = year
        self.connection = sqlite3.connect('police_cars.db')
        self.cursor = self.connection.cursor()

    def load_car(self, plate_number):
        self.cursor.execute("""
        SELECT * FROM police_cars WHERE plate_number = ?
        """, (plate_number,))
        results = self.cursor.fetchone()
        if results:
            self.plate_number = results[0]
            self.brand = results[1]
            self.model = results[2]
            self.year = results[3]

    def insert_car(self):
        self.cursor.execute("""
        INSERT INTO police_cars VALUES (?, ?, ?, ?)
        """, (self.plate_number, self.brand, self.model, self.year))

        self.connection.commit()
        self.connection.close()


car1 = PoliceCars("ABC123", "Ford", "Explorer", 2020)
car1.insert_car()
car2 = PoliceCars("XYZ789", "Dodge", "Charger", 2019)
car2.insert_car()


connection = sqlite3.connect('police_cars.db')
cursor = connection.cursor()
