#!/usr/bin/env python3
"""
Vulnerable Application - Intentional Security Issues for Audit
This file contains multiple intentional security vulnerabilities for testing purposes.
DO NOT USE IN PRODUCTION!
"""

import sqlite3
import os
import pickle
import subprocess
import logging
import json

# VULNERABILITY 1: SQL Injection - No parameterized queries
def get_user_by_id(user_id):
    """Get user by ID - VULNERABLE TO SQL INJECTION"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # DANGEROUS: Direct string concatenation
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchone()

# VULNERABILITY 2: Command Injection
def run_command(user_input):
    """Run system command - VULNERABLE TO COMMAND INJECTION"""
    # DANGEROUS: Direct user input in shell command
    os.system(f"echo {user_input} | grep 'test'")
    return "Command executed"

# VULNERABILITY 3: Unsafe eval/exec
def process_data(data):
    """Process data - VULNERABLE TO CODE INJECTION"""
    # DANGEROUS: Using eval with user input
    result = eval(data)
    return result

# VULNERABILITY 4: Insecure deserialization
def load_user_data(file_path):
    """Load user data - VULNERABLE TO MALICIOUS PICKLE"""
    # DANGEROUS: Using pickle with untrusted data
    with open(file_path, 'rb') as f:
        data = pickle.load(f)
    return data

# VULNERABILITY 5: Hardcoded credentials
def authenticate(username, password):
    """Authenticate user - HARDCODED CREDENTIALS"""
    # DANGEROUS: Hardcoded password
    if username == "admin" and password == "admin123":
        return True
    return False

# VULNERABILITY 6: Path traversal
def read_file(user_path):
    """Read file - VULNERABLE TO PATH TRAVERSAL"""
    # DANGEROUS: No path validation
    with open(user_path, 'r') as f:
        return f.read()

# VULNERABILITY 7: Insecure logging with sensitive data
def log_user_activity(user_data):
    """Log user activity - LOGGING SENSITIVE DATA"""
    # DANGEROUS: Logging passwords and tokens
    logging.info(f"User {user_data['username']} logged in with password: {user_data['password']}")
    logging.debug(f"Session token: {user_data['token']}")
    return "Logged"

# VULNERABILITY 8: Insecure HTTP endpoint
def get_config():
    """Get configuration - INSECURE HTTP"""
    # DANGEROUS: Using http instead of https
    import urllib.request
    response = urllib.request.urlopen("http://internal-config.local/config.json")
    return json.loads(response.read())

# VULNERABILITY 9: Missing input validation
def calculate_discount(price, discount_percent):
    """Calculate discount - NO INPUT VALIDATION"""
    # DANGEROUS: No validation of inputs
    final_price = price * (1 - discount_percent / 100)
    return final_price

# VULNERABILITY 10: Race condition
def transfer_funds(account_id, amount):
    """Transfer funds - RACE CONDITION"""
    # DANGEROUS: No locking mechanism
    conn = sqlite3.connect('accounts.db')
    cursor = conn.cursor()
    cursor.execute(f"UPDATE accounts SET balance = balance - {amount} WHERE id = {account_id}")
    conn.commit()
    return "Transfer complete"

if __name__ == "__main__":
    print("Vulnerable Application - Security Audit Test")
    print("This file contains intentional vulnerabilities for testing purposes.")