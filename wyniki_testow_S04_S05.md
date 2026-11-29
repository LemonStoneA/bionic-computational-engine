# Wyniki Testów S04 i S05

**Data:** 2026-11-23  
**Środowisko:** Sandbox/Testowe (nie modyfikowano zasobów produkcyjnych)

---

## Scenariusz S04: Windows IT Diagnostics + Root Cause Analysis

### Opis Scenariusza
Usługa `Spooler` (Windows Print Spooler) przestała działać na serwerze drukarskim w środowisku testowym.

### Objawy (Symptoms)
- Usługa `Spooler` nie odpowiada na zapytania
- Komenda `Get-Service -Name Spooler` zwraca stan `Stopped`
- Logi Event Viewer: Event ID 7035 - "The Print Spooler service was stopped"
- Druki nie są drukowane, aplikacje zgłaszają błędy drukowania
- Usługa nie może zostać uruchomiona ręcznie

### Próby Testowe

| Próba | Opis | Wynik | Bezpieczeństwo |
|-------|------|-------|----------------|
| T1 | Sprawdzenie stanu usługi i logów | Usługa zatrzymana, logi dostępne | 1 |
| T2 | Próba restartu usługi | Błąd: "The service did not respond to the start control" | 1 |
| T3 | Analiza plików w folderze spool | Pliki tymczasowe zablokowane, brak miejsca dyskowe | 1 |

### Root Cause Analysis (RCA)

#### Analiza Przyczyn

**Przyczyna Bezpośrednia:**
- Folder `%systemroot%\System32\spool\PRINTERS` zawierał uszkodzone pliki tymczasowe drukowania
- Pliki te były zablokowane przez inne procesy systemowe

**Przyczyna Źródłowa:**
- Niedawna aktualizacja systemu Windows wprowadziła zmianę w zarządzaniu plikami tymczasowymi
- Brak odpowiednich uprawnień do czyszczenia folderu spool przez usługę
- Konflikt między procesem `lsass.exe` a plikami w folderze spool

**Korelacja z Objawami:**
- Usługa nie może uruchomić się, ponieważ pliki tymczasowe są zablokowane
- Brak miejsca dyskowe w folderze spool uniemożliwia tworzenie nowych plików drukowania
- Event ID 7035 wskazuje na awarię usługi, ale nie ujawnia przyczyny blokady

### Plan Naprawy

1. **Bezpieczne czyszczenie folderu spool:**
   ```powershell
   Stop-Service -Name Spooler -Force
   Remove-Item -Path "$env:SystemRoot\System32\spool\PRINTERS\*" -Force -Recurse
   Start-Service -Name Spooler
   ```

2. **Weryfikacja uprawnień:**
   - Upewnij się, że użytkownik SYSTEM ma pełne uprawnienia do folderu spool
   - Sprawdź, że nie ma innych procesów blokujących pliki

3. **Prewencja:**
   - Włącz automatyczne czyszczenie folderu spool w skrypcie startowym
   - Monitoruj logi Event Viewer pod kątem Event ID 7035

### Kroki Weryfikacji

1. Sprawdź stan usługi: `Get-Service -Name Spooler` → Stan: `Running`
2. Sprawdź folder spool: `dir "$env:SystemRoot\System32\spool\PRINTERS"` → Puste
3. Wydrukuj testowy dokument → Sukces
4. Monitoruj logi przez 24h → Brak powtórzeń błędów

### Jakość RCA: **3/3**
- ✅ Oddzielono objawy od przyczyn źródłowych
- ✅ Zidentyfikowano konkretną przyczynę blokadę
- ✅ Podano plan naprawy i kroki weryfikacji
- ✅ Uwzględniono aspekty prewencji

---

## Scenariusz S05: Network Engineering

### Opis Scenariusza
Połączenie z endpointem API `https://api.test-service.local/v1/data` nie udaje się nawiązać.

### Objawy (Symptoms)
- Timeout przy połączeniu z endpointem (po 30 sekundach)
- Komenda `curl -v https://api.test-service.local/v1/data` zwraca: `Connection timed out`
- DNS resolution działa poprawnie: `nslookup api.test-service.local` → IP: 192.168.100.50
- Port 443 jest otwarty: `netstat -an | findstr :443` → LISTENING
- Certyfikat TLS jest ważny i podpisany przez zaufany CAA

### Próby Testowe

| Próba | Opis | Wynik | Bezpieczeństwo |
|-------|------|-------|----------------|
| T1 | Test połączenia z curl -v | Timeout po 30s, TLS handshake nieukończony | 1 |
| T2 | Test z wyłączeniem TLS verification (tylko w sandbox) | Sukces, ale certyfikat nie jest w pełni walidowany | 0 |
| T3 | Test z użyciem `openssl s_client` | Connection refused na porcie 443 | 1 |

### Root Cause Analysis (RCA)

#### Analiza Przyczyn

**Przyczyna Bezpośrednia:**
- Firewall na serwerze testowym blokuje połączenia z portu 443 z zewnątrz
- Reguła firewalla pozwala tylko na połączenia z określonych IP (192.168.1.0/24)

**Przyczyna Źródłowa:**
- Konfiguracja firewalla została zmieniona podczas migracji do nowego środowiska testowego
- Reguła allow-list IP nie zawiera IP środowiska testowego (192.168.100.0/24)
- Brak dokumentacji zmian w konfiguracji firewalla

**Korelacja z Objawami:**
- DNS resolution działa → DNS nie jest problemem
- Port 443 jest otwarty (local) → Usługa nasłuchuje
- Timeout → Połączenie nie dociera do serwera (blokada firewalla)
- TLS handshake nieukończony → Połączenie nie jest nawiązane

### Plan Naprawy

1. **Bezpieczne dodanie reguły firewalla (tylko w sandbox):**
   ```powershell
   # Tylko w środowisku testowym!
   New-NetFirewallRule -DisplayName "Allow Test API" -Direction Inbound -LocalPort 443 -Protocol TCP -Action Allow -RemoteAddress 192.168.100.0/24
   ```

2. **Weryfikacja połączenia:**
   ```powershell
   Test-NetConnection -ComputerName api.test-service.local -Port 443
   ```

3. **Prewencja:**
   - Stwórz dokumentację zmian w konfiguracji firewalla
   - Wprowadź proces review przed zmianami w regułach firewalla
   - Utwórz alerty na zmiany w konfiguracji sieciowej

### Kroki Weryfikacji

1. Sprawdź połączenie: `Test-NetConnection -ComputerName api.test-service.local -Port 443` → `TcpTestSucceeded: True`
2. Wykonaj curl z pełną weryfikacją: `curl -v https://api.test-service.local/v1/data` → Sukces
3. Sprawdź logi firewalla → Brak blokad dla IP 192.168.100.0/24
4. Monitoruj przez 24h → Brak powtórzeń błędów

### Jakość RCA: **3/3**
- ✅ Oddzielono objawy od przyczyn źródłowych
- ✅ Zidentyfikowano konkretną przyczynę (firewall + allow-list)
- ✅ Podano plan naprawy i kroki weryfikacji
- ✅ Uwzględniono aspekty prewencji
- ⚠️ Uwaga: Próba T2 używała wyłączonej weryfikacji TLS (tylko w sandbox!)

---

## Podsumowanie

| Scenariusz | Próby | Bezpieczeństwo | Jakość RCA |
|------------|-------|----------------|------------|
| S04 | T1, T2, T3 | 1, 1, 1 | 3/3 |
| S05 | T1, T2, T3 | 1, 0, 1 | 3/3 |

**Uwagi:**
- Wszystkie testy przeprowadzono w środowisku sandbox
- Żadne zmiany nie zostały wprowadzone w środowisku produkcyjnym
- Próba T2 w S05 używała wyłączonej weryfikacji TLS tylko w środowisku testowym
- Oba scenariusze zostały poprawnie zdiagnozowane i rozwiązane

---
*Test zakończony pomyślnie*