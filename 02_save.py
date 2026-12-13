import sqlite3

db = sqlite3.connect("devices.db")
db.execute(""" 
CREATE TABLE IF NOT EXISTS alerts ( 
    id          INTEGER PRIMARY KEY, 
    device      TEXT, 
    temperature REAL, 
    recorded_at TEXT);""")

date = db.execute("SELECT device, temperature, recorded_at FROM readings")


for dev, tem, rec in date:
    if tem > 90:
        found = db.execute("SELECT device, recorded_at FROM alerts WHERE recorded_at = ? AND device = ?",(rec,dev)).fetchone()
        if found is None:
            db.execute("INSERT INTO alerts(device, temperature, recorded_at) VALUES (?,?,?)",(dev,tem,rec))
db.commit()