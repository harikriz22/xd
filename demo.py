import sqlite3

conn = sqlite3.connect("demo.db")
# connects to a db [creates a db if db does not exists]
cursor = conn.cursor()


cursor.execute('''
    CREATE TABLE IF NOT EXISTS Tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(20) ,
            des  TEXT
               )
    ''')

conn.close()


def addtasks():
    conn = sqlite3.connect("demo.db")
    cursor = conn.cursor()
    name = input('enter taskname : -')
    des = input("enter task description : - ")
    cursor.execute('''
        INSERT INTO Tasks(name,des)
                   VALUES(?,?)
    ''', (name, des))
    print("TAsk added ✅")
    conn.commit()
    conn.close()

def viewtask():
    conn = sqlite3.connect("demo.db")
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM Tasks
    ''')
    tasks = cursor.fetchall() #retreives list of  data from the last executes querry
    print("TASKS found")
    print("____________________")
    for i in tasks:
        print(f"task {i[0]} - {i[1]}")

def main():
    while True:
        print("welcome to task management ")
        ch = int(input("1.add task\n2.view task\n3.search tasks\n4.update tasks\n5.delete tasks\n6.exit \n: -"))
        if ch == 1:
            addtasks()
        if ch == 2:
            viewtask()
        else:
            print("invalid input")

main()
