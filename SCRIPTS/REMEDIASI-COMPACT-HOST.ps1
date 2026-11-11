[CmdletBinding()]
param(
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$VaultRoot       = "E:\WORKSPACE\MUALNURDARZA"
$McpJsonPath     = Join-Path $VaultRoot ".mcp.json"
$LocalSettings   = Join-Path $VaultRoot ".claude\settings.local.json"
$IsolasiScript   = Join-Path $VaultRoot "SCRIPTS\PASANG-ISOLASI-VAULT.ps1"
$RuntimeCli      = "E:\WORKSPACE\.system-claude\CLI"
$NpxCacheRoot    = "E:\WORKSPACE\.system-claude\CACHE\npm\_npx"
$Utf8NoBom       = [System.Text.UTF8Encoding]::new($false)

Write-Output "=== EKSEKUSI HOST REMEDIASI COMPACT & KEBOCORAN KONTEKS ==="
Write-Output "Mode: $(if ($DryRun) { 'DRY-RUN' } else { 'EKSEKUSI' })"

# 1. Bersihkan .mcp.json: hapus rea + tulis ulang UTF-8 tanpa BOM
if (Test-Path -LiteralPath $McpJsonPath) {
    $rawMcp = [System.IO.File]::ReadAllText($McpJsonPath, [System.Text.Encoding]::UTF8)
    $mcpObj = $rawMcp | ConvertFrom-Json
    $hasRea = $null -ne $mcpObj.mcpServers.PSObject.Properties["rea"]
    if ($hasRea) {
        $mcpObj.mcpServers.PSObject.Properties.Remove("rea")
    }
    $newMcpJson = ($mcpObj | ConvertTo-Json -Depth 10) + "`n"
    if ($DryRun) {
        Write-Output "[DRY-RUN] Update $McpJsonPath (hapus rea=$hasRea, tulis UTF-8 tanpa BOM)"
    } else {
        [System.IO.File]::WriteAllText($McpJsonPath, $newMcpJson, $Utf8NoBom)
        Write-Output "[OK] $McpJsonPath diperbarui (UTF-8 tanpa BOM, bebas rea)"
    }
}

# 2. Bersihkan .claude\settings.local.json: hapus rea dari enabledMcpjsonServers
if (Test-Path -LiteralPath $LocalSettings) {
    $rawLocal = [System.IO.File]::ReadAllText($LocalSettings, [System.Text.Encoding]::UTF8)
    $localObj = $rawLocal | ConvertFrom-Json
    if ($null -ne $localObj.PSObject.Properties["enabledMcpjsonServers"]) {
        $list = New-Object 'System.Collections.Generic.List[string]'
        foreach ($srv in @($localObj.enabledMcpjsonServers)) {
            if ($srv -and $srv -ne "rea") {
                [void]$list.Add([string]$srv)
            }
        }
        $localObj.enabledMcpjsonServers = $list
    }
    $newLocalJson = ($localObj | ConvertTo-Json -Depth 10) + "`n"
    if ($DryRun) {
        Write-Output "[DRY-RUN] Update $LocalSettings (enabledMcpjsonServers tanpa rea)"
    } else {
        [System.IO.File]::WriteAllText($LocalSettings, $newLocalJson, $Utf8NoBom)
        Write-Output "[OK] $LocalSettings diperbarui (enabledMcpjsonServers bebas rea)"
    }
}

# 3. Terapkan PASANG-ISOLASI-VAULT.ps1 (settings.json + ENABLE_TOOL_SEARCH=true + hooks)
if (Test-Path -LiteralPath $IsolasiScript) {
    if ($DryRun) {
        & $IsolasiScript -DryRun
    } else {
        & $IsolasiScript
    }
}

# 4. Lepas seluruh junction global CLI\agents dan CLI\skills\* (Opsi A)
$cliAgents = Join-Path $RuntimeCli "agents"
if (Test-Path -LiteralPath $cliAgents) {
    $item = Get-Item -LiteralPath $cliAgents -Force
    if ($item.LinkType -eq "Junction") {
        if ($DryRun) {
            Write-Output "[DRY-RUN] Lepas junction $cliAgents"
        } else {
            cmd /c "rmdir `"$cliAgents`""
            Write-Output "[OK] Junction dilepas: $cliAgents"
        }
    }
}

$cliSkillsDir = Join-Path $RuntimeCli "skills"
$detachedCount = 0
if (Test-Path -LiteralPath $cliSkillsDir) {
    Get-ChildItem -LiteralPath $cliSkillsDir -Directory -Force | ForEach-Object {
        if ($_.LinkType -eq "Junction") {
            if ($DryRun) {
                Write-Output "[DRY-RUN] Lepas junction $($_.FullName)"
            } else {
                cmd /c "rmdir `"$($_.FullName)`""
                $detachedCount++
            }
        }
    }
    if (-not $DryRun) {
        Write-Output "[OK] $detachedCount junction skill global dilepas dari $cliSkillsDir"
    }
}

# 5. Bersihkan cache _npx milik rea-agents
if (Test-Path -LiteralPath $NpxCacheRoot) {
    Get-ChildItem -LiteralPath $NpxCacheRoot -Directory | ForEach-Object {
        $pkgPath = Join-Path $_.FullName "package.json"
        if (Test-Path -LiteralPath $pkgPath) {
            $pkgText = Get-Content -LiteralPath $pkgPath -Raw
            if ($pkgText -match '"rea-agents"') {
                if ($DryRun) {
                    Write-Output "[DRY-RUN] Hapus cache rea-agents: $($_.FullName)"
                } else {
                    Remove-Item -LiteralPath $_.FullName -Recurse -Force
                    Write-Output "[OK] Cache rea-agents dihapus: $($_.FullName)"
                }
            }
        }
    }
}

# 6. Audit konfigurasi model CLI (settings.json) & ukuran CLAUDE.md
$cliSettingsPath = Join-Path $RuntimeCli "settings.json"
if (Test-Path -LiteralPath $cliSettingsPath) {
    try {
        $cliObj = [System.IO.File]::ReadAllText($cliSettingsPath, [System.Text.Encoding]::UTF8) | ConvertFrom-Json
        $cliModel = if ($null -ne $cliObj.PSObject.Properties["model"]) { [string]$cliObj.model } else { "(default/auto)" }
        Write-Output "[INFO] Model CLI aktif (CLI\settings.json): $cliModel"
        if ($cliModel -ne "(default/auto)" -and $cliModel -notmatch "\[1m\]") {
            Write-Output "[WARN] Model CLI tertambat di non-1M ($cliModel); gunakan '/model' di CLI jika perlu jendela 1M."
        }
    } catch {
        Write-Output "[WARN] Gagal membaca $cliSettingsPath : $_"
    }
} else {
    Write-Output "[INFO] CLI\settings.json belum ada (model memakai pilihan sesi/default CLI)."
}

$claudeMdPath = Join-Path $VaultRoot "CLAUDE.md"
if (Test-Path -LiteralPath $claudeMdPath) {
    $claudeBytes = (Get-Item -LiteralPath $claudeMdPath).Length
    Write-Output "[INFO] Ukuran CLAUDE.md vault: $claudeBytes B (target <= 8500 B)"
}

if (-not $DryRun) {
    $syncScript = Join-Path $VaultRoot "SCRIPTS\SINKRONISASI-VAULT-HARIAN.py"
    if ((Test-Path -LiteralPath $syncScript) -and (Get-Command python -ErrorAction SilentlyContinue)) {
        Write-Output "[OK] Menjalankan pemeriksaan guardrail vault (--dry-run)..."
        & python $syncScript --dry-run
    }
}

Write-Output "=== SELESAI ==="
Write-Output "Langkah verifikasi di CLI: jalankan '/mcp' dan '/context' pada MUALNURDARZA dan proyek non-vault."
