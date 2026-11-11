@echo off
:: =====================================================================
:: SCRIPT PEMASANGAN SPLIT RUNTIME & ISOLASI TOTAL CLI (OPSI A)
:: 1. Memasang C:\Users\DARWANZA\.claude -> E:\WORKSPACE\.system-claude\CLI
:: 2. Melepas junction CLI\agents agar agen vault tidak bocor ke proyek lain
:: 3. Melepas junction CLI\skills\* agar 52 skill vault tidak bocor global
:: Catatan: Di dalam MUALNURDARZA, Claude Code memuat .claude\agents &
:: .claude\skills langsung pada cakupan proyek (ADR-006 / Opsi A).
:: Wajib Dijalankan Sebagai: Administrator (Run as Administrator)
:: =====================================================================

setlocal enabledelayedexpansion

set "USER_HOME=C:\Users\DARWANZA"
set "CLAUDE_SOURCE=%USER_HOME%\.claude"
set "CLAUDE_BACKUP=%USER_HOME%\.claude_backup_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%_%TIME:~0,2%%TIME:~3,2%"
set "CLAUDE_BACKUP=%CLAUDE_BACKUP: =0%"
set "RUNTIME_CLI=E:\WORKSPACE\.system-claude\CLI"

echo [1/5] Memeriksa hak akses Administrator...
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Harap jalankan script ini sebagai Administrator (Klik Kanan -^> Run as Administrator).
    pause
    exit /b 1
)

echo [2/5] Memeriksa direktori runtime CLI di Drive E...
if not exist "%RUNTIME_CLI%" mkdir "%RUNTIME_CLI%"
if not exist "%RUNTIME_CLI%\skills" mkdir "%RUNTIME_CLI%\skills"

echo [3/5] Menyelaraskan junction utama C:\Users\DARWANZA\.claude -^> %RUNTIME_CLI%...
if exist "%CLAUDE_SOURCE%" (
    fsutil reparsepoint query "%CLAUDE_SOURCE%" >nul 2>&1
    if !errorLevel! equ 0 (
        rmdir "%CLAUDE_SOURCE%"
    ) else (
        echo Mengamankan folder fisik lama ke %CLAUDE_BACKUP%...
        move "%CLAUDE_SOURCE%" "%CLAUDE_BACKUP%"
        if !errorLevel! neq 0 (
            echo [ERROR] Gagal memindahkan %CLAUDE_SOURCE%. Tutup seluruh aplikasi Claude/terminal terlebih dahulu.
            pause
            exit /b 1
        )
    )
)
mklink /J "%CLAUDE_SOURCE%" "%RUNTIME_CLI%" >nul
if %errorLevel% neq 0 (
    echo [ERROR] Gagal membuat junction utama ke %RUNTIME_CLI%.
    pause
    exit /b 1
)

echo [4/5] Melepas junction global agents (%RUNTIME_CLI%\agents)...
set "AGENTS_DETACHED=0"
if exist "%RUNTIME_CLI%\agents" (
    fsutil reparsepoint query "%RUNTIME_CLI%\agents" >nul 2>&1
    if !errorLevel! equ 0 (
        rmdir "%RUNTIME_CLI%\agents"
        if !errorLevel! equ 0 set "AGENTS_DETACHED=1"
    ) else (
        echo [INFO] %RUNTIME_CLI%\agents bukan junction; dibiarkan utuh.
    )
)

echo [5/5] Melepas seluruh junction skill global di %RUNTIME_CLI%\skills\*...
set /a COUNT_DETACHED=0
for /d %%L in ("%RUNTIME_CLI%\skills\*") do (
    fsutil reparsepoint query "%%L" >nul 2>&1
    if !errorLevel! equ 0 (
        rmdir "%%L"
        if !errorLevel! equ 0 set /a COUNT_DETACHED+=1
    )
)

echo.
echo =====================================================================
echo [SUKSES] Split Runtime Drive E & Isolasi Total Opsi A diterapkan!
echo   Root CLI        : %CLAUDE_SOURCE% -^> %RUNTIME_CLI%
echo   Agents Junction : %AGENTS_DETACHED% junction dilepas
echo   Skills Junction : %COUNT_DETACHED% junction skill dilepas
echo =====================================================================
pause
