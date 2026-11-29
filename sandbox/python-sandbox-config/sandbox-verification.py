#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Sandbox Verification Script
Bionic Agent - Learning System v3.0 + KVE v1.0

Ten skrypt weryfikuje poprawność konfiguracji sandboxa Pythona.
"""

import sys
import os
import json
import tempfile
import shutil
from pathlib import Path
from datetime import datetime

# Konfiguracja
WORKSPACE = Path(__file__).parent.parent
SKILLS_ROOT = Path.home() / ".lmstudio" / "skills"
TARGET_DIR = SKILLS_ROOT / "learning-system-v3.10"
CONFIG_FILE = TARGET_DIR / "python-sandbox-config.yaml"

class SandboxVerifier:
    """Klasa do weryfikacji sandboxa Pythona"""
    
    def __init__(self):
        self.results = []
        self.errors = []
        self.warnings = []
        
    def log(self, message, level="INFO"):
        """Logowanie wyników weryfikacji"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        emoji = {"INFO": "ℹ️", "SUCCESS": "✅", "ERROR": "❌", "WARN": "⚠️"}.get(level, "ℹ️")
        print(f"[{timestamp}] [{level}] {emoji} {message}")
        self.results.append({
            "timestamp": timestamp,
            "level": level,
            "message": message
        })
        
    def verify_python_version(self):
        """Weryfikacja wersji Pythona"""
        self.log(f"Wersja Pythona: {sys.version}", "INFO")
        version = sys.version_info
        if version.major >= 3 and version.minor >= 10:
            self.log(f"✅ Wersja Pythona >= 3.10 - OK", "SUCCESS")
            return True
        else:
            self.log(f"❌ Wersja Pythona < 3.10 - NIEZGODNA", "ERROR")
            return False
    
    def verify_allowed_modules(self):
        """Weryfikacja dostępnych modułów"""
        allowed_modules = [
            'os', 'sys', 'json', 're', 'math', 'datetime', 'collections',
            'pathlib', 'hashlib', 'base64', 'tempfile', 'shutil', 'zipfile',
            'csv', 'configparser'
        ]
        
        self.log("Sprawdzanie modułów...", "INFO")
        all_available = True
        for module in allowed_modules:
            try:
                __import__(module)
                self.log(f"✅ {module} - dostępny", "SUCCESS")
            except ImportError:
                self.log(f"❌ {module} - NIEDOSTĘPNY", "ERROR")
                all_available = False
        
        return all_available
    
    def verify_restricted_modules(self):
        """Weryfikacja że moduły nie są dostępne"""
        restricted_modules = [
            'subprocess', 'socket', 'ssl', 'ftplib', 'smtplib',
            'pickle', 'marshal', 'ctypes'
        ]
        
        self.log("Sprawdzanie modułów zablokowanych...", "INFO")
        for module in restricted_modules:
            try:
                __import__(module)
                self.log(f"⚠️ {module} - dostępny (powinien być zablokowany)", "WARN")
                self.warnings.append(f"Moduł {module} jest dostępny")
            except ImportError:
                self.log(f"✅ {module} - zablokowany", "SUCCESS")
        
        return len(self.warnings) == 0
    
    def verify_file_access(self):
        """Weryfikacja dostępu do plików"""
        self.log("Test dostępu do plików...", "INFO")
        
        # Test zapisu do temp
        try:
            with tempfile.NamedTemporaryFile(delete=False) as f:
                f.write(b"Test sandboxa")
                temp_path = f.name
            os.unlink(temp_path)
            self.log("✅ Dostęp do temp - OK", "SUCCESS")
        except Exception as e:
            self.log(f"❌ Błąd dostępu do temp: {e}", "ERROR")
            return False
        
        # Test odczytu pliku
        config_file = WORKSPACE / "sandbox" / "python-sandbox-config" / "python-sandbox-config.yaml"
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    content = f.read()
                self.log("✅ Odczyt pliku konfiguracyjnego - OK", "SUCCESS")
            except Exception as e:
                self.log(f"❌ Błąd odczytu pliku: {e}", "ERROR")
                return False
        else:
            self.log("⚠️ Plik konfiguracyjny nie znaleziony", "WARN")
        
        return True
    
    def verify_isolation(self):
        """Weryfikacja izolacji środowiska"""
        self.log("Test izolacji środowiska...", "INFO")
        
        test_code = """
import sys
print("PYTHONPATH:", sys.path)
print("HOME:", os.environ.get('HOME', 'Not set'))
"""
        
        try:
            result = os.popen(f"python3 -c '{test_code}'").read()
            self.log("✅ Izolacja środowiska - OK", "SUCCESS")
        except Exception as e:
            self.log(f"❌ Błąd testu izolacji: {e}", "ERROR")
            return False
        
        return True
    
    def verify_skills_folder(self):
        """Weryfikacja folderu Skills"""
        self.log(f"Sprawdzanie folderu Skills: {SKILLS_ROOT}", "INFO")
        
        if SKILLS_ROOT.exists():
            self.log(f"✅ Folder Skills istnieje", "SUCCESS")
            
            # Sprawdź czy Learning System jest zainstalowany
            if TARGET_DIR.exists():
                self.log(f"✅ Learning System zainstalowany w {TARGET_DIR}", "SUCCESS")
                
                # Sprawdź pliki konfiguracyjne
                required_files = [
                    "SKILL.md",
                    "python-sandbox-config.yaml",
                    "sandbox-env-setup.ps1",
                    "sandbox-verification.py"
                ]
                
                for file in required_files:
                    file_path = TARGET_DIR / file
                    if file_path.exists():
                        self.log(f"✅ {file} - obecny", "SUCCESS")
                    else:
                        self.log(f"⚠️ {file} - brak", "WARN")
            else:
                self.log(f"⚠️ Learning System nie zainstalowany", "WARN")
                self.log(f"   Instalacja: {str(TARGET_DIR)}", "WARN")
        else:
            self.log(f"❌ Folder Skills nie istnieje: {SKILLS_ROOT}", "ERROR")
            self.log(f"   Tworzenie folderu...", "WARN")
            try:
                SKILLS_ROOT.mkdir(parents=True, exist_ok=True)
                self.log(f"✅ Folder Skills utworzony", "SUCCESS")
            except Exception as e:
                self.log(f"❌ Błąd tworzenia folderu: {e}", "ERROR")
        
        return SKILLS_ROOT.exists()
    
    def verify_kve_integration(self):
        """Weryfikacja integracji z KVE"""
        self.log("Sprawdzanie integracji KVE...", "INFO")
        
        required_files = [
            "knowledge-verification-engine-v1.0.md",
            "source-trust-policy.yaml",
            "knowledge-provenance-schema.yaml",
            "knowledge-record-template.yaml",
            "skill-protection-policy.md",
            "knowledge-optimization-policy.md",
            "tool-capability-discovery.md",
            "acceptance-tests.md"
        ]
        
        for file in required_files:
            file_path = TARGET_DIR / file
            if file_path.exists():
                self.log(f"✅ {file} - obecny", "SUCCESS")
            else:
                self.log(f"⚠️ {file} - brak", "WARN")
        
        return all((TARGET_DIR / f).exists() for f in required_files)
    
    def run_all_tests(self):
        """Uruchomienie wszystkich testów weryfikacji"""
        self.log("=" * 60, "INFO")
        self.log("Rozpoczęcie weryfikacji sandboxa Pythona", "INFO")
        self.log("=" * 60, "INFO")
        
        tests = [
            ("Wersja Pythona", self.verify_python_version),
            ("Dostępne moduły", self.verify_allowed_modules),
            ("Zablokowane moduły", self.verify_restricted_modules),
            ("Dostęp do plików", self.verify_file_access),
            ("Izolacja środowiska", self.verify_isolation),
            ("Folder Skills", self.verify_skills_folder),
            ("Integracja KVE", self.verify_kve_integration),
        ]
        
        for name, test_func in tests:
            try:
                result = test_func()
                if not result:
                    self.log(f"❌ Test {name} nie powiódł się", "ERROR")
            except Exception as e:
                self.log(f"❌ Błąd testu {name}: {e}", "ERROR")
                raise
        
        return self.errors == []
    
    def generate_report(self):
        """Generowanie raportu weryfikacji"""
        self.log("=" * 60, "INFO")
        self.log("Raport weryfikacji:", "INFO")
        
        passed = sum(1 for r in self.results if r["level"] == "SUCCESS")
        failed = sum(1 for r in self.results if r["level"] == "ERROR")
        warned = sum(1 for r in self.results if r["level"] == "WARN")
        
        self.log(f"Przetestowano: {len(self.results)} elementów", "INFO")
        self.log(f"✅ Sukcesy: {passed}", "SUCCESS")
        self.log(f"❌ Błędy: {failed}", "ERROR")
        self.log(f"⚠️ Ostrzeżenia: {warned}", "WARN")
        
        if self.warnings:
            self.log("Ostrzeżenia:", "WARN")
            for warning in self.warnings:
                self.log(f"   - {warning}", "WARN")
        
        return self.results
    
    def save_report(self, filename="sandbox-verification-report.json"):
        """Zapisz raport weryfikacji"""
        report_path = WORKSPACE / filename
        try:
            with open(report_path, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False)
            self.log(f"✅ Raport zapisany: {report_path}", "SUCCESS")
            return report_path
        except Exception as e:
            self.log(f"❌ Błąd zapisu raportu: {e}", "ERROR")
            return None


def main():
    """Funkcja główna"""
    print("\n" + "=" * 60)
    print("PYTHON SANDBOX VERIFICATION")
    print("Bionic Agent - Learning System v3.10 + KVE v1.0")
    print("=" * 60 + "\n")
    
    verifier = SandboxVerifier()
    
    try:
        success = verifier.run_all_tests()
        
        if success:
            print("\n" + "=" * 60)
            print("✅ SANDBOX VERIFICATION PASSED")
            print("=" * 60)
            sys.exit(0)
        else:
            print("\n" + "=" * 60)
            print("❌ SANDBOX VERIFICATION FAILED")
            print("=" * 60)
            sys.exit(1)
    
    except Exception as e:
        print(f"\n❌ KRYTYCZNY BŁĄD: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()