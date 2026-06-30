@echo off
setlocal
cd /d "%~dp0"
echo FC meigi tool is starting for phone access...
echo.
echo Keep this black window open while using the app.
echo.
echo Open this app from your iPhone with:
echo http://YOUR_PC_IP:8509/
echo.
echo To find YOUR_PC_IP, run ipconfig and use the IPv4 Address of your Wi-Fi adapter.
echo Example: http://192.168.1.23:8509/
echo.
"%~dp0..\..\work\fcmeigi-venv\Scripts\python.exe" -m streamlit run app.py --server.port 8509 --server.address 0.0.0.0 --browser.gatherUsageStats false
pause
