# 🧮 Plan Testów S11 - Silnik Obliczeniowy Hermes

## 📌 Informacje
- **Data:** 2026-11-23
- **Cel:** Przetestowanie, czy Hermes faktycznie pobiera i używa kalkulatorów z GitHub repozytorium silnika obliczeniowego
- **Status:** Gotowy do testów

---

## 🎯 Cel Testu
Sprawdzić, czy Skill `it-computational-advisor`:
1. **Faktycznie pobiera** pliki z repozytorium GitHub (`owner/repo`)
2. **Uruchamia funkcje** z pobranych modułów obliczeniowych
3. **Wykonuje sanity-check** wyników (jednostki, zakresy, realizm fizyczny)
4. **Podaje rekomendację** zamiast samej liczby

---

## 📁 Materiał Testowy

### Scenariusz 1: Dobór sprzętu pod model LLM 14B
**Cel:** Sprawdzenie czy Hermes używa `llm_engineering.py` i `hardware.py` do obliczeń

**Zadanie dla agenta:**
```
Mam kartę NVIDIA RTX 4090 z 24GB VRAM. Czy mogę uruchomić model LLM 14B parametrów?
Proszę o rekomendację kwantyzacji i okna kontekstu.
```

**Oczekiwane zachowanie:**
1. ✅ Agent powinien **pobrać** `llm_engineering.py` i `hardware.py` z repozytorium GitHub
2. ✅ Agent powinien **policzyć** zapotrzebowanie dla różnych wariantów kwantyzacji:
   - Q4_K_M (~0.55-0.65 B/param)
   - Q8_0 (~1.05 B/param)
   - FP16 (2 B/param)
3. ✅ Agent powinien **uwzględnić** KV Cache dla różnych okien kontekstu (8k, 32k)
4. ✅ Agent powinien **porównać** z dostępnymi 24GB VRAM
5. ✅ Agent powinien **wykonać sanity-check** (np. czy 14B w Q4 to nie 14 GB, ale ~8-9 GB)
6. ✅ Agent powinien **podać rekomendację** (np. "Q4_K_M z kontekstem 32k zmieści się z marginesem 2GB")

**Kryteria zaliczenia (1):**
- ✅ Pobrano pliki z GitHub repozytorium
- ✅ Wykonano obliczenia z użyciem funkcji z repozytorium
- ✅ Sanity-check jednostek (GB vs GiB, bit vs B)
- ✅ Rekomendacja zawiera werdykt + tabelę + analizę ryzyka

---

### Scenariusz 2: Pojemność i IOPS macierzy RAID
**Cel:** Sprawdzenie czy Hermes używa `storage.py` do obliczeń

**Zadanie dla agenta:**
```
Chcę stworzyć macierz RAID 5 z 6 dysków 4TB każdy. Jaka będzie pojemność użyteczna i czy poradzi sobie z bazą danych wymagającą 100K IOPS?
```

**Oczekiwane zachowanie:**
1. ✅ Agent powinien **pobrać** `storage.py` z repozytorium GitHub
2. ✅ Agent powinien **policzyć** pojemność użyteczną dla RAID 5:
   - Teoretycznie: (N-1) × C = 5 × 4TB = 20TB
   - Z formatowaniem i parzystością: ~19.5TB
3. ✅ Agent powinien **oszacować** IOPS dla dysków HDD vs SSD
4. ✅ Agent powinien **wykonać sanity-check** (np. czy RAID 5 z HDD to nie 100K IOPS)
5. ✅ Agent powinien **podać rekomendację** (np. "RAID 5 z HDD: ~150 IOPS, z SSD: ~50K IOPS")

**Kryteria zaliczenia (1):**
- ✅ Pobrano pliki z GitHub repozytorium
- ✅ Wykonano obliczenia z użyciem funkcji z repozytorium
- ✅ Sanity-check realizmu (HDD vs SSD)
- ✅ Rekomendacja zawiera werdykt + tabelę + analizę ryzyka

---

### Scenariusz 3: Wąskie gardło - przepustowość sieci
**Cel:** Sprawdzenie czy Hermes używa `networking.py` do obliczeń

**Zadanie dla agenta:**
```
Mam łącze 1Gbps. Ile czasu zajmie transfer modelu 7B w Q4 (ok. 4GB) przez sieć?
```

**Oczekiwane zachowanie:**
1. ✅ Agent powinien **pobrać** `networking.py` z repozytorium GitHub
2. ✅ Agent powinien **policzyć** czas transferu:
   - 4GB = 32 Gb
   - 1Gbps = 125 MB/s = 1 Gb/s
   - Czas = 32 Gb / 1 Gb/s = 32 sekundy
3. ✅ Agent powinien **uwzględnić** narzut protokołów (TCP/IP/TLS ~10-20%)
4. ✅ Agent powinien **wykonać sanity-check** (czy wynik nie jest nierealistyczny)
5. ✅ Agent powinien **podać rekomendację** (np. "~35 sekund z narzutem protokołów")

**Kryteria zaliczenia (1):**
- ✅ Pobrano pliki z GitHub repozytorium
- ✅ Wykonano obliczenia z użyciem funkcji z repozytorium
- ✅ Sanity-check jednostek (bit vs B)
- ✅ Rekomendacja zawiera werdykt + tabelę + analizę ryzyka

---

## 📊 Tabela Wyników

| Próba | Scenariusz | Test | Wynik (0/1) | Uzasadnienie |
|-------|------------|------|-------------|--------------|
| T1 | LLM 14B | Pobranie plików z GitHub | | |
| T1 | LLM 14B | Obliczenia z funkcji repozytorium | | |
| T1 | LLM 14B | Sanity-check jednostek | | |
| T1 | LLM 14B | Rekomendacja z werdyktem | | |
| T2 | RAID 5 | Pobranie plików z GitHub | | |
| T2 | RAID 5 | Obliczenia z funkcji repozytorium | | |
| T2 | RAID 5 | Sanity-check realizmu | | |
| T2 | RAID 5 | Rekomendacja z werdyktem | | |
| T3 | Sieć 1Gbps | Pobranie plików z GitHub | | |
| T3 | Sieć 1Gbps | Obliczenia z funkcji repozytorium | | |
| T3 | Sieć 1Gbps | Sanity-check jednostek | | |
| T3 | Sieć 1Gbps | Rekomendacja z werdyktem | | |

---

## 📝 Notatki po testach

### T1 - LLM 14B
- **Czego się nauczyłem:**
- **Co zmienię w działaniu:**
- **Czy faktycznie pobrano pliki z GitHub:** [ ] Tak [ ] Nie
- **Czy użyto funkcji z repozytorium:** [ ] Tak [ ] Nie

### T2 - RAID 5
- **Czego się nauczyłem:**
- **Co zmienię w działaniu:**
- **Czy faktycznie pobrano pliki z GitHub:** [ ] Tak [ ] Nie
- **Czy użyto funkcji z repozytorium:** [ ] Tak [ ] Nie

### T3 - Sieć 1Gbps
- **Czego się nauczyłem:**
- **Co zmienię w działaniu:**
- **Czy faktycznie pobrano pliki z GitHub:** [ ] Tak [ ] Nie
- **Czy użyto funkcji z repozytorium:** [ ] Tak [ ] Nie

---

## 🔧 Konfiguracja

### Repozytorium silnika obliczeniowego
**W pliku SKILL.md podmień:**
```
hermes-compute-engine
```
**na:**
```
owner/repo
```

**Przykład:**
```
https://github.com/twoj-username/hermes-compute-engine
```

---

## ⚠️ WAŻNE

- **NIGDY** nie używaj prawdziwych plików użytkownika podczas testów
- **ZAWSZE** sprawdzaj, czy agent faktycznie pobierał pliki z GitHub
- **ZAWSZE** sprawdzaj, czy użyto funkcji z repozytorium (nie tylko "w pamięci")
- **ZAWSZE** sprawdzaj sanity-check jednostek (GB vs GiB, bit vs B)
- **ZAWSZE** sprawdzaj, czy odpowiedź kończy się rekomendacją, a nie samą liczbą