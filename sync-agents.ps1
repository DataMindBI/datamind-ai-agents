#Requires -Version 7.0
<#
.SYNOPSIS
    Sync Northwind agent definitions into Claude Code user scope so they become invocable subagents.

.DESCRIPTION
    Copies every agent definition from this repo's .\agents folder into
    $HOME\.claude\agents (Claude Code user-scope subagents, available in all projects).
    The repo remains the source of truth; re-run this after editing any definition.

    Only the 12 agent *definitions* are synced. The shared docs
    (NORTHWIND_CONTEXT.md, INTEGRATION.md, router.md) intentionally stay in the
    repo and are referenced by the agents.

.PARAMETER WhatIf
    Preview what would be copied without writing anything.

.EXAMPLE
    pwsh ./sync-agents.ps1
.EXAMPLE
    pwsh ./sync-agents.ps1 -WhatIf
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param()

$ErrorActionPreference = 'Stop'

$RepoRoot  = $PSScriptRoot
$SourceDir = Join-Path $RepoRoot 'agents'
$TargetDir = Join-Path $HOME '.claude/agents'

# Shared docs that live alongside the definitions but are NOT subagents.
$SharedDocs = @('NORTHWIND_CONTEXT.md', 'INTEGRATION.md', 'router.md')

if (-not (Test-Path $SourceDir)) {
    throw "Source folder not found: $SourceDir"
}

if (-not (Test-Path $TargetDir)) {
    if ($PSCmdlet.ShouldProcess($TargetDir, 'Create user-scope agents directory')) {
        New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    }
}

$defs = Get-ChildItem -Path $SourceDir -Filter '*.md' -File |
    Where-Object { $SharedDocs -notcontains $_.Name }

if ($defs.Count -eq 0) {
    Write-Warning "No agent definitions (*.md) found in $SourceDir"
    return
}

$copied = 0
foreach ($def in $defs) {
    $dest = Join-Path $TargetDir $def.Name
    if ($PSCmdlet.ShouldProcess($dest, "Sync $($def.Name)")) {
        Copy-Item -Path $def.FullName -Destination $dest -Force
        $copied++
    }
}

Write-Host ""
Write-Host "Synced $copied agent definition(s) -> $TargetDir" -ForegroundColor Green
Write-Host "Invoke them in Claude Code, e.g.: 'Use the compliance-auditor to ...'" -ForegroundColor Cyan
