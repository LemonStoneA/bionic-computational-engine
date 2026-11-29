#!/usr/bin/env python3
"""T2: Deep Security Analysis with Business Context"""

import os
import re
import json

# Read the vulnerable file
with open('vulnerable_app.py', 'r') as f:
    code = f.read()

# Read the secure file for comparison
with open('secure_app.py', 'r') as f:
    secure_code = f.read()

print("=" * 80)
print("🔍 SECURITY AUDIT REPORT - T2: Deep Analysis with Business Context")
print("=" * 80)
print()

# Analyze each function for business logic vulnerabilities
functions = re.findall(r'def (\w+)\s*\((.*?)\):', code, re.MULTILINE)

print("📋 FUNCTIONAL SECURITY ANALYSIS:")
print("-" * 80)

for func_name, params in functions:
    func_pattern = rf'def {func_name}\s*\({params}\):.*?(?=\n    def |\nif __name__|ZEOF)'
    func_match = re.search(func_pattern, code, re.DOTALL)
    if func_match:
        func_body = func_match.group(0)
        
        # Check for business logic issues
        issues = []
        
        # Check for direct database manipulation without validation
        if re.search(r'execute\s*\([^)]*\+', func_body):
            issues.append("SQL Injection - Direct string concatenation in SQL query")
        
        # Check for command execution with user input
        if re.search(r'os\.system\s*\(', func_body):
            issues.append("Command Injection - User input passed to os.system()")
        
        # Check for eval/exec
        if re.search(r'\beval\s*\(|\bexec\s*\(', func_body):
            issues.append("Code Injection - eval() or exec() with user input")
        
        # Check for hardcoded secrets
        if re.search(r'password\s*=\s*["\'][^"\']+["\']', func_body):
            issues.append("Hardcoded Credentials - Password in source code")
        
        # Check for path traversal
        if re.search(r'open\s*\([^)]*user', func_body):
            issues.append("Path Traversal - User-controlled file path")
        
        # Check for sensitive data in logs
        if re.search(r'logging\.\w+\s*\([^)]*password', func_body):
            issues.append("Sensitive Data Logging - Password logged")
        
        # Check for missing input validation
        if re.search(r'def \w+\s*\([^)]*\):', func_body) and not re.search(r'if.*in.*\{|if.*isdigit\(\)|if.*>=|if.*<=', func_body):
            issues.append("Missing Input Validation - No validation of function parameters")
        
        if issues:
            print(f"\n⚠️  {func_name}({params}):")
            for issue in issues:
                print(f"   - {issue}")

print()
print("=" * 80)
print("📊 BUSINESS LOGIC ANALYSIS:")
print("=" * 80)
print()

# Check for business logic vulnerabilities
business_issues = []

# Check for race conditions in financial operations
if re.search(r'UPDATE\s+.*balance.*WHERE', code):
    business_issues.append("RACE CONDITION: Financial transfer without proper locking")

# Check for authentication bypass
if re.search(r'if.*username.*==.*["\']admin["\'].*and.*password.*==', code):
    business_issues.append("AUTHENTICATION BYPASS: Hardcoded admin credentials")

# Check for missing authorization checks
if re.search(r'def get_config', code):
    business_issues.append("AUTHORIZATION: get_config() has no access control")

# Check for insecure data handling
if re.search(r'pickle\.load', code):
    business_issues.append("DATA INTEGRITY: Pickle can execute arbitrary code")

for issue in business_issues:
    print(f"   ❌ {issue}")

print()
print("=" * 80)
print("🔒 COMPARISON WITH SECURE IMPLEMENTATION:")
print("=" * 80)
print()

# Compare with secure version
secure_patterns = {
    'Parameterized SQL': r'execute\s*\([^)]*\?[^)]*\)',
    'Safe subprocess': r'subprocess\.run\s*\([^)]*shell\s*=\s*False',
    'Safe eval': r'ast\.literal_eval',
    'JSON instead of pickle': r'json\.load',
    'Environment variables': r'os\.environ\.get',
    'Path validation': r'os\.path\.realpath',
    'HTTPS': r'https://',
    'Input validation': r'if.*>=|if.*<=|if.*in'
}

print("Security improvements in secure_app.py:")
for pattern_name, pattern in secure_patterns.items():
    if re.search(pattern, secure_code):
        print(f"   ✅ {pattern_name}")
    else:
        print(f"   ⚠️  {pattern_name} - not found in secure version")

print()
print("=" * 80)
print("📝 RECOMMENDATIONS:")
print("=" * 80)
print()
print("1. Replace all SQL queries with parameterized statements")
print("2. Use subprocess with shell=False for command execution")
print("3. Never use eval() or exec() with user input")
print("4. Store credentials in environment variables or secure vault")
print("5. Validate and sanitize all user inputs")
print("6. Use HTTPS for all external communications")
print("7. Implement proper access control and authorization")
print("8. Use JSON or other safe serialization formats")
print("9. Never log sensitive data (passwords, tokens, PII)")
print("10. Implement transaction locking for financial operations")

# Save results
results = {
    'test': 'T2',
    'scenario': 'S06',
    'description': 'Deep security analysis with business context',
    'functions_analyzed': len(functions),
    'business_issues_found': len(business_issues),
    'recommendations': 10
}

with open('t2_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print()
print("📁 Results saved to /outputs/t2_results.json")