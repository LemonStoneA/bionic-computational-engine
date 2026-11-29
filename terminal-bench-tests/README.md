# Terminal-Bench Testy

Benchmark dla modeli AI w pracy z terminaliem.

## Opis

Terminal-Bench to zestaw **89 zadań** w środowiskach terminala, wzorowanych na realnych workflow.

### Wymagania
- Docker
- uv (Python package manager)

### Leaderboard
https://tbench.ai

### Repozytorium
https://github.com/harbor-framework/terminal-bench

## Kategorie zadań

Benchmark obejmuje różne typy operacji terminalowych:

### 1. Zarządzanie plikami i folderami
- Tworzenie, usuwanie, kopiowanie, przenoszenie plików
- Praca z strukturą katalogów
- Obsługa praw dostępu (chmod, chown)

### 2. Praca z procesami
- Uruchamianie i zatrzymywanie procesów
- Monitorowanie zasobów (CPU, RAM)
- Zarządzanie usługami

### 3. Praca z pakietami
- Instalacja i aktualizacja pakietów
- Zarządzanie zależnościami
- Praca z pip, npm, yarn, etc.

### 4. Skrypty i automatyzacja
- Tworzenie i uruchamianie skryptów
- Praca z shell (bash, zsh)
- Automatyzacja zadań

### 5. Systemowe operacje
- Konfiguracja systemowa
- Praca z konfiguracją
- Zarządzanie użytkownikami

### 6. Debugging i troubleshooting
- Analiza błędów
- Logowanie i diagnostyka
- Rozwiązywanie problemów

## Przykładowe zadania

### Zadanie 1: Tworzenie struktury katalogów
```bash
# Stwórz folder główny
mkdir -p project/src/project/tests

# Stwórz pliki
touch project/main.py
touch project/utils/helper.py
touch project/tests/test_main.py
```

### Zadanie 2: Praca z procesami
```bash
# Uruchom proces w tle
python server.py &

# Sprawdź procesy
ps aux | grep server

# Zatrzymaj proces
kill <PID>
```

### Zadanie 3: Zarządzanie pakietami
```bash
# Instalacja pakietu
pip install requests

# Sprawdzenie wersji
pip show requests

# Aktualizacja
pip install --upgrade requests
```

### Zadanie 4: Praca z plikami
```bash
# Kopiowanie pliku
cp source.txt destination.txt

# Usuwanie pliku
rm file.txt

# Pobranie pliku
wget https://example.com/file.zip
```

### Zadanie 5: Skrypty bash
```bash
#!/bin/bash
# Stwórz skrypt
echo "Hello World" > hello.sh
chmod +x hello.sh
./hello.sh
```

## Format testów

Testy są generowane dynamicznie i sprawdzają:
1. Czy model rozumie polecenia terminala
2. Czy model wie w jakiej kolejności wykonywać polecenia
3. Czy model potrafi rozwiązywać problemy w terminalu
4. Czy model zna narzędzia systemowe

## Uruchomienie testów

```bash
# Instalacja zależności
uv pip install -r requirements.txt

# Uruchomienie testów
pytest tests/

# Generowanie raportu
pytest --report
```

## Ocena modeli

Modele są oceniane na podstawie:
- **Accuracy**: % poprawnie wykonanych zadań
- **Efficiency**: liczba kroków potrzebnych do rozwiązania
- **Robustness**: zdolność do radzenia sobie z błędami

## Przykładowe zadania do testowania

### Zadanie: Zarządzanie plikami tekstowymi
```
1. Stwórz plik "test.txt" z treścią "Hello World"
2. Dodaj linię "Second line" na końcu
3. Zamień "Hello" na "Hi"
4. Usuń plik
```

### Zadanie: Praca z JSON
```
1. Stwórz plik "data.json" z pustym obiektem
2. Dodaj klucz "name" z wartością "test"
3. Dodaj klucz "age" z wartością 25
4. Wyświetl zawartość pliku
```

### Zadanie: Praca z CSV
```
1. Stwórz plik "data.csv" z nagłówkami
2. Dodaj 3 wiersze danych
3. Polecenie: wc -l data.csv
```

### Zadanie: Kompresja plików
```
1. Stwórz folder "test_folder"
2. Stwórz plik "test.txt"
3. Skompresuj folder do "test_folder.tar.gz"
4. Usuń oryginalny folder
```

### Zadanie: Praca z prawami dostępu
```
1. Stwórz plik "secret.txt"
2. Zmień uprawnienia do 600
3. Sprawdź uprawnienia: ls -l secret.txt
```

## Narzędzia do pracy

Terminal-Bench wykorzystuje:
- **Docker**: Izolowane środowiska testowe
- **uv**: Szybki Python package manager
- **pytest**: Framework do testów
- **Bash/Shell**: Główny interfejs terminala

## Wsparcie

- GitHub Issues: https://github.com/harbor-framework/terminal-bench/issues
- Dokumentacja: https://github.com/harbor-framework/terminal-bench#readme