@echo off
:: =====================================================================
:: SCRIPT PEMASANGAN SPLIT RUNTIME & SELECTIVE JUNCTION MUALNURDARZA
:: 1. Memasang C:\Users\DARWANZA\.claude -> E:\WORKSPACE\.system-claude\CLI
:: 2. Memasang CLI\agents -> E:\WORKSPACE\MUALNURDARZA\.claude\agents
:: 3. Menyinkronkan CLI\skills\<SKILL> -> E:\WORKSPACE\MUALNURDARZA\.claude\skills\<SKILL>
:: Wajib Dijalankan Sebagai: Administrator (Run as Administrator)
:: =====================================================================

setlocal enabledelayedexpansion

set "USER_HOME=C:\Users\DARWANZA"
set "CLAUDE_SOURCE=%USER_HOME%\.claude"
set "CLAUDE_BACKUP=%USER_HOME%\.claude_backup_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%_%TIME:~0,2%%TIME:~3,2%"
set "CLAUDE_BACKUP=%CLAUDE_BACKUP: =0%"
set "RUNTIME_CLI=E:\WORKSPACE\.system-claude\CLI"
set "VAULT_CLAUDE=E:\WORKSPACE\MUALNURDARZA\.claude"
set "VAULT_AGENTS=%VAULT_CLAUDE%\agents"
set "VAULT_SKILLS=%VAULT_CLAUDE%\skills"

echo [1/5] Memeriksa hak akses Administrator...
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Harap jalankan script ini sebagai Administrator (Klik Kanan -^> Run as Administrator).
    pause
    exit /b 1
)

echo [2/5] Memeriksa direktori split runtime dan vault...
if not exist "%VAULT_AGENTS%" (
    echo [ERROR] Target agents %VAULT_AGENTS% tidak ditemukan!
    pause
    exit /b 1
)
if not exist "%VAULT_SKILLS%" (
    echo [ERROR] Target skills %VAULT_SKILLS% tidak ditemukan!
    pause
    exit /b 1
)
if not exist "%RUNTIME_CLI%" mkdir "%RUNTIME_CLI%"
if not exist "%RUNTIME_CLI%\skills" mkdir "%RUNTIME_CLI%\skills"

echo [3/5] Menyelaraskan junction utama C:\Users\DARWANZA\.claude -^> %RUNTIME_CLI%...
set "LINK_MAIN=1"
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
if "%LINK_MAIN%"=="1" (
    mklink /J "%CLAUDE_SOURCE%" "%RUNTIME_CLI%" >nul
    if !errorLevel! neq 0 (
        echo [ERROR] Gagal membuat junction utama ke %RUNTIME_CLI%.
        pause
        exit /b 1
    )
)

echo [4/5] Memasang junction selective agents (%RUNTIME_CLI%\agents -^> %VAULT_AGENTS%)...
if exist "%RUNTIME_CLI%\agents" (
    fsutil reparsepoint query "%RUNTIME_CLI%\agents" >nul 2>&1
    if !errorLevel! equ 0 (
        rmdir "%RUNTIME_CLI%\agents"
    ) else (
        echo [WARN] Folder non-junction ditemukan di %RUNTIME_CLI%\agents; dipindahkan ke agents_backup...
        move "%RUNTIME_CLI%\agents" "%RUNTIME_CLI%\agents_backup_%RANDOM%" >nul
    )
)
mklink /J "%RUNTIME_CLI%\agents" "%VAULT_AGENTS%" >nul

echo [5/5] Menyinkronkan seluruh junction skill dari %VAULT_SKILLS%...
set /a COUNT_LINKED=0
set /a COUNT_PRUNED=0

for /d %%L in ("%RUNTIME_CLI%\skills\*") do (
    if not exist "%VAULT_SKILLS%\%%~nxL" (
        fsutil reparsepoint query "%%L" >nul 2>&1
        if !errorLevel! equ 0 (
            rmdir "%%L"
            set /a COUNT_PRUNED+=1
        )
    )
)

for /d %%D in ("%VAULT_SKILLS%\*") do (
    set "DST=%RUNTIME_CLI%\skills\%%~nxD"
    if exist "!DST!" (
        fsutil reparsepoint query "!DST!" >nul 2>&1
        if !errorLevel! equ 0 rmdir "!DST!"
    )
    if not exist "!DST!" (
        mklink /J "!DST!" "%%~fD" >nul
        if !errorLevel! equ 0 set /a COUNT_LINKED+=1
    )
)

echo.
echo =====================================================================
echo [SUKSES] Split Runtime & Selective Junction terpasang!
echo   Root CLI   : %CLAUDE_SOURCE% -^> %RUNTIME_CLI%
echo   Agents     : %RUNTIME_CLI%\agents -^> %VAULT_AGENTS%
echo   Skills     : %COUNT_LINKED% skill terpasang, %COUNT_PRUNED% junction usang dilepas
echo =====================================================================
pause
