@echo off
title B.L.A.S.T. TestCase Generator
color 0A

echo.
echo  ============================================================
echo    B.L.A.S.T. LOCAL LLM TESTCASE GENERATOR
echo    Powered by Llama 3.2 via Ollama
echo  ============================================================
echo.

:: Check if Ollama is running
echo  [1/3] Checking Ollama status...
curl -s http://localhost:11434 >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo  [WARNING] Ollama does not appear to be running!
    echo  Please start Ollama first (run: ollama serve in another window)
    echo.
    pause
)

echo  [2/3] Starting the app...
echo.

:: Set the working directory to where this batch file lives
cd /d "%~dp0"

:: Set PYTHONPATH so Python can find our modules
set PYTHONPATH=%~dp0

:: Open browser automatically after a short delay
start "" /B timeout /T 3 /NOBREAK >nul & start "" "http://localhost:8501"

:: Activate venv and launch Streamlit
echo  [3/3] Launching Streamlit on http://localhost:8501
echo.
echo  *** Press Ctrl+C in this window to stop the app ***
echo.
call "%~dp0venv\Scripts\activate.bat" && streamlit run "%~dp0app.py"

echo.
echo  App has stopped. Press any key to exit.
pause >nul
