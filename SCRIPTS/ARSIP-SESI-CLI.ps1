[CmdletBinding()]
param(
    [switch]$DryRun,
    [string]$ProjectsRoot = "E:\WORKSPACE\.system-claude\CLI\projects",
    [string]$ArchiveRoot  = "E:\WORKSPACE\.system-claude\CLI\projects-archive"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $ProjectsRoot)) {
    Write-Error "Direktori proyek sesi tidak ditemukan: $ProjectsRoot"
    exit 1
}

$KeepPatterns = @(
    "*MUALNURDARZA*",
    "*WEB-APPS*DANARA*",
    "*WEB-APPS*TERNAKSI*",
    "*WEB-APPS*TAKARA*Laravel*Version*",
    "*WEB-APPS*WABA*"
)

function Get-DecodedProjectCwd {
    param([string]$DirPath)
    $indexPath = Join-Path $DirPath "sessions-index.json"
    if (Test-Path -LiteralPath $indexPath) {
        try {
            $json = Get-Content -LiteralPath $indexPath -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($json.originalPath) { return [string]$json.originalPath }
            if ($json.entries -and $json.entries.Count -gt 0 -and $json.entries[0].projectPath) {
                return [string]$json.entries[0].projectPath
            }
        } catch {
            # Lanjut ke pembacaan .jsonl bila index rusak
        }
    }

    $jsonl = Get-ChildItem -LiteralPath $DirPath -Filter "*.jsonl" -File -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($jsonl) {
        try {
            foreach ($line in (Get-Content -LiteralPath $jsonl.FullName -TotalCount 15 -Encoding UTF8)) {
                if ($line -match '"cwd"\s*:\s*"([^"]+)"') {
                    return ($Matches[1] -replace '\\\\', '\')
                }
            }
        } catch {
            # Abaikan jika terkunci
        }
    }
    return ""
}

function Test-ShouldKeep {
    param([string]$FolderName, [string]$DecodedCwd)
    foreach ($pat in $KeepPatterns) {
        if ($FolderName -like $pat) { return $true }
        if ($DecodedCwd -and ($DecodedCwd -like $pat)) { return $true }
    }
    return $false
}

$Stamp = Get-Date -Format "yyyyMMdd"
$TargetArchiveDir = Join-Path $ArchiveRoot $Stamp

$Dirs = Get-ChildItem -LiteralPath $ProjectsRoot -Directory | Sort-Object Name
$Results = @()
$KeptCount = 0
$ArchivedCount = 0

foreach ($dir in $Dirs) {
    $cwd = Get-DecodedProjectCwd -DirPath $dir.FullName
    $keep = Test-ShouldKeep -FolderName $dir.Name -DecodedCwd $cwd

    if ($keep) {
        $KeptCount++
        $Results += [PSCustomObject]@{
            Action     = "KEEP"
            Folder     = $dir.Name
            DecodedCwd = if ($cwd) { $cwd } else { "(tidak terdeteksi)" }
        }
    } else {
        $ArchivedCount++
        if (-not $DryRun) {
            if (-not (Test-Path -LiteralPath $TargetArchiveDir)) {
                New-Item -ItemType Directory -Path $TargetArchiveDir -Force | Out-Null
            }
            $dest = Join-Path $TargetArchiveDir $dir.Name
            Move-Item -LiteralPath $dir.FullName -Destination $dest
        }
        $Results += [PSCustomObject]@{
            Action     = if ($DryRun) { "WOULD_ARCHIVE" } else { "ARCHIVED" }
            Folder     = $dir.Name
            DecodedCwd = if ($cwd) { $cwd } else { "(tidak terdeteksi)" }
        }
    }
}

Write-Output "=== AUDIT ARSIP SESI CLI LUAR VAULT ==="
Write-Output "Mode     : $(if ($DryRun) { 'DRY-RUN (tidak ada pemindahan)' } else { 'EKSEKUSI NYATA' })"
Write-Output "Sumber   : $ProjectsRoot"
Write-Output "Arsip    : $TargetArchiveDir"
Write-Output "Total    : $($Dirs.Count) folder | Dipertahankan: $KeptCount | Diarsipkan: $ArchivedCount"
Write-Output ""
$Results | Format-Table -AutoSize
