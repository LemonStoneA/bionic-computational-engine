# Python Sandbox Environment Setup Script
# Bionic Agent - Learning System v3.10 + KVE v1.0
#
# Ten skrypt przygotowuje środowisko sandboxa Pythona do użycia.

param(
    [string]$SkillsRoot = "$env:USERPROFILE\.lmstudio\skills",
    [string]$Workspace = "$env:USERPROFILE\.lmstudio\apps\bionic\projects\d49037d8-47f4-5808-9028-c707de117f8f\workspace",
    [string]$BackupRoot = "C:\Backups\BionicSkills",
    [switch]$InstallAfterVerify,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$Timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$TargetDir = Join-Path $SkillsRoot "learning-system-v3.10"
$LogPath = Join-Path $Workspace "sandbox-setup-$Timestamp.log"

Write-Host "=== [1/6] Inicjalizacja środowiska ===" -ForegroundColor Cyan
Start-Transcript -FilePath $LogPath

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $timestamp = Get-Date -Format "HH:mm:ss"
    $color = if ($Level -eq "ERROR") { "Red" } elseif ($Level -eq "WARN" ) { "Yellow" } else { "White" }
    Write-Host "[$timestamp] [$Level] $Message" -ForegroundColor $color
    Add-Content -Path $LogPath -Value "[$timestamp] [$Level] $Message"
}

Write-Log "Rozpoczęcie setupu sandboxa Pythona" "INFO"

# Sprawdzenie czy folder Skills istnieje
if (-not (Test-Path $SkillsRoot)) {
    Write-Log "Tworzenie folderu Skills: $SkillsRoot" "INFO"
    if (-not $DryRun) {
        New-Item -ItemType Directory -Path $SkillsRoot -Force | Out-Null
        Write-Log "Folder Skills utworzony" "INFO"
    }
} else {
    Write-Log "Folder Skills już istnieje: $SkillsRoot" "INFO"
}

# Tworzenie backupu istniejących Skills
Write-Log "Tworzenie kopii zapasowej Skills..." "INFO"
if (Test-Path $SkillsRoot) {
    $backupDest = Join-Path $BackupRoot "skills-backup-$Timestamp"
    if (-not (Test-Path $BackupRoot)) {
        New-Item -ItemType Directory -Path $BackupRoot -Force | Out-Null
    }
    if (-not $DryRun) {
        Copy-Item -Path (Join-Path $SkillsRoot "*") -Destination $backupDest -Recurse -Force
        Write-Log "Kopia zapasowa zapisana w: $backupDest" "INFO"
    }
}

# Walidacja plików pakietu
Write-Log "Walidacja kompletności pakietu..." "INFO"
$RequiredFiles = @(
    "SKILL.md",
    "knowledge-verification-engine-v1.0.md",
    "source-trust-policy.yaml",
    "knowledge-provenance-schema.yaml",
    "knowledge-record-template.yaml",
    "skill-protection-policy.md",
    "knowledge-optimization-policy.md",
    "tool-capability-discovery.md",
    "acceptance-tests.md"
)

$SourcePath = Join-Path $PSScriptRoot "learning-system-v3.10"
foreach ($file in $RequiredFiles) {
    $fullPath = Join-Path $SourcePath $file
    if (-not (Test-Path $fullPath)) {
        throw "Brak wymaganego pliku: $file"
    }
}
Write-Log "OK: Wszystkie 9 plików obecne" "GREEN"

# Sprawdzenie czy docelowy katalog istnieje
if (Test-Path $TargetDir) {
    Write-Log "Katalog docelowy $TargetDir już istnieje!" "YELLOW"
    if ($InstallAfterVerify) {
        throw "Przerwano, aby uniknąć nadpisania. Użyj innego folderu lub usuń istniejący katalog."
    }
    Write-Log "Tryb weryfikacji zakończony" "YELLOW"
    Exit-Transcript
    return
}

# Instalacja do katalogu docelowego
if (-not $DryRun) {
    Write-Log "Tworzenie katalogu docelowego: $TargetDir" "INFO"
    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    
    Write-Log "Kopiowanie plików Learning System..." "INFO"
    foreach ($file in $RequiredFiles) {
        Copy-Item -Path (Join-Path $SourcePath $file) -Destination (Join-Path $TargetDir $file) -Force
    }
    
    # Kopiowanie plików sandboxa
    $SandboxFiles = @(
        "python-sandbox-config.yaml",
        "sandbox-env-setup.ps1",
        "sandbox-verification.py",
        "sandbox-usage-guide.md"
    )
    
    foreach ($file in $SandboxFiles) {
        $sourceFile = Join-Path $PSScriptRoot $file
        if (Test-Path $sourceFile) {
            Copy-Item -Path $sourceFile -Destination (Join-Path $TargetDir $file) -Force
            Write-Log "Skopiowano: $file" "INFO"
        }
    }
    
    Write-Log "SUKCES: Bionic Learning System z sandboxem Pythona zainstalowany" "GREEN"
} else {
    Write-Log "TRYB DRY RUN - brak rzeczywistych zmian" "YELLOW"
}

Write-Log "Setup sandboxa zakończony pomyślnie" "GREEN"
Exit-Transcript