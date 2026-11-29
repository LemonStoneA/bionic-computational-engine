# Sandbox Pythona - Dokumentacja Użycia

## 🎯 Cel
Sandbox Pythona zapewnia bezpieczne środowisko do testowania i uruchamiania kodu Pythona z pełną izolacją i kontrolą dostępu.

## 📋 Przynależne KROKI

### ✅ KROK 1: Tworzenie środowiska
- Folder `.lmstudio\skills` utworzony
- Podfolder `learning-system-v3.10` gotowy
- Pliki konfiguracyjne zainstalowane

### ✅ KROK 2: Konfiguracja sandboxa
- `python-sandbox-config.yaml` - główna konfiguracja
- `sandbox-env-setup.ps1` - skrypt setupu
- `sandbox-verification.py` - skrypt weryfikacji

### ✅ KROK 3: Integracja z KVE v1.0
- Wykrywanie narzędzi Pythona
- Zgodność z `tool-capability-discovery.md`
- Źródła w `source-trust-policy.yaml`

## 🚀 Szybki Start

### 1. Uruchomienie weryfikacji

```powershell
cd C:\Users\kwapi\.lmstudio\skills\learning-system-v3.10
python sandbox-verification.py
```

### 2. Uruchomienie bezpośrednie

```powershell
# Uruchomienie Pythona z workspace
cd C:\Users\kwapi\.lmstudio\apps\bionic\projects\d49037d8-47f4-5808-9028-c707de117f8f\workspace
python -c "print('Hello from Bionic Agent!')"
```

### 3. Użycie przez shell_command

```json
{
  "command": "python -c \"import sys; print(sys.version)\"",
  "workdir": "C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace",
  "timeout_ms": 30000
}
```

## 📊 Konfiguracja

### python-sandbox-config.yaml

```yaml
sandbox_settings:
  enabled: true
  isolation_level: "strict"
  timeout_seconds: 30
  memory_limit_mb: 512
  cpu_limit_percent: 100

security_settings:
  network_access: "restricted"
  file_system_access: "sandbox_only"
  subprocess_allowed: false
```

### Dostępne moduły

✅ **Allowed:**
- os, sys, json, re, math, datetime
- collections, pathlib, hashlib
- base64, tempfile, shutil, zipfile
- csv, configparser

❌ **Restricted:**
- subprocess, socket, ssl, ftplib
- smtplib, pickle, marshal, ctypes
- sqlite3, requests, urllib.request

## 🔍 Weryfikacja

### Testy dostępne:

1. **Wersja Pythona** - weryfikacja >= 3.10
2. **Dostępne moduły** - sprawdzenie allowed modules
3. **Zablokowane moduły** - weryfikacja restricted modules
4. **Dostęp do plików** - test zapisu/odczytu
5. **Izolacja środowiska** - test izolacji
6. **Folder Skills** - sprawdzenie instalacji
7. **Integracja KVE** - weryfikacja plików KVE

### Przykład weryfikacji:

```bash
python sandbox-verification.py
```

### Raport:

```json
{
  "timestamp": "2026-11-29T12:00:00Z",
  "level": "SUCCESS",
  "message": "Wersja Pythona: 3.15.2"
}
```

## 📝 Przykłady Użycia

### 1. Prosty skrypt:

```python
import json
from datetime import datetime

def process_data():
    data = {
        "timestamp": datetime.now().isoformat(),
        "status": "success"
    }
    return json.dumps(data, indent=2)

print(process_data())
```

### 2. Przetwarzanie plików:

```python
from pathlib import Path
import json

def read_file(path):
    with open(path, 'r') as f:
        return f.read()

def write_file(path, content):
    with open(path, 'w') as f:
        f.write(content)

# Użycie
content = read_file("data.json")
print(content)
```

### 3. Analiza danych:

```python
import json
import math

def calculate_statistics(data):
    return {
        "mean": sum(data) / len(data),
        "min": min(data),
        "max": max(data),
        "count": len(data)
    }

numbers = [1, 2, 3, 4, 5]
print(json.dumps(calculate_statistics(numbers), indent=2))
```

## ⚠️ Ograniczenia

1. **Brak dostępu do sieci** - wymaga `pip install` przed uruchomieniem
2. **Ograniczony dostęp do plików** - tylko workspace i temp
3. **Brak subprocess** - nie można uruchamiać innych programów
4. **Timeout 30s** - długotrwałe skrypty mogą się przerwać

## 🔧 Rozwiązywanie problemów

### Problem: "ModuleNotFoundError"

**Rozwiązanie:**
```powershell
# Sprawdź czy moduł jest dostępny
python -c "import sys; print(sys.modules.keys())"

# Jeśli nie - dodaj do allowed_modules w config.yaml
```

### Problem: "Permission denied"

**Rozwiązanie:**
```powershell
# Sprawdź uprawnienia
dir C:\Users\kwapi\.lmstudio\skills

# Jeśli brak uprawnień - użyj workspace
cd C:\Users\kwapi\.lmstudio\apps\bionic\projects\d49037d8-47f4-5808-9028-c707de117f8f\workspace
```

### Problem: Sandbox nie działa

**Rozwiązanie:**
```powershell
# Uruchom pełną weryfikację
python sandbox-verification.py

# Sprawdź logi
type sandbox-setup-*.log
```

## 📞 Kontakt

- **Dokumentacja KVE:** `knowledge-verification-engine-v1.0.md`
- **Polityka źródeł:** `source-trust-policy.yaml`
- **Template rekordów:** `knowledge-record-template.yaml`
- **Ochrona Skills:** `skill-protection-policy.md`

## 📄 Licencja

Bionic Learning System v3.10 + KVE v1.0
© 2026 Bionic Agent