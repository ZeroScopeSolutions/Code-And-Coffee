import sqlite3

# Connects to the database file
shop = sqlite3.connect("coffee_shop.db")
employees = sqlite3.connect("employees.db")
machines = sqlite3.connect("machines.db")

cur = shop.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS menu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)

''')

cur.execute('''CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    salary REAL NOT NULL
)

'''
    )

(''' CREATE TABLE IF NOT EXISTS machines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    model TEXT NOT NULL,
    purchase_date DATE NOT NULL
    '''
)

machines = shop.cursor()






# Sample data for employees in the coffee shop
employees = [

    ("John Doe", "Barista", 30000.0),
    ("Jane Smith", "Manager", 50000.0),
    ("Mike Johnson", "Barista", 32000.0),
    ("Emily Davis", "Cashier", 28000.0),
    ("David Wilson", "Barista", 31000.0),
    ("Sarah Brown", "Manager", 52000.0),
    ("Chris Lee", "Barista", 33000.0),
    ("Jessica Taylor", "Cashier", 29000.0),
    ("Daniel Anderson", "Barista", 34000.0),
    ("Olivia Martinez", "Manager", 54000.0)


]


# Items in coffee shop menu with their prices
items = [
    ("Espresso", 2.5),
    ("Cappuccino", 3.0),
    ("Latte", 3.5),
    ("Mocha", 4.0),
    ("Americano", 2.0),
    ("Macchiato", 3.0),
    ("Creamer", 0.5),
    ("Vanilla Syrup", 0.5),
    ("Caramel Syrup", 0.5),
    ("Hazelnut Syrup", 0.5)
    
]

cur.executemany("INSERT INTO menu (name, price) VALUES (?, ?)", items)


shop.commit()

cur.execute("SELECT * FROM menu")
for row in cur.fetchall():
    print(row)

cur.executemany("INSERT INTO employees (name, position, salary) VALUES (?, ?, ?)", employees)
for row in cur.execute("SELECT * FROM employees"):
    print(row)

# Close the database connection
shop.close()


