[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = "Continue"

$VaultRoot     = "E:\WORKSPACE\MUALNURDARZA"
$TargetMemory  = Join-Path $VaultRoot "SECOND-BRAIN\MEMORY"
$SessionMemDir = Join-Path $env:LOCALAPPDATA "Claude-3p\local-agent-mode-sessions\6da0e2a2\00000000\memory\memory"
$ParentDir     = Split-Path -Path $SessionMemDir -Parent

Write-Output "=== STATUS DIAGNOSTIK DIRECTORY JUNCTION MEMORY ==="
Write-Output "Lokasi Host   : $SessionMemDir"
Write-Output "Target Vault  : $TargetMemory"
Write-Output ""

# 1. Periksa keberadaan folder host
if (Test-Path -LiteralPath $SessionMemDir) {
    $item = Get-Item -LiteralPath $SessionMemDir -Force
    Write-Output "[OK] Direktori ada di host."
    Write-Output "Tipe Link     : $($item.LinkType)"
    Write-Output "Target Link   : $($item.Target)"

    if ($item.LinkType -eq "Junction") {
        if ($item.Target -eq $TargetMemory -or $item.Target -eq "$TargetMemory\") {
            Write-Output "[STATUS] DIRECTORY JUNCTION AKTIF DAN MENGARAH TEPAT KE VAULT!"
        } else {
            Write-Output "[PERINGATAN] Junction aktif tetapi mengarah ke target berbeda: $($item.Target)"
        }
    } else {
        Write-Output "[PERINGATAN] Folder ada tetapi BUKAN Junction (folder fisik biasa)."
    }

    # Uji keterbacaan file melalui junction
    $testFile = Join-Path $SessionMemDir "MEMORY.md"
    if (Test-Path -LiteralPath $testFile) {
        $count = (Get-Content -LiteralPath $testFile | Measure-Object).Count
        Write-Output "[OK] File MEMORY.md terbaca melalui link ($count baris)."
    } else {
        Write-Output "[PERINGATAN] File MEMORY.md tidak ditemukan di dalam link."
    }
} else {
    Write-Output "[GAGAL] Folder $SessionMemDir TIDAK DITEMUKAN!"
    Write-Output "Kemungkinan eksekusi mklink sebelumnya gagal atau path terputus."
}

# 2. Cek backup
Write-Output ""
Write-Output "--- DAFTAR BACKUP DI HOST ---"
$backups = @(Get-ChildItem -LiteralPath $ParentDir -Directory -Filter "memory_backup_*" -ErrorAction SilentlyContinue)
if ($backups.Count -gt 0) {
    foreach ($b in $backups) {
        Write-Output "- $($b.FullName)"
    }
} else {
    Write-Output "Tidak ada folder backup."
}

Write-Output "===================================================="
