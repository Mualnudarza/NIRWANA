[CmdletBinding()]
param(
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$VaultRoot       = "E:\WORKSPACE\MUALNURDARZA"
$HooksDir        = Join-Path $VaultRoot ".claude\hooks"
$VaultSkillsDir  = Join-Path $VaultRoot ".claude\skills"
$StagingSkills   = Join-Path $VaultRoot "DELIVERABLES\TEMPORARY\STAGING-CLAUDE\skills"
$DupPluginsDir   = Join-Path $VaultSkillsDir "FRONTEND-SLIDES\plugins"
$VaultSettings   = Join-Path $VaultRoot ".claude\settings.json"
$ParentSettings  = "E:\WORKSPACE\.claude\settings.local.json"
$SrcHook         = Join-Path $VaultRoot "SCRIPTS\VAULT-ISOLATION-HOOK.py"
$SrcTest         = Join-Path $VaultRoot "SCRIPTS\TEST-VAULT-ISOLATION.py"
$DstHook         = Join-Path $HooksDir "VAULT-ISOLATION-HOOK.py"
$DstTest         = Join-Path $HooksDir "TEST-VAULT-ISOLATION.py"

$SettingsJson = @'
{
  "env": {
    "ENABLE_TOOL_SEARCH": "true"
  },
  "claudeMdExcludes": [
    "E:/WORKSPACE/CLAUDE.md",
    "E:\\WORKSPACE\\CLAUDE.md",
    "**/WORKSPACE/CLAUDE.md"
  ],
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python -c \"import os,sys,runpy; sys.argv=[sys.argv[0],'prompt']; runpy.run_path(os.path.join(os.environ.get('CLAUDE_PROJECT_DIR') or r'E:\\WORKSPACE\\MUALNURDARZA','.claude','hooks','VAULT-ISOLATION-HOOK.py'),run_name='__main__')\""
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "^(Read|Grep|Glob|Edit|Write|NotebookEdit|Bash|mcp__workspace__bash)$",
        "hooks": [
          {
            "type": "command",
            "command": "python -c \"import os,sys,runpy; sys.argv=[sys.argv[0],'guard']; runpy.run_path(os.path.join(os.environ.get('CLAUDE_PROJECT_DIR') or r'E:\\WORKSPACE\\MUALNURDARZA','.claude','hooks','VAULT-ISOLATION-HOOK.py'),run_name='__main__')\""
          }
        ]
      }
    ]
  }
}
'@

$CleanParentSettings = @'
{
  "permissions": {
    "allow": []
  },
  "enabledMcpjsonServers": []
}
'@

Write-Output "=== INSTALASI ISOLASI VAULT-ONLY MUALNURDARZA ==="
Write-Output "Mode: $(if ($DryRun) { 'DRY-RUN' } else { 'EKSEKUSI' })"

if ($DryRun) {
    Write-Output "[DRY-RUN] Copy $SrcHook -> $DstHook"
    Write-Output "[DRY-RUN] Copy $SrcTest -> $DstTest"
    Write-Output "[DRY-RUN] Write $VaultSettings"
    Write-Output "[DRY-RUN] Clean $ParentSettings"
    if (Test-Path -LiteralPath $StagingSkills) {
        Get-ChildItem -LiteralPath $StagingSkills -Directory | ForEach-Object {
            Write-Output "[DRY-RUN] Deploy staged skill $($_.Name) -> $(Join-Path $VaultSkillsDir $_.Name)"
        }
    }
    if (Test-Path -LiteralPath $DupPluginsDir) {
        Write-Output "[DRY-RUN] Remove duplicate subtree $DupPluginsDir"
    }
    exit 0
}

if (-not (Test-Path -LiteralPath $HooksDir)) {
    New-Item -ItemType Directory -Path $HooksDir -Force | Out-Null
}
$StateDir = Join-Path $HooksDir ".state"
if (-not (Test-Path -LiteralPath $StateDir)) {
    New-Item -ItemType Directory -Path $StateDir -Force | Out-Null
}

Copy-Item -LiteralPath $SrcHook -Destination $DstHook -Force
Copy-Item -LiteralPath $SrcTest -Destination $DstTest -Force
[System.IO.File]::WriteAllText($VaultSettings, $SettingsJson.Trim() + "`n", [System.Text.UTF8Encoding]::new($false))

$ParentDir = Split-Path -Parent $ParentSettings
if (-not (Test-Path -LiteralPath $ParentDir)) {
    New-Item -ItemType Directory -Path $ParentDir -Force | Out-Null
}
[System.IO.File]::WriteAllText($ParentSettings, $CleanParentSettings.Trim() + "`n", [System.Text.UTF8Encoding]::new($false))

if (Test-Path -LiteralPath $StagingSkills) {
    $StagedFolders = Get-ChildItem -LiteralPath $StagingSkills -Directory
    foreach ($Folder in $StagedFolders) {
        $DstSkillDir = Join-Path $VaultSkillsDir $Folder.Name
        Get-ChildItem -LiteralPath $Folder.FullName -File -Recurse | ForEach-Object {
            $RelPath = $_.FullName.Substring($Folder.FullName.Length).TrimStart('\')
            $TargetFile = Join-Path $DstSkillDir $RelPath
            $TargetParent = Split-Path -Parent $TargetFile
            if (-not (Test-Path -LiteralPath $TargetParent)) {
                New-Item -ItemType Directory -Path $TargetParent -Force | Out-Null
            }
            Copy-Item -LiteralPath $_.FullName -Destination $TargetFile -Force
        }
    }
    Write-Output "[OK] $($StagedFolders.Count) modul skill terstaging diterapkan ke $VaultSkillsDir"
}

if (Test-Path -LiteralPath $DupPluginsDir) {
    Remove-Item -LiteralPath $DupPluginsDir -Recurse -Force
    Write-Output "[OK] Subdirektori duplikat dihapus: $DupPluginsDir"
}

Write-Output "[OK] Hook dan settings.json terpasang di $VaultRoot\.claude"
Write-Output "[OK] Menjalankan verifikasi unit test hook..."
& python $DstTest
