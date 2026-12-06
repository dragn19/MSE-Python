import sqlite3
conn = sqlite3.connect("yoobee.db")
cursor = conn.cursor()
command = ""

def list_strip(modif_list):
    return [_.strip() for _ in modif_list.split(',')]

while command.lower() != "e":
    command = input("Would you like to add (A), update (U), delete (D) or check a student's info (C)? You can also end this with E. ")
    if command.lower() == "a":
        add_new = input("Input the student's info in the format of student_name, address, age, student_id: \n")
        add_new = list_strip(add_new)
        cursor.execute("INSERT INTO users (name, address, age, student_id) VALUES (?, ?, ?, ?)", (add_new[0], add_new[1], add_new[2], add_new[3]))
        print(f"The entry {add_new[0]}, {add_new[1]}, {add_new[2]}, {add_new[3]} has been added into the database.")
    elif command.lower() == "u":
        update_id = int(input("Insert the student's ID: "))
        cursor.execute("SELECT 1 FROM users WHERE student_id = ?", (update_id,))
        if cursor.fetchone() is not None:
            print("ID found.")
            update = input("Input the student's new address and age in the format of address, age: ")
            update = list_strip(update)
            cursor.execute("UPDATE users SET address = ? WHERE student_id = ?", (update[0], update_id))
            cursor.execute("UPDATE users SET age = ? WHERE student_id = ?", (update[1], update_id))
            print("Student data has been updated!")
        else:
            print("ID does not exist.")
    elif command.lower() == "d":
        delete_id = int(input("Insert the student's ID: "))
        cursor.execute("SELECT 1 FROM users WHERE student_id = ?", (delete_id,))
        if cursor.fetchone() is not None:
            delete_check = input(f"Are you sure you want to delete all records of student ID {delete_id} (Y or N)? ")
            if delete_check.lower() == "y":
                cursor.execute("DELETE FROM users WHERE student_id = ?", (delete_id,))
                print("Student record has been deleted.")
            elif delete_check.lower() == "n":
                pass
            else:
                print("Unknown command, please try again.")
        else:
            print("ID does not exist.")
    elif command.lower() == "c":
        student_name = input("Insert student name: ").capitalize()
        cursor.execute("SELECT * FROM users WHERE name = ?", (student_name,))
        row = cursor.fetchone()
        if row:
            print(row)
        else:
            print("No student with that name found.")
    elif command.lower() == "e":
        break
    else:
        print("Unknown command, please try again.")

conn.commit()
conn.close()