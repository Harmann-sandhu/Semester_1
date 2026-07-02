"""
Musical Track Database
This application will read an iTunes export file in CSV format and produce a properly
normalized database with this structure:

CREATE TABLE Artist (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Genre (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Album (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id  INTEGER,
    title   TEXT UNIQUE
);

CREATE TABLE Track (
    id  INTEGER NOT NULL PRIMARY KEY 
        AUTOINCREMENT UNIQUE,
    title TEXT  UNIQUE,
    album_id  INTEGER,
    genre_id  INTEGER,
    len INTEGER, rating INTEGER, count INTEGER
);
If you run the program multiple times in testing or with different files, make sure to empty 
out the data before each run.

You can use this code as a starting point for your application: http://www.py4e.com/code3/tracks.zip.
The ZIP file contains the tracks.csv file to be used for this assignment. You can export your own
tracks from iTunes and create a database, but for the database that you turn in for this assignment,
only use the tracks.csv data that is provided. You can adapt the tracks_csv.py application in the
zip file to complete the assignment.

To grade this assignment, the program will run a query like this on your uploaded database
and look for the data it expects to see:

SELECT Track.title, Artist.name, Album.title, Genre.name 
    FROM Track JOIN Genre JOIN Album JOIN Artist 
    ON Track.genre_id = Genre.ID and Track.album_id = Album.id 
        AND Album.artist_id = Artist.id
    ORDER BY Artist.name LIMIT 3
The expected result of the modified query on your database is: (shown here as a simple HTML
table with titles)
Track	Artist	Album	Genre
Chase the Ace	AC/DC	Who Made Who	Rock
D.T.	AC/DC	Who Made Who	Rock
For Those About To Rock (We Salute You)	AC/DC	Who Made Who	Rock

"""

import sqlite3

conn = sqlite3.connect("trackdb.sqlite")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS Artist")
cur.execute("DROP TABLE IF EXISTS Album")
cur.execute("DROP TABLE IF EXISTS Track")
cur.execute("DROP TABLE IF EXISTS Genre")


cur.execute("CREATE TABLE Artist (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE, name TEXT UNIQUE)")
cur.execute("CREATE TABLE Genre (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE, name TEXT UNIQUE)")
cur.execute("CREATE TABLE Album (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE," \
" artist_id INTEGER, title TEXT UNIQUE)")
cur.execute("CREATE TABLE Track (id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE,title TEXT UNIQUE," \
"album_id INTEGER, genre_id INTEGER, len INTEGER, rating INTEGER, count INTEGER)")

file_handle = open("tracks.csv")
for lines in file_handle:
    lines = lines.strip()
    lines_list = lines.split(',')
    if len(lines_list) < 6:
        continue

    track_title = lines_list[0]
    artist_name = lines_list[1]
    album_title = lines_list[2]
    count = lines_list[3]
    rating = lines_list[4]
    length = lines_list[5]
    genre_name = lines_list[6]
    cur.execute("INSERT OR IGNORE INTO Artist (name) VALUES (?) ",(artist_name,))
    cur.execute("INSERT OR IGNORE INTO Genre (name) VALUES (?) ",(genre_name,))

    cur.execute("SELECT id FROM Artist WHERE name = ?",(artist_name,))
    artist_id = cur.fetchone()[0]
    cur.execute("INSERT OR IGNORE INTO Album (title, artist_id) VALUES (?,?)",(album_title, artist_id))
    cur.execute("SELECT id FROM Album WHERE title = ?", (album_title,))
    album_id = cur.fetchone()[0]
    cur.execute("SELECT id FROM Genre WHERE name = ?",(genre_name,))
    genre_id = cur.fetchone()[0]
    cur.execute("INSERT OR REPLACE INTO Track (title, len, rating, count, album_id, genre_id) VALUES (?,?,?,?,?,?)",(
        track_title, length, rating, count, album_id, genre_id
    ))

conn.commit()
conn.close()