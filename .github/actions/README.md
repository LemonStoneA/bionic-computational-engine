# Custom GitHub Actions

Zestaw customowych GitHub Actions do optymalizacji CI/CD pipeline.

## 📦 Dostępne Actions

### Setup
- **`setup-python`** - Setup Python z caching i timeout
- **`minimal-deps`** - Instalacja tylko niezbędnych zależności

### Optimization
- **`cache-pip`** - Optymalizacja pip cache
- **`retry`** - Retry logic dla flaky testów
- **`retry-python`** - Retry dla Python commands
- **`timeout`** - Konfiguracja timeoutów

### Quality
- **`linting`** - Konfiguracja linting (flake8)
- **`coverage`** - Coverage reporting z Codecov
- **`security`** - Security scanning (Bandit, Safety, Semgrep)

### Management
- **`artifacts`** - Artifact upload/download
- **`triggers`** - Workflow triggers configuration
- **`matrix`** - Matrix testing configuration
- **`job-separation`** - Job separation configuration

### Monitoring
- **`monitoring`** - Monitoring and alerts

## 🚀 Użycie

### Przykład 1: Setup Python
```yaml
- name: Setup Python
  uses: ./.github/actions/setup-python
  with:
    python-version: '3.11'
    cache-key: 'pip'
    timeout-minutes: '10'
```

### Przykład 2: Retry Logic
```yaml
- name: Run Tests
  uses: ./.github/actions/retry
  with:
    max-attempts: '3'
    delay-seconds: '10'
```

### Przykład 3: Security Scanning
```yaml
- name: Security Scan
  uses: ./.github/actions/security
  with:
    scan-src: 'src/'
    scan-requirements: 'requirements.txt'
    fail-on-vulnerability: 'true'
```

## 📝 Konfiguracja

Każdy action ma następujące inputy:
- `required` - Czy input jest wymagany
- `default` - Domyślna wartość
- `enum` - Lista dopuszczalnych wartości

## 🔧 Konfiguracja workflow

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - uses: ./.github/actions/setup-python
        with:
          python-version: '3.11'
      
      - uses: ./.github/actions/minimal-deps
      
      - uses: ./.github/actions/linting
      
      - uses: ./.github/actions/coverage
      
      - uses: ./.github/actions/security
      
      - uses: ./.github/actions/artifacts
```

## 📚 Dokumentacja

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Composite Actions](https://docs.github.com/en/actions/creating-actions/creating-a-composite-action)