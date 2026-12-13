import sqlite3

db = sqlite3.connect("devices.db")
devtem = db.execute("SELECT device, temperature FROM readings")

for dev, tem in devtem:
    if tem > 90:
        print(dev,tem)