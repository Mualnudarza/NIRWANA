"""
Skrip Otomasi Pemasangan Biner Portabel GridCraft (Windows x64)
Repositori: storytold/gridcraft
Lisensi: Apache 2.0 / MIT

Prinsip NIRWANA (ADR-003):
Biner eksekutabel (.exe) tidak disimpan di repositori Git, melainkan
diunduh dan dipasang secara lokal sesuai kebutuhan mesin runtime.
"""

import os
import sys
import json
import shutil
import zipfile
import subprocess
import urllib.request

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_DIR = os.path.join(REPO_ROOT, "TOOLS", "GRIDCRAFT")
RELEASE_TAG = "v0.17.0"
ASSET_NAME = "gridcraft-x86_64-pc-windows-msvc.zip"
DOWNLOAD_URL = f"https://github.com/storytold/gridcraft/releases/download/{RELEASE_TAG}/{ASSET_NAME}"

def check_existing():
    cli_exe = os.path.join(TARGET_DIR, "gridcraft-cli.exe")
    gui_exe = os.path.join(TARGET_DIR, "gridcraft.exe")
    if os.path.exists(cli_exe) and os.path.exists(gui_exe):
        try:
            res = subprocess.run([cli_exe, "version"], capture_output=True, text=True, check=True)
            print(f"[INFO] GridCraft sudah terpasang dan siap digunakan: {res.stdout.strip()}")
            return True
        except Exception:
            return False
    return False

def install_gridcraft(force=False):
    if not force and check_existing():
        return True

    os.makedirs(TARGET_DIR, exist_ok=True)
    temp_zip = os.path.join(TARGET_DIR, "temp_gridcraft.zip")

    print(f"[1/4] Mengunduh biner rilis resmi {RELEASE_TAG} dari GitHub...")
    print(f"      URL: {DOWNLOAD_URL}")
    req = urllib.request.Request(
        DOWNLOAD_URL,
        headers={"User-Agent": "Claude-Code-NIRWANA-Installer"}
    )
    with urllib.request.urlopen(req) as resp, open(temp_zip, "wb") as out_file:
        shutil.copyfileobj(resp, out_file)
    print(f"      Unduhan selesai: {os.path.getsize(temp_zip):,} bytes")

    print("[2/4] Mengekstrak arsip ke direktori TOOLS/GRIDCRAFT/...")
    with zipfile.ZipFile(temp_zip, "r") as zf:
        zf.extractall(TARGET_DIR)

    if os.path.exists(temp_zip):
        os.remove(temp_zip)

    print("[3/4] Membuat skrip peluncur lokal BUKA-GRIDCRAFT.bat...")
    launcher_bat = os.path.join(TARGET_DIR, "BUKA-GRIDCRAFT.bat")
    with open(launcher_bat, "w", encoding="utf-8") as f:
        f.write('@echo off\n')
        f.write('echo Menjalankan GridCraft Desktop GUI dengan Port Kontrol 7979...\n')
        f.write('start "" "%~dp0gridcraft.exe" --control 7979\n')

    print("[4/4] Memverifikasi eksekusi biner...")
    cli_exe = os.path.join(TARGET_DIR, "gridcraft-cli.exe")
    res = subprocess.run([cli_exe, "version"], capture_output=True, text=True)
    print(f"      Status: {res.stdout.strip()}")
    print(f"[SUKSES] GridCraft berhasil dipasang di: {TARGET_DIR}")
    return True

if __name__ == "__main__":
    force_install = "--force" in sys.argv
    success = install_gridcraft(force=force_install)
    sys.exit(0 if success else 1)
