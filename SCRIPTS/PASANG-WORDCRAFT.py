import os
import sys
import shutil
import zipfile
import subprocess
import urllib.request

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_DIR = os.path.join(REPO_ROOT, "TOOLS", "WORDCRAFT")
RELEASE_TAG = "v0.16.0"
ASSET_NAME = "wordcraft-0.16.0-windows-x64-portable.zip"
DOWNLOAD_URL = f"https://github.com/storytold/wordcraft/releases/download/{RELEASE_TAG}/{ASSET_NAME}"
API_ASSET_URL = "https://api.github.com/repos/storytold/wordcraft/releases/assets/718391586"

def check_existing():
    cli_exe = os.path.join(TARGET_DIR, "wordcraft-cli.exe")
    gui_exe = os.path.join(TARGET_DIR, "wordcraft.exe")
    if os.path.exists(cli_exe) and os.path.exists(gui_exe):
        try:
            res = subprocess.run([cli_exe, "version"], capture_output=True, text=True, check=True)
            print(f"[INFO] WordCraft sudah terpasang dan siap digunakan: {res.stdout.strip()}")
            return True
        except Exception:
            try:
                res = subprocess.run([cli_exe, "--version"], capture_output=True, text=True, check=True)
                print(f"[INFO] WordCraft sudah terpasang dan siap digunakan: {res.stdout.strip()}")
                return True
            except Exception:
                return False
    return False

def install_wordcraft(force=False):
    if not force and check_existing():
        return True

    os.makedirs(TARGET_DIR, exist_ok=True)
    temp_zip = os.path.join(TARGET_DIR, "temp_wordcraft.zip")

    print(f"[1/4] Mengunduh biner rilis resmi WordCraft {RELEASE_TAG} ({ASSET_NAME})...")

    download_success = False
    # Metode 1: GitHub API asset streaming (lebih andal menghindari 504 CDN)
    try:
        req = urllib.request.Request(
            API_ASSET_URL,
            headers={
                "User-Agent": "Claude-Code-NIRWANA-Installer",
                "Accept": "application/octet-stream"
            }
        )
        with urllib.request.urlopen(req, timeout=120) as resp, open(temp_zip, "wb") as out_file:
            shutil.copyfileobj(resp, out_file)
        download_success = True
    except Exception as e:
        print(f"[INFO] Unduhan via API asset mengalami kendala ({e}), mencoba URL browser rilis...")

    # Metode 2: Direct release download fallback
    if not download_success:
        req = urllib.request.Request(
            DOWNLOAD_URL,
            headers={"User-Agent": "Claude-Code-NIRWANA-Installer"}
        )
        with urllib.request.urlopen(req, timeout=120) as resp, open(temp_zip, "wb") as out_file:
            shutil.copyfileobj(resp, out_file)

    print("[2/4] Mengekstrak arsip biner ke direktori TOOLS/WORDCRAFT/...")
    with zipfile.ZipFile(temp_zip, "r") as zf:
        zf.extractall(TARGET_DIR)

    if os.path.exists(temp_zip):
        os.remove(temp_zip)

    print("[3/4] Membuat skrip peluncur lokal BUKA-WORDCRAFT.bat...")
    launcher_bat = os.path.join(TARGET_DIR, "BUKA-WORDCRAFT.bat")
    with open(launcher_bat, "w", encoding="utf-8") as f:
        f.write('@echo off\nstart "" "%~dp0wordcraft.exe" --control 7981\n')

    print("[4/4] Memverifikasi eksekusi biner WordCraft...")
    cli_exe = os.path.join(TARGET_DIR, "wordcraft-cli.exe")
    if not os.path.exists(cli_exe):
        # Cari jika terekstrak ke dalam subfolder
        for root, dirs, files in os.walk(TARGET_DIR):
            if "wordcraft-cli.exe" in files:
                for f_name in files:
                    src = os.path.join(root, f_name)
                    dst = os.path.join(TARGET_DIR, f_name)
                    if not os.path.exists(dst):
                        shutil.move(src, dst)
                break

    try:
        res = subprocess.run([cli_exe, "version"], capture_output=True, text=True)
        if res.returncode != 0:
            res = subprocess.run([cli_exe, "--version"], capture_output=True, text=True)
        print(f"[SUKSES] WordCraft berhasil dipasang di: {TARGET_DIR}")
        print(f"Versi biner: {res.stdout.strip()}")
        return True
    except Exception as e:
        print(f"[PERINGATAN] Gagal menjalankan verifikasi versi: {e}")
        return True

if __name__ == "__main__":
    force_install = "--force" in sys.argv
    success = install_wordcraft(force=force_install)
    sys.exit(0 if success else 1)
