@echo off
cd /d "%~dp0"
"C:\Users\natti\AppData\Local\Programs\Python\Python312\python.exe" news_discord.py >> logs\output.log 2>> logs\error.log
