import sqlite3



class officers:

    def __init__(self,badge_number= -1,first_name="",last_name="",age=-1):
        self.badge_number= badge_number
        self.first_name= first_name
        self.last_name= last_name
        self.age= age
        self.connection = sqlite3.connect('police.db')
        self.cursor = self.connection.cursor()

    def load_officers(self, badge_number):
        self.cursor.execute("""
        SELECT * FROM officers
        
        """.format(badge_number))
        results = self.cursor.fetchone()
        self.badge_number = badge_number
        self.first_name = results(1)
        self.last_name = results(2)
        self.age = results(3)

    def insert_officers(self):
        self.cursor.execute(""""
        INSERT INTO officers Values 
        ( {},'{}','{}',{})
        
        """.format(self.badge_number,self.first_name,self.last_name,self.age))

        self.connection.commit()
        self.connection.close()


p1 = officers(1,'TAHA','IMHAMED',20)
p1.insert_officers()
p2 = officers(7,'DENIZ','HAVARE',21)
p2.insert_officers()


connection = sqlite3.connect('police.db')
cursor = connection.cursor()


