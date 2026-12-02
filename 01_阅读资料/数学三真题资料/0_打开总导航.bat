@echo off
chcp 936 >nul
rem 先确保收藏服务在跑，再打开数学导航（收藏可用）
py -3 "C:\Users\xyh\Desktop\考研\00_导航\ensure_server.py"
if errorlevel 1 goto local
start "" "http://localhost:8765/"
exit /b
:local
start "" "%~dp000_总导航.html"
exit /b
