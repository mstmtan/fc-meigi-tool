@echo off
setlocal
cd /d "%~dp0"
echo FC meigi tool is starting...
echo.
echo Keep this black window open while using the app.
echo If the browser does not open automatically, open:
echo http://127.0.0.1:8508/
echo.
start "" "http://127.0.0.1:8508/"
"%~dp0..\..\work\fcmeigi-venv\Scripts\python.exe" -m streamlit run app.py --server.port 8508 --server.address 127.0.0.1 --browser.gatherUsageStats false
pause
