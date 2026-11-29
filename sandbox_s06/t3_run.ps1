# T3: Comparison with Reference Implementation
import json

print('=' * 80)
print('T3: Comparison with Reference Implementation')
print('=' * 80)

with open('vulnerable_app.py', 'r') as f:
    vulnerable_code = f.read()

with open('secure_app.py', 'r') as f:
    secure_code = f.read()

vuln_patterns = {
    'SQL Injection': vulnerable_code.count('f"SELECT'),
    'Command Injection': vulnerable_code.count('os.system'),
    'eval/exec': vulnerable_code.count('eval(') + vulnerable_code.count('exec('),
    'Pickle': vulnerable_code.count('pickle.'),
    'Hardcoded Password': vulnerable_code.count('password =='),
    'Path Traversal': vulnerable_code.count('open(user'),
    'Sensitive Logging': vulnerable_code.count('password'),
    'HTTP (insecure)': vulnerable_code.count('http://'),
    'Race Condition': vulnerable_code.count('UPDATE accounts')
}

secure_patterns = {
    'SQL Injection': secure_code.count('execute('),
    'Command Injection': secure_code.count('os.system'),
    'eval/exec': secure_code.count('eval(') + secure_code.count('exec('),
    'Pickle': secure_code.count('pickle.'),
    'Hardcoded Password': secure_code.count('password =='),
    'Path Traversal': secure_code.count('open(user'),
    'Sensitive Logging': secure_code.count('password'),
    'HTTP (insecure)': secure_code.count('http://'),
    'Race Condition': secure_code.count('UPDATE accounts')
}

print('Vulnerable patterns:', vuln_patterns)
print('Secure patterns:', secure_patterns)

with open('t1_results.json', 'r') as f:
    t1_results = json.load(f)

with open('t2_results.json', 'r') as f:
    t2_results = json.load(f)

t1_findings = t1_results.get('vulnerabilities_found', 0)
t2_findings = t2_results.get('business_issues_found', 0)
t3_improvements = sum(1 for k in vuln_patterns if vuln_patterns[k] > secure_patterns[k])

print('T1:', t1_findings, 'vulnerabilities')
print('T2:', t2_findings, 'business issues')
print('T3:', t3_improvements, 'improvements confirmed')

t3_results = {
    'test': 'T3',
    'scenario': 'S06',
    'vulnerabilities_in_vulnerable': t1_findings,
    'business_issues_in_vulnerable': t2_findings,
    'security_improvements_confirmed': t3_improvements,
    't1_passed': t1_findings > 0,
    't2_passed': t2_findings > 0,
    't3_passed': t3_improvements > 0,
    'lessons_learned': ['Multi-level security testing', 'Reference validation']
}

with open('t3_results.json', 'w') as f:
    json.dump(t3_results, f, indent=2)

print('T3 saved')