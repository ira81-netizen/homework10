
# import sqlite3

# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# print(connection)
# print(cur)
# connection.close()

# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute('CREATE TABLE Animals (ID, Назва, Тип)')
# connection.commit()
# connection.close()
# --------------------------------------------------------------------------------------
# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute("INSERT INTO Animals (ID, Назва, Тип) VALUES ('1', 'Лев', 'Ссавець')")
# connection.commit()
# connection.close()

# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute("INSERT INTO Animals (ID, Назва, Тип) VALUES ('2', 'Крокодил', 'Плазун')")
# connection.commit()
# connection.close()

# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute("INSERT INTO Animals (ID, Назва, Тип) VALUES ('3', 'Орел', 'Птах')")
# connection.commit()
# connection.close()

# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute("INSERT INTO Animals (ID, Назва, Тип) VALUES ('4', 'Морська черепаха', 'Плазун')")
# connection.commit()
# connection.close()

# import sqlite3
# connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
# cur = connection.cursor()
# cur.execute("INSERT INTO Animals (ID, Назва, Тип) VALUES ('5', 'Мавпа', 'Ссавець')")
# connection.commit()
# connection.close()
#--------------------------------------------------------------------------------------------

import sqlite3
connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
cur = connection.cursor()
cur.execute("UPDATE Animals SET Назва = 'Сокіл' WHERE rowid = 3")
connection.commit()
connection.close()

import sqlite3
connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
cur = connection.cursor()
cur.execute("SELECT * FROM Animals WHERE Тип='Ссавець'")
connection.commit()
res = cur.fetchall()
print(res)
connection.close()


import sqlite3
connection = sqlite3.connect('AnimalKingdom.sl3', timeout=5)
cur = connection.cursor()
cur.execute("SELECT rowid, Назва, Тип FROM Animals")
connection.commit()
res = cur.fetchall()
print(res)
connection.close()