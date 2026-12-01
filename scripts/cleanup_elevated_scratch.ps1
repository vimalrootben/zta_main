#Requires -RunAsAdministrator
<# 
.SYNOPSIS
    Remove SYSTEM-locked scratch/temp directories from the ZTA project root.
    Must be run as Administrator.

.USAGE
    Right-click PowerShell -> "Run as Administrator", then:
    cd "c:\Zero-Trust-Continuous-Authentication-Framework-for-Insider-Threat-Detection-and-Response-main"
    .\scripts\cleanup_elevated_scratch.ps1
#>

$ProjectRoot = $PSScriptRoot | Split-Path -Parent
Set-Location $ProjectRoot

$locked = @(
    ".runtime-test-temp",
    ".t6s",
    ".t7focused",
    ".t7target",
    ".t7target2",
    ".t8focused",
    ".task2-test-temp-20261014",
    ".task2tmp",
    ".task6-baseline-20261015",
    ".task6baseline",
    ".task6focused",
    ".task6pytest",
    ".task6target",
    ".test-artifacts",
    ".test-temp-task5-baseline",
    "rt",
    "rt-full",
    "rt3",
    "rt4",
    "rt5",
    "t6base"
)

$removed = 0
$skipped = 0

foreach ($d in $locked) {
    $path = Join-Path $ProjectRoot $d
    if (Test-Path $path) {
        Write-Host "Claiming ownership of: $d ..." -ForegroundColor Yellow
        takeown /f $path /r /d y | Out-Null
        icacls $path /grant "Administrators:F" /t /c /q | Out-Null
        Remove-Item -LiteralPath $path -Force -Recurse -ErrorAction SilentlyContinue
        if (Test-Path $path) {
            Write-Host "  WARN: Could not fully remove $d" -ForegroundColor Red
            $skipped++
        } else {
            Write-Host "  Removed: $d" -ForegroundColor Green
            $removed++
        }
    } else {
        Write-Host "  Already gone: $d" -ForegroundColor DarkGray
    }
}

Write-Host ""
Write-Host "Done. Removed: $removed  Skipped/failed: $skipped" -ForegroundColor Cyan
