import sqlite3
from flask import Flask

app = Flask(__name__)

@app.route("/")
def dev():
    db = sqlite3.connect("devices.db")
    device = db.execute("SELECT device, temperature, recorded_at FROM readings")
    alerts = db.execute("SELECT device, temperature, recorded_at FROM alerts")
    page = "設備監控系統<br>"
    page += "<h3>【告警清單】</h3>"
    for dev, tem, rec in alerts:
        page += f"{dev},{tem},{rec}<br>"
    page += "<h3>【全部讀數】</h3>"
    for dev, tem, rec in device:
        if tem > 90:
            page += f'<span style="color:red">{dev},{tem},{rec}</span><br>'
        else:
            page += f"{dev},{tem},{rec}<br>"
    return page
app.run()