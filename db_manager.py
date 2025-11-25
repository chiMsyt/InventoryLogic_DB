import sqlite3
import os
import random

# Setup
db_name = "warehouse.db"
if os.path.exists(db_name):
    os.remove(db_name) # Reset for clean demonstration

print("--- 🗄️ InventoryLogic Database System ---")

# 1. DATABASE DESIGN (Relational Structure)
conn = sqlite3.connect(db_name)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Suppliers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        contact_email TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        supplier_id INTEGER,
        stock_quantity INTEGER,
        price REAL,
        FOREIGN KEY (supplier_id) REFERENCES Suppliers(id)
    )
''')

print("Step 1: Relational Schema Built (Products linked to Suppliers).")

# 2. DYNAMIC DATA ENTRY
# Define some base data components
adjectives = ["Ergonomic", "Wireless", "Gaming", "Office", "Portable", "Smart", "Heavy-Duty"]
nouns = ["Mouse", "Keyboard", "Monitor", "Desk Lamp", "Headset", "Charger", "Webcam"]
suppliers = [(1, 'TechGlobal Inc', 'contact@techglobal.com'), 
             (2, 'OfficeDepot', 'sales@officedepot.com'),
             (3, 'LogiSupply', 'supply@logisupply.com')]

cursor.executemany('INSERT INTO Suppliers VALUES (?,?,?)', suppliers)

print("Step 2: Simulating High-Volume Data Entry...")

# Generate 50 random products
products_to_insert = []
for i in range(101, 151):
    name = f"{random.choice(adjectives)} {random.choice(nouns)}"
    
    # Randomly assign valid supplier (1-3) OR invalid supplier (99) to test FK logic
    supplier_id = random.choice([1, 2, 3])
    if random.random() < 0.05: supplier_id = 99 # 5% chance of orphan data
    
    # Randomly assign stock (with chance of negative error)
    stock = random.randint(5, 100)
    if random.random() < 0.08: stock = random.randint(-10, -1) # 8% chance of negative stock
    
    # Randomly assign price (with chance of zero error)
    price = round(random.uniform(10.0, 200.0), 2)
    if random.random() < 0.05: price = 0.00 # 5% chance of free item error

    products_to_insert.append((i, name, supplier_id, stock, price))

# Insert row by row to catch/log errors if strict constraints were on, 
# but here we insert to analyze them with our script later.
cursor.executemany('INSERT INTO Products VALUES (?,?,?,?,?)', products_to_insert)
conn.commit()

# 3. RIGOROUS QUALITY CHECKS
def perform_quality_checks():
    print("\n--- 🛡️ Running System Quality Checks ---")
    issues_found = 0
    
    # Check 1: Negative Stock
    cursor.execute("SELECT name, stock_quantity FROM Products WHERE stock_quantity < 0")
    neg_stock = cursor.fetchall()
    for item in neg_stock:
        print(f"🚩 FLAG: Negative stock detected for '{item[0]}': {item[1]}")
        issues_found += 1

    # Check 2: Pricing Logic
    cursor.execute("SELECT name, price FROM Products WHERE price <= 0")
    free_items = cursor.fetchall()
    for item in free_items:
        print(f"🚩 FLAG: Invalid price detected for '{item[0]}'")
        issues_found += 1

    # Check 3: Orphaned Data (Products with non-existent suppliers)
    cursor.execute("""
        SELECT Products.name, Products.supplier_id 
        FROM Products 
        LEFT JOIN Suppliers ON Products.supplier_id = Suppliers.id 
        WHERE Suppliers.id IS NULL
    """)
    orphans = cursor.fetchall()
    for item in orphans:
        print(f"🚩 FLAG: Orphaned data (Invalid Supplier ID {item[1]}) for '{item[0]}'")
        issues_found += 1
        
    if issues_found == 0:
        print("✅ Data Integrity Verified: No errors found (Perfect Run).")
    else:
        print(f"\n⚠️ Quality Control: Found {issues_found} data anomalies requiring review.")

perform_quality_checks()

conn.close()
print("\n✅ Database operation finalized. 'warehouse.db' created securely.")