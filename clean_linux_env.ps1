# Skrypt do odinstalowania środowiska Linux (Ubuntu) z systemu Windows
# Uruchom jako Administrator

Write-Host "=== CZYSZCZENIE ŚRODOWISKA LINUX/UBUNTU ===" -ForegroundColor Cyan
Write-Host ""

# 1. Zapisz oryginalne zmienne środowiskowe
Write-Host "[1/6] Zapisywanie oryginalnych zmiennych środowiskowych..." -ForegroundColor Yellow
$originalPath = $env:PATH
$originalHome = $env:HOME
$originalUser = $env:USER
$originalWslDist = $env:WSL_DISTRO_NAME

# 2. Usuń ścieżki WSL z PATH
Write-Host "[2/6] Usuwanie ścieżek WSL z PATH..." -ForegroundColor Yellow
$pathsToRemove = @(
    "C:\Program Files\WSL\",
    "C:\Users\kwapi\AppData\Local\Microsoft\WindowsApps\",
    "C:\Users\kwapi\AppData\Local\wsl\"
)

foreach ($path in $pathsToRemove) {
    if ($originalPath -like "*$path*") {
        Write-Host "  Usuwanie: $path" -ForegroundColor Red
        $originalPath = $originalPath -replace [regex]::Escape($path), ""
    }
}

# Usuń powtórzenia w PATH
$originalPath = ($originalPath -split ';' | Where-Object { $_ }) -join ';'
Write-Host "  Aktualny PATH: $originalPath" -ForegroundColor Green

# 3. Usuń zmienne środowiskowe HOME, USER, WSL_DISTRO_NAME
Write-Host "[3/6] Usuwanie zmiennych środowiskowych..." -ForegroundColor Yellow
Remove-Item -Force -ErrorAction SilentlyContinue "env:HOME"
Remove-Item -Force -ErrorAction SilentlyContinue "env:USER"
Remove-Item -Force -ErrorAction SilentlyContinue "env:WSL_DISTRO_NAME"
Write-Host "  Usuń HOME, USER, WSL_DISTRO_NAME" -ForegroundColor Green

# 4. Usuń pliki konfiguracyjne bash
Write-Host "[4/6] Usuwanie plików konfiguracyjnych bash..." -ForegroundColor Yellow
$bashFiles = @(
    "$env:USERPROFILE\.bashrc",
    "$env:USERPROFILE\.profile",
    "$env:USERPROFILE\.bash_profile",
    "$env:USERPROFILE\.zshrc"
)

foreach ($file in $bashFiles) {
    if (Test-Path $file) {
        Write-Host "  Usuwanie: $file" -ForegroundColor Red
        Remove-Item -Force $file
    }
}

# Usuń katalogi konfiguracyjne
$configDirs = @(
    "$env:USERPROFILE\.config\microsoft\terminal\profiles",
    "$env:USERPROFILE\.config\wsl",
    "$env:USERPROFILE\.local\share\wsl"
)

foreach ($dir in $configDirs) {
    if (Test-Path $dir) {
        Write-Host "  Usuwanie: $dir" -ForegroundColor Red
        Remove-Item -Recurse -Force $dir
    }
}

# 5. Usuń wirtualne środowiska Python
Write-Host "[5/6] Usuwanie wirtualnych środowisk Python..." -ForegroundColor Yellow
$pythonVenvDirs = @(
    "$env:USERPROFILE\.venv",
    "$env:USERPROFILE\.virtualenvs",
    "$env:USERPROFILE\venv",
    "$env:USERPROFILE\env"
)

foreach ($dir in $pythonVenvDirs) {
    if (Test-Path $dir) {
        Write-Host "  Usuwanie: $dir" -ForegroundColor Red
        Remove-Item -Recurse -Force $dir
    }
}

# Usuń pliki .pth w Python
$pythonLibPath = "$env:USERPROFILE\AppData\Local\Python\lib\site-packages"
if (Test-Path $pythonLibPath) {
    $pthFiles = Get-ChildItem -Path $pythonLibPath -Filter "*.pth" -ErrorAction SilentlyContinue
    foreach ($pthFile in $pthFiles) {
        Write-Host "  Usuwanie: $($pthFile.FullName)" -ForegroundColor Red
        Remove-Item -Force $pthFile
    }
}

# 6. Usuń narzędzia wirtualne (wchroot, chroot)
Write-Host "[6/6] Usuwanie narzędzi wirtualnych..." -ForegroundColor Yellow
$virtualTools = @(
    "wchroot",
    "chroot"
)

foreach ($tool in $virtualTools) {
    $command = Get-Command $tool -ErrorAction SilentlyContinue
    if ($command) {
        Write-Host "  Usuwanie: $tool" -ForegroundColor Red
        Remove-Item -Force $command.Source
    }
}

# Zapisz czysty PATH do pliku
Write-Host ""
Write-Host "[ZAPIS] Czysty PATH zapisany do: $env:USERPROFILE\clean_path.txt" -ForegroundColor Green
$originalPath | Out-File -FilePath "$env:USERPROFILE\clean_path.txt" -Encoding UTF8

# Wyświetl podsumowanie
Write-Host ""
Write-Host "=== PODSUMOWANIE ===" -ForegroundColor Cyan
Write-Host "Oryginalny PATH: $originalPath" -ForegroundColor Gray
Write-Host "Czysty PATH:     $($originalPath -split ';' | Measure-Object).Count elementów" -ForegroundColor Green
Write-Host ""
Write-Host "Zmienne środowiskowe usunięte:" -ForegroundColor Yellow
Write-Host "  - HOME" -ForegroundColor Red
Write-Host "  - USER" -ForegroundColor Red
Write-Host "  - WSL_DISTRO_NAME" -ForegroundColor Red
Write-Host ""
Write-Host "Pliki konfiguracyjne usunięte:" -ForegroundColor Yellow
Write-Host "  - .bashrc" -ForegroundColor Red
Write-Host "  - .profile" -ForegroundColor Red
Write-Host "  - .bash_profile" -ForegroundColor Red
Write-Host "  - .zshrc" -ForegroundColor Red
Write-Host ""
Write-Host "Wirtualne środowiska Python usunięte:" -ForegroundColor Yellow
Write-Host "  - .venv" -ForegroundColor Red
Write-Host "  - .virtualenvs" -ForegroundColor Red
Write-Host "  - venv" -ForegroundColor Red
Write-Host "  - env" -ForegroundColor Red
Write-Host ""
Write-Host "Narzędzia wirtualne usunięte:" -ForegroundColor Yellow
Write-Host "  - wchroot" -ForegroundColor Red
Write-Host "  - chroot" -ForegroundColor Red
Write-Host ""
Write-Host "=== CZYSZCZENIE ZAKOŃCZONE ===" -ForegroundColor Green
Write-Host ""
Write-Host "Aby zastosować zmiany, uruchom ponownie PowerShell lub:" -ForegroundColor Cyan
Write-Host "  1. Uruchom PowerShell jako Administrator" -ForegroundColor White
Write-Host "  2. Uruchom: $env:USERPROFILE\clean_path.txt | Out-String" -ForegroundColor White
Write-Host "  3. Uruchom: [Environment]::SetEnvironmentVariable('PATH', '$($originalPath -split ';' | Where-Object { $_ -notmatch '(WSL|WindowsApps|wsl)' -join ';')', 'User')" -ForegroundColor White