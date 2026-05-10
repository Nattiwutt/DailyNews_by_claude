# News-Daily

ส่งสรุปข่าวประจำวันไปยัง Discord โดยใช้ Claude CLI

## โครงสร้างไฟล์

```
News-Daily/
├── news_discord.py       # script หลัก
├── run.bat               # ใช้รันผ่าน Task Scheduler
├── config.json           # ตั้งค่า webhook และ topic (ไม่ถูก commit)
├── config.example.json   # ตัวอย่าง config
├── requirements.txt      # Python dependencies
├── .gitignore
└── logs/
    ├── output.log        # ผลลัพธ์จาก Claude
    └── error.log         # error log
```

## ติดตั้ง

```bash
pip install -r requirements.txt
```

## ตั้งค่า

1. คัดลอก `config.example.json` เป็น `config.json`
2. แก้ไข `config.json`

```json
{
  "discord_webhook": "https://discord.com/api/webhooks/...",
  "topics": ["AI", "crypto", "เทคโนโลยี"]
}
```

## รัน

```bash
python news_discord.py
```

## ตั้งเวลา (Task Scheduler)

- **Program/script:** `E:\Workspace\News-Daily\run.bat`
- **Start in:** `E:\Workspace\News-Daily`

## หมายเหตุ

- `config.json` และ `logs/` ถูก ignore ใน git ไม่ถูก push ขึ้น
- ต้องติดตั้งและ login Claude CLI ก่อนใช้งาน
