import subprocess
import requests
import json
from datetime import datetime
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config.json"

def load_config() -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)

def log(msg: str):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}", flush=True)

config = load_config()
DISCORD_WEBHOOK = config["discord_webhook"]
TOPICS = config["topics"]

prompt = f"""ค้นหาและสรุปข่าวสำคัญวันนี้เกี่ยวกับ: {', '.join(TOPICS)}
- สรุปเป็นภาษาไทย
- แต่ละ topic ไม่เกิน 10 ข่าว
- ใส่ลิงก์แหล่งที่มาด้วย"""

log("เริ่มดึงข่าว...")
result = subprocess.run(
    [r"C:\Users\natti\AppData\Roaming\npm\claude.cmd", "-p", prompt],
    capture_output=True, text=True
)

if result.returncode != 0:
    log(f"ERROR: {result.stderr.strip()}")
else:
    log("ส่งไปยัง Discord...")
    requests.post(DISCORD_WEBHOOK, json={"content": result.stdout})
    log("เสร็จสิ้น")
