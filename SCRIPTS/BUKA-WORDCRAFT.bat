@echo off
setlocal
set "WORDCRAFT_DIR=%~dp0..\TOOLS\WORDCRAFT"

if not exist "%WORDCRAFT_DIR%\wordcraft.exe" (
    echo [INFO] Biner WordCraft belum terpasang di %WORDCRAFT_DIR%.
    echo Menjalankan skrip instalasi otomatis...
    python "%~dp0PASANG-WORDCRAFT.py"
    if errorlevel 1 (
        echo [ERROR] Gagal memasang WordCraft secara otomatis.
        pause
        exit /b 1
    )
)

echo Menjalankan WordCraft Desktop GUI dengan Port Kontrol 7981...
start "" "%WORDCRAFT_DIR%\wordcraft.exe" --control 7981
