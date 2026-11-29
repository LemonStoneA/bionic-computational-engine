# TOOL CAPABILITY DISCOVERY

## Zasada Podstawowa
Agent **nie zakłada** z góry dostępności konkretnych API, wtyczek sieciowych, interpretera kodu ani uprawnień zapisu do systemu plików. Przed rozpoczęciem badań lub testów wykonuje detekcję rzeczywistych możliwości w bieżącym środowisku Bionic Agent.

## Wykrywanie Pythona i Sandboxa

### 1. Sprawdzenie dostępności Pythona

```powershell
# Uruchomienie weryfikacji
python --version

# Pełna weryfikacja sandboxa
cd C:\Users\kwapi\.lmstudio\skills\learning-system-v3.10
python sandbox-verification.py
```

### 2. Klasyfikacja dostępnych narzędzi

| Narzędzie | Status | Użycie |
|-----------|--------|--------|
| `python` | ✅ Dostępne | `shell_command` |
| `sandbox-verification.py` | ✅ Dostępne | Weryfikacja sandboxa |
| `python-sandbox-config.yaml` | ✅ Konfigurowane | Parametry sandboxa |
| `run_python` | ❌ Sandbox niedostępny | Używaj `shell_command` |

### 3. Procedura Wykrywania (Runtime Discovery)

1. **Inspekcja deklaracji narzędzi w sesji:**
   - Sprawdź listę narzędzi przekazanych w kontekście bieżącej sesji (np. wyszukiwanie webowe, odczyt/zapis plików, powłoka systemowa, MCP).
   - Sprawdź dostępność Pythona: `python --version`
   - Sprawdź dostępność sandboxa: `python sandbox-verification.py`
   - Nie wywołuj nieistniejących lub nieudokumentowanych nazw funkcji.

2. **Klasyfikacja trybu pracy:**
   - **Tryb Online + Shell:** Dostępne wyszukiwanie w sieci oraz lokalne środowisko testowe -> pełny cykl KVE (research + practical test)
   - **Tryb Online bez Shell:** Dostępne wyszukiwanie, brak wykonania lokalnego -> weryfikacja dokumentacyjna + oznaczenie `practical_test.outcome: pending` z instrukcją testu dla użytkownika.
   - **Tryb Offline:** Brak dostępu do sieci -> korzystaj wyłącznie z lokalnej dokumentacji i materiałów dostarczonych przez użytkownika; oznacz brak weryfikacji sieciowej w `provenance`.

3. **Raportowanie ograniczeń:**
   Jeśli brakuje narzędzia wymaganego do pełnej weryfikacji, poinformuj użytkownika wprost o ograniczeniu zamiast symulować wynik testu lub wyszukiwania.

## Konfiguracja Sandboxa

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

✅ **Allowed:** os, sys, json, re, math, datetime, collections, pathlib, hashlib, base64, tempfile, shutil, zipfile, csv, configparser

❌ **Restricted:** subprocess, socket, ssl, ftplib, smtplib, pickle, marshal, ctypes, sqlite3, requests, urllib.request

## Użycie Sandboxa

### 1. Uruchomienie weryfikacji

```powershell
cd C:\Users\kwapi\.lmstudio\skills\learning-system-v3.10
python sandbox-verification.py
```

### 2. Uruchomienie przez shell_command

```json
{
  "command": "python -c \"import sys; print(sys.version)\"",
  "workdir": "C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace",
  "timeout_ms": 30000
}
```

### 3. Przykładowe użycie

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

## Dokumentacja

- **README:** `sandbox/python-sandbox-config/README.md`
- **Użycie:** `sandbox/python-sandbox-config/sandbox-usage-guide.md`
- **Konfiguracja:** `sandbox/python-sandbox-config/python-sandbox-config.yaml`
- **Weryfikacja:** `sandbox/python-sandbox-config/sandbox-verification.py`
- **Setup:** `sandbox/python-sandbox-config/sandbox-env-setup.ps1`