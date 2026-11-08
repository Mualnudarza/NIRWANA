@echo off
:: =====================================================================
:: SCRIPT PEMASANGAN DIRECTORY JUNCTION CLAUDE BRAIN MUALNURDARZA
:: Menghubungkan direktori C:\Users\DARWANZA\.claude ke E:\WORKSPACE\MUALNURDARZA\.claude
:: Wajib Dijalankan Sebagai: Administrator (Run as Administrator)
:: =====================================================================

setlocal enabledelayedexpansion

set "USER_HOME=C:\Users\DARWANZA"
set "CLAUDE_SOURCE=%USER_HOME%\.claude"
set "CLAUDE_BACKUP=%USER_HOME%\.claude_backup_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%_%TIME:~0,2%%TIME:~3,2%"
set "CLAUDE_BACKUP=%CLAUDE_BACKUP: =0%"
set "BRAIN_TARGET=E:\WORKSPACE\MUALNURDARZA\.claude"

echo [1/4] Memeriksa hak akses Administrator...
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Harap jalankan script ini sebagai Administrator (Klik Kanan -^> Run as Administrator).
    pause
    exit /b 1
)

echo [2/4] Memeriksa target otak di MUALNURDARZA...
if not exist "%BRAIN_TARGET%" (
    echo [ERROR] Target %BRAIN_TARGET% tidak ditemukan!
    pause
    exit /b 1
)

echo [3/4] Menangani folder lama .claude di Drive C...
if exist "%CLAUDE_SOURCE%" (
    :: Periksa apakah sumber sudah berupa junction atau direktori biasa
    fsutil reparsepoint query "%CLAUDE_SOURCE%" >nul 2>&1
    if %errorLevel% equ 0 (
        echo Melepas junction lama pada %CLAUDE_SOURCE%...
        rmdir "%CLAUDE_SOURCE%"
    ) else (
        echo Mengamankan folder fisik lama ke %CLAUDE_BACKUP%...
        move "%CLAUDE_SOURCE%" "%CLAUDE_BACKUP%"
        if %errorLevel% neq 0 (
            echo [ERROR] Gagal memindahkan %CLAUDE_SOURCE%. Pastikan tidak ada aplikasi Claude atau Terminal yang sedang berjalan.
            pause
            exit /b 1
        )
    )
)

echo [4/4] Memasang Directory Junction (C:\Users\DARWANZA\.claude -^> %BRAIN_TARGET%)...
mklink /J "%CLAUDE_SOURCE%" "%BRAIN_TARGET%"

if %errorLevel% equ 0 (
    echo.
    echo =====================================================================
    echo [SUKSES] Junction berhasil dipasang!
    echo Claude CLI dan tools global sekarang membaca dan mengeksekusi langsung
    echo dari: %BRAIN_TARGET%
    echo =====================================================================
) else (
    echo [ERROR] Gagal membuat Junction link.
)

pause
