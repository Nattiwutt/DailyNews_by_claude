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

รูปแบบการสรุปแต่ละข่าว:
- แต่ละ topic ไม่เกิน 5 ข่าว
- แต่ละข่าวให้เขียนสรุปอย่างน้อย 5-8 ประโยค ครอบคลุม: เกิดอะไรขึ้น, ที่ไหน, ใครเกี่ยวข้อง, สาเหตุ, ผลกระทบที่คาดการณ์
- ใส่ตัวเลขและข้อมูลเชิงลึกให้มากที่สุด
- ใส่ลิงก์แหล่งที่มาท้ายทุกข่าว
- สรุปเป็นภาษาไทย
- คั่นแต่ละข่าวด้วยเส้น ---"""

def split_message(text: str, limit: int = 1900) -> list[str]:
    chunks = []
    while len(text) > limit:
        split_at = text.rfind("\n", 0, limit)
        if split_at == -1:
            split_at = limit
        chunks.append(text[:split_at])
        text = text[split_at:].lstrip("\n")
    if text:
        chunks.append(text)
    return chunks

log("เริ่มดึงข่าว...")
result = subprocess.run(
    [r"C:\Users\natti\AppData\Roaming\npm\claude.cmd", "-p", prompt],
    capture_output=True, text=True,
    cwd=str(Path(__file__).parent)
)

if result.returncode != 0:
    log(f"ERROR: {result.stderr.strip()}")
else:
    log("ส่งไปยัง Discord...")
    chunks = split_message(result.stdout)
    for i, chunk in enumerate(chunks, 1):
        requests.post(DISCORD_WEBHOOK, json={"content": chunk})
        log(f"ส่ง part {i}/{len(chunks)}")
    log("เสร็จสิ้น")
