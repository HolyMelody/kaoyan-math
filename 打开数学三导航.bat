@echo off
chcp 936 >nul
title 数学三 · 资料总导航
cd /d "%~dp0"

set "PY="
where py >nul 2>&1
if not errorlevel 1 set "PY=py -3"
if not defined PY (
  where python >nul 2>&1
  if not errorlevel 1 set "PY=python"
)

if not defined PY goto :static

echo.
echo  ==================================================
echo    数学三 · 资料总导航
echo.
echo    正在启动本地服务，随后浏览器会自动打开导航。
echo    收藏同步功能依赖这个服务，请保持本窗口打开。
echo    关闭本窗口 = 停止服务（网页里的收藏将无法保存）。
echo  ==================================================
echo.

rem --- 先关掉上一次残留的服务进程 ---
for /f "tokens=5" %%P in ('netstat -ano ^| findstr ":8765" ^| findstr "LISTENING"') do taskkill /F /PID %%P >nul 2>&1

%PY% "04_工程与脚本\_work\fav_server.py"
echo.
echo  服务已停止。按任意键关闭窗口。
pause >nul
exit /b

:static
echo.
echo  未检测到 Python 3，改为直接打开静态导航页。
echo  （此时收藏同步不可用；装好 Python 3 后再双击本文件即可恢复。）
echo.
start "" "%~dp000_总导航.html"
timeout /t 3 >nul
exit /b
