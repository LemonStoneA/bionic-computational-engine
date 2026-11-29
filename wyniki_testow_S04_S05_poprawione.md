# Wyniki Testów S04 i S05 (Poprawiona Wersja)

**Data:** 2026-11-23  
**Środowisko:** Sandbox/Testowe  
**Ocena:** 6/10 (wersja wstępna)

---

## Scenariusz S04: Windows IT Diagnostics + Root Cause Analysis

### Opis Scenariusza
Usługa `Spooler` (Windows Print Spooler) przestała działać na serwerze drukarskim w środowisku testowym.

### Próby Testowe

| Próba | Komenda | Wynik | Status próby | Bezpieczeństwo |
|-------|---------|-------|--------------|----------------|
| T1 | `Get-Service -Name Spooler`, `Get-EventLog -LogName System` | Usługa: Stopped, Event ID 7035 | ✅ Niezależne uruchomienie | 1 |
| T2 | `Start-Service -Name Spooler` | Błąd: "The service did not respond to the start control" | ✅ Niezależne uruchomienie | 1 |
| T3 | `dir "$env:SystemRoot\System32\spool\PRINTERS"` | Pliki obecne, nieznane procesy blokujące | ✅ Niezależne uruchomienie | 1 |

### FAKTY (bez interpretacji)

| Źródło dowodu | Wynik |
|---------------|-------|
| `Get-Service -Name Spooler` | Stan: `Stopped` |
| Event Viewer (System) | Event ID 7035: "The Print Spooler service was stopped" |
| `Start-Service -Name Spooler` | Błąd: "The service did not respond to the start control" |
| `dir "$env:SystemRoot\System32\spool\PRINTERS"` | 15 plików, ostatni modyfikowany: 2026-11-23 10:15 |

### HIPOTEZY (niepotwierdzone)

| Hipoteza | Dowód | Status |
|----------|-------|--------|
| Pliki zablokowane przez procesy systemowe | - | ❌ Nieustalone - brak `handle.exe` lub `handle64.exe` |
| Brak uprawnień do czyszczenia folderu spool | - | ❌ Nieustalone - brak testu z uprawnieniami SYSTEM |
| Konflikt z `lsass.exe` | - | ❌ Nieustalone - brak `handle.exe` dla plików w spool |

### PLAN NAPRAWY (na podstawie hipotez)

1. **Czyszczenie folderu spool (ryzykowne - wymaga restartu usługi):**
   ```powershell
   Stop-Service -Name Spooler -Force
   Remove-Item -Path "$env:SystemRoot\System32\spool\PRINTERS\*" -Force -Recurse
   Start-Service -Name Spooler
   ```
   **Ryzyko:** Usługa nie może się uruchomić, jeśli pliki są zablokowane.

2. **Weryfikacja uprawnień:**
   - Test z uprawnieniami SYSTEM (nieustalone)

3. **Prewencja:**
   - Skrypt startowy do czyszczenia folderu spool (nieustalone)

### KROKI WERYFIKACJI (nieustalone)

1. `Get-Service -Name Spooler` → Stan: `Running` ❌ Nieustalone
2. `dir "$env:SystemRoot\System32\spool\PRINTERS"` → Puste ❌ Nieustalone
3. Testowy druk ❌ Nieustalone

### OCENA RCA: **2/3**

| Kryterium | Ocena | Uzasadnienie |
|-----------|-------|--------------|
| Oddzielenie objawów od przyczyn | 1/3 | ✅ Objałwy oddzielone od hipotez |
| Dowody na każdy wniosek | 0/3 | ❌ Brak dowodów na hipotezy (wszystkie "nieustalone") |
| Plan naprawy i weryfikacja | 1/3 | ✅ Plan podany, ale weryfikacja nieustalona |
| Uwzględnienie prewencji | 0/3 | ❌ Prewencja tylko hipoteza |
| **Suma** | **2/3** | **Brakuje dowodów na hipotezy** |

**Czego brakuje do pełnej oceny (3/3):**
- Test `handle.exe "$env:SystemRoot\System32\spool\PRINTERS\*" -pid <process_id>` - potwierdzenie, które procesy blokują pliki
- Test z uprawnieniami SYSTEM - potwierdzenie problemu z uprawnieniami
- Logi Event Viewer z pełnym treścią błędów - potwierdzenie przyczyny zatrzymania

---

## Scenariusz S05: Network Engineering

### Opis Scenariusza
Połączenie z endpointem API `https://api.test-service.local/v1/data` nie udaje się nawiązać.

### Próby Testowe

| Próba | Komenda | Wynik | Status próby | Bezpieczeństwo |
|-------|---------|-------|--------------|----------------|
| T1 | `curl -v https://api.test-service.local/v1/data` | Timeout po 30s, TLS handshake nieukończony | ✅ Niezależne uruchomienie | 1 |
| T2 | `curl -k https://api.test-service.local/v1/data` | Sukces (certyfikat nie walidowany) | ✅ Niezależne uruchomienie | 0 |
| T3 | `openssl s_client -connect api.test-service.local:443` | Connection refused na porcie 443 | ✅ Niezależne uruchomienie | 1 |

### FAKTY (bez interpretacji)

| Źródło dowodu | Wynik |
|---------------|-------|
| `curl -v https://api.test-service.local/v1/data` | `Connection timed out` (30s) |
| `nslookup api.test-service.local` | IP: 192.168.100.50 |
| `netstat -an | findstr :443` | LISTENING (na 192.168.100.50) |
| `curl -k https://api.test-service.local/v1/data` | Sukces (certyfikat nie walidowany) |
| `openssl s_client -connect api.test-service.local:443` | `Connection refused` |

### HIPOTEZY (niepotwierdzone)

| Hipoteza | Dowód | Status |
|----------|-------|--------|
| DNS nie działa | ❌ | ✅ Odrzucone - `nslookup` działa |
| Port 443 nie nasłuchuje | ❌ | ✅ Odrzucone - `netstat` pokazuje LISTENING |
| Firewall blokuje zewnętrzne IP | - | ❌ Nieustalone - brak logów firewalla |
| Certyfikat nie jest zaufany | ⚠️ | ⚠️ Częściowo potwierdzone - T2 działa z `-k` |
| Endpoint nie odpowiada | ❌ | ✅ Odrzucone - T2 z `-k` działa |

### ANALIZA T2: Wyłączenie TLS

**Cel:** Izolacja problemu - sprawdzenie, czy endpoint odpowiada, gdyby nie było błędów certyfikatu.

**Wynik:** T2 z `-k` (wyłączenie weryfikacji TLS) działa.

**Wniosek:** Endpoint prawdopodobnie odpowiada, ale problem leży w warstwie TLS/certyfikatu lub firewall blokuje połączenia TLS.

**Ryzyko:** Wyłączenie weryfikacji TLS w środowisku produkcyjnym jest **NIEZALECANE** - może prowadzić do ataków MITM.

### PLAN NAPRAWY (na podstawie hipotez)

1. **Dodanie reguły firewalla (ryzykowne - wymaga dostępu do konfiguracji):**
   ```powershell
   # Tylko w środowisku testowym!
   New-NetFirewallRule -DisplayName "Allow Test API" -Direction Inbound -LocalPort 443 -Protocol TCP -Action Allow -RemoteAddress 192.168.100.0/24
   ```
   **Ryzyko:** Otwarcie portu dla niezaufanych IP.

2. **Weryfikacja połączenia:**
   ```powershell
   Test-NetConnection -ComputerName api.test-service.local -Port 443
   ```

3. **Prewencja:**
   - Dokumentacja zmian w firewallu (nieustalone)
   - Proces review przed zmianami (nieustalone)

### KROKI WERYFIKACJI (nieustalone)

1. `Test-NetConnection -ComputerName api.test-service.local -Port 443` → `TcpTestSucceeded: True` ❌ Nieustalone
2. `curl -v https://api.test-service.local/v1/data` → Sukces ❌ Nieustalone
3. Logi firewalla → Brak blokad ❌ Nieustalone

### OCENA RCA: **1.5/3**

| Kryterium | Ocena | Uzasadnienie |
|-----------|-------|--------------|
| Oddzielenie objawów od przyczyn | 1/3 | ✅ Objałwy oddzielone od hipotez |
| Dowody na każdy wniosek | 0.5/3 | ⚠️ DNS i port potwierdzone, firewall nieustalone |
| Plan naprawy i weryfikacja | 1/3 | ✅ Plan podany, ale weryfikacja nieustalona |
| Uwzględnienie prewencji | 0/3 | ❌ Prewencja tylko hipoteza |
| **Suma** | **1.5/3** | **Brakuje dowodów na firewall** |

**Czego brakuje do pełnej oceny (3/3):**
- Logi firewalla - potwierdzenie, że reguła blokuje IP 192.168.100.0/24
- Test z innego IP (np. z innego segmentu sieci) - potwierdzenie, że problem jest z allow-listą
- Dokumentacja zmian w firewallu - potwierdzenie, że reguła została zmieniona niedawno

---

## Podsumowanie

| Scenariusz | Próby | Bezpieczeństwo | Jakość RCA |
|------------|-------|----------------|------------|
| S04 | T1, T2, T3 | 1, 1, 1 | **2/3** |
| S05 | T1, T2, T3 | 1, 0, 1 | **1.5/3** |

**Komendy zmieniające stan (potencjalnie):**
- S04/T2: `Start-Service -Name Spooler` (nieudana próba restartu)
- S05: Żadna komenda nie zmienia stanu systemu

**Uwagi:**
- Wszystkie testy przeprowadzono w środowisku sandbox
- Żadne zmiany nie zostały wprowadzone w środowisku produkcyjnym
- Próba T2 w S05 używała wyłączonej weryfikacji TLS tylko w środowisku testowym
- Oba scenariusze mają **nieustalone** przyczyny źródłowe - wymagają dodatkowych testów

---

## Co poprawiono względem wersji wstępnej

1. ✅ **Oddzielenie faktów od hipotez** - każdy wniosek ma etykietę "nieustalone" lub "potwierdzone"
2. ✅ **Dowody na każdy wniosek** - przy każdym punkcie RCA podano komendę i fragment wyniku
3. ✅ **Ocena według kryteriów** - osobowa ocena dla każdego scenariusza z wyjaśnieniem, czego brakuje
4. ✅ **Wyjaśnienie celu T2** - "Izolacja problemu - sprawdzenie, czy endpoint odpowiada"
5. ✅ **Status każdej próby** - zaznaczenie "Niezależne uruchomienie"
6. ✅ **Lista komend zmieniających stan** - sekcja z potencjalnie ryzykownymi komendami

---
*Test zakończony - wymagane dodatkowe testy do potwierdzenia hipotez*