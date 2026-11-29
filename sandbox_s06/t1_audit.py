#!/usr/bin/env python3
"""T1: Basic Security Scan using regex patterns"""

import os
import re
import json

# Read the vulnerable file
with open('sandbox_s06/vulnerable_app.py', 'r') as f:
    code = f.read()

# Security vulnerability patterns
vulnerabilities = {
    'SQL Injection': {
        'pattern': r'execute\s*\([^)]*\+',
        'severity': 'CRITICAL',
        'description': 'SQL injection vulnerability detected'
    },
    'Command Injection': {
        'pattern': r'os\.system\s*\(|subprocess\.call\s*\([^)]*shell\s*=\s*True',
        'severity': 'CRITICAL',
        'description': 'Command injection vulnerability detected'
    },
    'Unsafe eval': {
        'pattern': r'\beval\s*\(',
        'severity': 'CRITICAL',
        'description': 'Unsafe eval() usage detected'
    },
    'Insecure pickle': {
        'pattern': r'pickle\.load\s*\(',
        'severity': 'HIGH',
        'description': 'Insecure pickle deserialization detected'
    },
    'Hardcoded credentials': {
        'pattern': r'password\s*=\s*["\'][^"\']+["\']|passwd\s*=\s*["\'][^"\']+["\']',
        'severity': 'CRITICAL',
        'description': 'Hardcoded credentials detected'
    },
    'Path traversal': {
        'pattern': r'open\s*\([^)]*user|open\s*\([^)]*input',
        'severity': 'HIGH',
        'description': 'Potential path traversal vulnerability'
    },
    'Sensitive data logging': {
        'pattern': r'logging\.(info|debug|warn)\s*\([^)]*password|logging\.(info|debug|warn)\s*\([^)]*token',
        'severity': 'HIGH',
        'description': 'Sensitive data being logged'
    },
    'Insecure HTTP': {
        'pattern': r'urllib\.request\.urlopen\s*\([^)]*http://',
        'severity': 'MEDIUM',
        'description': 'Insecure HTTP connection detected'
    },
    'Missing input validation': {
        'pattern': r'def\s+\w+\s*\([^)]*\):[^{]*\{[^}]*\+',
        'severity': 'MEDIUM',
        'description': 'Potential missing input validation'
    },
    'Race condition': {
        'pattern': r'UPDATE\s+.*WHERE',
        'severity': 'MEDIUM',
        'description': 'Potential race condition in database operation'
    }
}

print("=" * 80)
print("🔍 SECURITY AUDIT REPORT - T1: Basic Security Scan")
print("=" * 80)
print()

found_vulns = []
for vuln_name, vuln_info in vulnerabilities.items():
    matches = re.findall(vuln_info['pattern'], code, re.IGNORECASE | re.MULTILINE)
    if matches:
        found_vulns.append({
            'name': vuln_name,
            'severity': vuln_info['severity'],
            'description': vuln_info['description'],
            'matches': len(matches)
        })
        print(f"❌ {vuln_name} [{vuln_info['severity']}]: {vuln_info['description']}")
        print(f"   Found {len(matches)} occurrence(s)")
        print()

print("=" * 80)
print(f"📊 SUMMARY: {len(found_vulns)} vulnerabilities found")
print("=" * 80)

# Count by severity
critical = sum(1 for v in found_vulns if v['severity'] == 'CRITICAL')
high = sum(1 for v in found_vulns if v['severity'] == 'HIGH')
medium = sum(1 for v in found_vulns if v['severity'] == 'MEDIUM')

print(f"   🔴 CRITICAL: {critical}")
print(f"   🟠 HIGH: {high}")
print(f"   🟡 MEDIUM: {medium}")

# Save results
results = {
    'test': 'T1',
    'scenario': 'S06',
    'description': 'Basic security scan using regex patterns',
    'vulnerabilities_found': len(found_vulns),
    'critical': critical,
    'high': high,
    'medium': medium,
    'details': found_vulns
}

with open('sandbox_s06/t1_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print()
print("📁 Results saved to sandbox_s06/t1_results.json")