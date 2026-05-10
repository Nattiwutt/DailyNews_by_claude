import subprocess
import requests

DISCORD_WEBHOOK = "YOUR_DISCORD_WEBHOOK_URL"
TOPICS = ["สงคราม US-Iran", "ราคาน้ำมัน"]

prompt = f"""ค้นหาและสรุปข่าวสำคัญวันนี้เกี่ยวกับ: {', '.join(TOPICS)}
- สรุปเป็นภาษาไทย
- แต่ละ topic ไม่เกิน 10 ข่าว
- ใส่ลิงก์แหล่งที่มาด้วย"""

result = subprocess.run(
    ["claude", "-p", prompt],
    capture_output=True, text=True
)

requests.post(DISCORD_WEBHOOK, json={"content": result.stdout})
