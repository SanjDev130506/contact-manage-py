import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="contact_db"
)

cursor = db.cursor()

# Create table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts(
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255),
        phone VARCHAR(20)
    )
""")

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    cursor.execute("INSERT INTO contacts(name, phone) VALUES(%s, %s)", (name, phone))
    db.commit()
    print("Contact added.\n")

def update_contact():
    name = input("Enter name to update: ")
    new_phone = input("Enter new phone: ")
    cursor.execute("UPDATE contacts SET phone=%s WHERE name=%s", (new_phone, name))
    db.commit()
    print("Phone number updated.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    cursor.execute("DELETE FROM contacts WHERE name=%s", (name,))
    db.commit()
    print("Contact deleted.\n")

def search_contact():
    name = input("Enter name to search: ")
    cursor.execute("SELECT * FROM contacts WHERE name=%s", (name,))
    result = cursor.fetchall()
    if result:
        for r in result:
            print("Name:", r[1], "| Phone:", r[2])
    else:
        print("No contact found.")
    print()

def show_all():
    cursor.execute("SELECT * FROM contacts")
    records = cursor.fetchall()
    if not records:
        print("No contacts stored yet.\n")
        return
    for r in records:
        print("Name:", r[1], "| Phone:", r[2])
    print()

while True:
    print("""
1. Add Contact
2. Update Phone Number
3. Delete Contact
4. Search by Name
5. Show All Contacts
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        update_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        search_contact()
    elif choice == "5":
        show_all()
    elif choice == "6":
        print("Goodbye.")
        break
    else:
        print("Invalid choice.\n")
