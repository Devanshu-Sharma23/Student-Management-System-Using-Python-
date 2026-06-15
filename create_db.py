import sqlite3

def create_db():
    # Changed to 'rms.db' (lowercase) to match your main application code
    con = sqlite3.connect('rms.db')
    cur = con.cursor()
    
    # 1. Create the course table
    cur.execute("CREATE TABLE IF NOT EXISTS course(cid INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, duration TEXT, charges TEXT, description TEXT)")
    con.commit()
    
    # 2. Create the missing student table right here!
    cur.execute("""CREATE TABLE IF NOT EXISTS student(
                    roll INTEGER PRIMARY KEY, 
                    name TEXT, 
                    email TEXT, 
                    gender TEXT, 
                    dob TEXT, 
                    contact TEXT, 
                    admission TEXT, 
                    course TEXT, 
                    state TEXT, 
                    city TEXT, 
                    pin TEXT, 
                    address TEXT)""")
    con.commit()
    con.close()
    print("Database initialized: 'course' and 'student' tables are ready!")

create_db()