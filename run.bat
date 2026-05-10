@echo off
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
"C:\Users\natti\AppData\Local\Programs\Python\Python312\python.exe" -X utf8 news_discord.py >> logs\output.log 2>> logs\error.log
