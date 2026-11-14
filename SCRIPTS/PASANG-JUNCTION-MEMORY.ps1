[CmdletBinding()]
param(
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$VaultRoot     = "E:\WORKSPACE\MUALNURDARZA"
$TargetMemory  = Join-Path $VaultRoot "SECOND-BRAIN\MEMORY"
$SessionMemDir = Join-Path $env:LOCALAPPDATA "Claude-3p\local-agent-mode-sessions\6da0e2a2\00000000\memory\memory"

Write-Output "=== PASANG DIRECTORY JUNCTION MEMORI CLAUDE KE VAULT ==="
Write-Output "Mode   : $(if ($DryRun) { 'DRY-RUN' } else { 'EKSEKUSI' })"
Write-Output "Sumber : $SessionMemDir"
Write-Output "Target : $TargetMemory"

# 1. Pastikan folder tujuan di vault sudah ada
if (-not (Test-Path -LiteralPath $TargetMemory)) {
    Write-Error "Folder target memori vault tidak ditemukan: $TargetMemory"
    exit 1
}

# 2. Periksa status folder sumber di AppData
if (Test-Path -LiteralPath $SessionMemDir) {
    $item = Get-Item -LiteralPath $SessionMemDir -Force
    if ($item.LinkType -eq "Junction") {
        $currentTarget = $item.Target
        Write-Output "[OK] Direktori sumber sudah berupa Junction: $currentTarget"
        if ($currentTarget -eq $TargetMemory) {
            Write-Output "[OK] Junction sudah mengarah tepat ke vault MUALNURDARZA. Tidak ada tindakan diperlukan."
            exit 0
        } else {
            Write-Output "[INFO] Junction mengarah ke target lain. Melepas junction lama..."
            if ($DryRun) {
                Write-Output "[DRY-RUN] rmdir `"$SessionMemDir`""
            } else {
                cmd /c "rmdir `"$SessionMemDir`""
            }
        }
    } else {
        # Folder biasa: backup dan singkirkan
        $stamp = Get-Date -Format "yyyyMMdd_HHmmss"
        $backupDir = "$($SessionMemDir)_backup_$stamp"
        Write-Output "[INFO] Membackup folder memori lama ke: $backupDir"
        if ($DryRun) {
            Write-Output "[DRY-RUN] Move-Item `"$SessionMemDir`" `"$backupDir`""
        } else {
            Move-Item -LiteralPath $SessionMemDir -Destination $backupDir
            Write-Output "[OK] Backup berhasil dibuat: $backupDir"
        }
    }
}

# 3. Buat NTFS Directory Junction
if ($DryRun) {
    Write-Output "[DRY-RUN] cmd /c mklink /J `"$SessionMemDir`" `"$TargetMemory`""
} else {
    $parentDir = Split-Path -Path $SessionMemDir -Parent
    if (-not (Test-Path -LiteralPath $parentDir)) {
        New-Item -ItemType Directory -Path $parentDir -Force | Out-Null
    }
    cmd /c "mklink /J `"$SessionMemDir`" `"$TargetMemory`""
    if ($LASTEXITCODE -eq 0) {
        Write-Output "[SUKSES] Junction berhasil dibuat!"
        Write-Output "Sekarang seluruh baca/tulis Auto-Memory Claude otomatis tersimpan di vault:"
        Write-Output "$TargetMemory"
    } else {
        Write-Error "Gagal membuat Junction link (Exit code: $LASTEXITCODE)."
    }
}

Write-Output "=== SELESAI ==="
