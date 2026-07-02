"""
To get credit for this assignment, perform the instructions below and enter the code you get here:
 
(Hint: starts with XYZZY41616)
Instructions
This application will read roster data in JSON format, parse the file, and then produce
an SQLite database that contains a User, Course, and Member table and populate the
tables from the data file.

You can base your solution on this code: http://www.py4e.com/code3/roster/roster.py -
this code is incomplete as you need to modify the program to store the role column in the 
Member table to complete the assignment.

Each student gets their own file for the assignment. Download this file:


Dowload your roster.json data
And save it as roster_data.json. Move the downloaded file into the same folder as your
roster.py program.
Once you have made the necessary changes to the program and it has been run successfully
reading the above JSON data, run the following SQL command:

SELECT User.name,Course.title, Member.role FROM 
    User JOIN Member JOIN Course 
    ON User.id = Member.user_id AND Member.course_id = Course.id
    ORDER BY User.name DESC, Course.title DESC, Member.role DESC LIMIT 2;
The output should look as follows:
Zubayr|si206|0
Zakk|si310|0
Once that query gives the correct data, run this query:
SELECT 'XYZZY' || hex(User.name || Course.title || Member.role ) AS X FROM 
    User JOIN Member JOIN Course 
    ON User.id = Member.user_id AND Member.course_id = Course.id
    ORDER BY X LIMIT 1;
You should get one row with a string that looks like XYZZY53656C696E613333.

"""
import json
import sqlite3

conn = sqlite3.connect("rosterdb.sqlite")
cur = conn.cursor()
file_handle = open("roster_data.json").read()
parsed_data = json.loads(file_handle)

cur.execute("DROP TABLE IF EXISTS User")
cur.execute("DROP TABLE IF EXISTS Course")
cur.execute("DROP TABLE IF EXISTS Member")

cur.execute("CREATE TABLE User (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE, name TEXT UNIQUE)")
cur.execute("CREATE TABLE Course (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE, title TEXT UNIQUE)")
cur.execute("CREATE TABLE Member (user_id INTEGER, course_id INTEGER, role INTEGER, PRIMARY KEY (user_id," \
" course_id))")

for data in parsed_data:
    name = data[0]
    course = data[1]
    role = data[2]

    cur.execute("INSERT OR IGNORE INTO User (name) VALUES (?)",(name,))
    cur.execute("SELECT id FROM User WHERE name = ?",(name,))
    user_id = cur.fetchone()[0]
    cur.execute("INSERT OR IGNORE INTO Course (title) VALUES (?)",(course,))
    cur.execute("SELECT id FROM Course where title = ?",(course,))
    course_id = cur.fetchone()[0]
    cur.execute("INSERT OR REPLACE INTO Member (user_id, course_id, role) VALUES (?,?,?)",(
        user_id, course_id,role))
conn.commit()
conn.close()