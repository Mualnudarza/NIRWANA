@echo off
setlocal
set "GRIDCRAFT_DIR=%~dp0..\TOOLS\GRIDCRAFT"

if not exist "%GRIDCRAFT_DIR%\gridcraft.exe" (
    echo [INFO] Biner GridCraft belum terpasang di %GRIDCRAFT_DIR%.
    echo Menjalankan skrip instalasi otomatis...
    python "%~dp0PASANG-GRIDCRAFT.py"
    if errorlevel 1 (
        echo [ERROR] Gagal memasang GridCraft secara otomatis.
        pause
        exit /b 1
    )
)

echo Menjalankan GridCraft Desktop GUI dengan Port Kontrol 7979...
start "" "%GRIDCRAFT_DIR%\gridcraft.exe" --control 7979
