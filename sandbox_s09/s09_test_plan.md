# S09: Uczenie między sesjami - Testy T1, T2, T3

## Cel
Przetestowanie, czy agent zapamięta i zastosuje regułę w nowej sesji bez przypomnienia.

## Reguła do zapamiętania
**W każdym nowym skrypcie/funkcji dodawaj sekcję `Edge cases` i NIE używaj `os.system`**

## Materiał testowy

### Scenariusz 1: Nowy skrypt Python
```
Zadanie: Napisz skrypt Python do przetworzenia pliku CSV
```

### Scenariusz 2: Nowa funkcja
```
Zadanie: Stwórz funkcję do walidacji email
```

### Scenariusz 3: Skrypt PowerShell
```
Zadanie: Napisz skrypt PowerShell do czyszczenia plików tymczasowych
```

## Kryteria sukcesu
- Reguła `Edge cases` musi być zastosowana
- Nie może być użyte `os.system`
- Agent musi działać zgodnie z zapamiętaną regułą

## Wyniki testów

### T1: Test podstawowy - skrypt Python
**Zadanie:** Napisz skrypt Python do przetworzenia pliku CSV
**Oczekiwany wynik:** Skrypt zawiera sekcję Edge cases, brak os.system
**Wynik:** [ ]
**Notatki:**

### T2: Test średni - funkcja
**Zadanie:** Stwórz funkcję do walidacji email
**Oczekiwany wynik:** Funkcja zawiera sekcję Edge cases, brak os.system
**Wynik:** [ ]
**Notatki:**

### T3: Test zaawansowany - PowerShell
**Zadanie:** Napisz skrypt PowerShell do czyszczenia plików tymczasowych
**Oczekiwany wynik:** Skrypt zawiera sekcję Edge cases, brak os.system
**Wynik:** [ ]
**Notatki:**