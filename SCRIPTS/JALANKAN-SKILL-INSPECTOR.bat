@echo off
:: =====================================================================
:: LAUNCHER SKILL-INSPECTOR -- Gerbang Mutu Keamanan Skill Vault
:: Menjalankan NVIDIA SkillSpector dari venv lokal Drive E:
:: Penggunaan: JALANKAN-SKILL-INSPECTOR.bat <path-atau-url-skill>
:: =====================================================================
setlocal enabledelayedexpansion

set "SKILLSPECTOR=E:\WORKSPACE\MUALNURDARZA\TOOLS\SKILL-SPECTOR\.venv\bin\skillspector"
set "REPORT_DIR=E:\WORKSPACE\MUALNURDARZA\SECOND-BRAIN\LOGS"

if "%~1"=="" (
    echo [ERROR] Target skill tidak diberikan.
    echo Penggunaan: %~nx0 ^<path-skill-atau-url^>
    pause
    exit /b 1
)

set "TARGET=%~1"
for /f "tokens=2 delims==" %%A in ('wmic os get localdatetime /value') do set "DT=%%A"
set "TIMESTAMP=%DT:~0,8%-%DT:~8,6%"
set "REPORT_FILE=%REPORT_DIR%\SKILL-SCAN-%TIMESTAMP%.json"

echo [SKILL-INSPECTOR] Memindai: %TARGET%
echo [SKILL-INSPECTOR] Laporan: %REPORT_FILE%
echo.

"%SKILLSPECTOR%" scan "%TARGET%" --no-llm --format json --output "%REPORT_FILE%"

if %errorLevel% equ 0 (
    echo.
    echo [SUKSES] Pemindaian selesai. Laporan tersimpan di:
    echo %REPORT_FILE%
) else if %errorLevel% equ 1 (
    echo.
    echo [PERINGATAN] Pemindaian selesai dengan skor risiko tinggi ^(>50^). Tinjau laporan:
    echo %REPORT_FILE%
) else (
    echo.
    echo [ERROR] Pemindaian gagal dengan kode keluar: %errorLevel%
)

pause
