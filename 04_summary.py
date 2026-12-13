import sqlite3
import json
from urllib.request import urlopen


db = sqlite3.connect("devices.db")
date = db.execute("SELECT device, temperature, recorded_at FROM alerts")
pm = "一律只使用繁體中文回答，不准編造資料，找不到資料來源或是沒有任何資訊直接回不知道，把告警訊息摘要成一段30字內的話\n"

for dev, tem, rec in date:
    pm += f"{dev},{tem},{rec}\n"
print(pm)


data = {"model": "qwen3:8b", "prompt": pm, "stream": False, "think": False}
reply = urlopen("http://localhost:11434/api/generate", json.dumps(data).encode("utf-8"))
answer = json.loads(reply.read())["response"]

print(answer)

