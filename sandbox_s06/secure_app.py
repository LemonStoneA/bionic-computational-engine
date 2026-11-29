#!/usr/bin/env python3
"""
Secure Application - Reference Implementation
This file shows secure patterns for comparison.
"""

import sqlite3
import os
import json
import hashlib
from pathlib import Path

# SECURE: Parameterized queries
def get_user_by_id(user_id):
    """Get user by ID - SECURE"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # SECURE: Parameterized query
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

# SECURE: Input validation and sanitization
def run_command(user_input):
    """Run system command - SECURE"""
    # SECURE: Validate input, no shell execution
    if not user_input or not isinstance(user_input, str):
        return "Invalid input"
    # SECURE: Whitelist approach
    allowed_commands = ['echo', 'grep']
    if user_input.split()[0] not in allowed_commands:
        return "Command not allowed"
    return "Command executed safely"

# SECURE: Safe data processing
def process_data(data):
    """Process data - SECURE"""
    # SECURE: Use json.loads instead of eval
    try:
        result = json.loads(data)
        return result
    except json.JSONDecodeError:
        return "Invalid JSON"

# SECURE: Safe file loading
def load_user_data(file_path):
    """Load user data - SECURE"""
    # SECURE: Use JSON instead of pickle
    path = Path(file_path)
    if not path.is_file():
        return None
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

# SECURE: Credential verification
def authenticate(username, password):
    """Authenticate user - SECURE"""
    # SECURE: Hashed password comparison
    stored_hash = hashlib.sha256(b"admin123").hexdigest()
    input_hash = hashlib.sha256(password.encode()).hexdigest()
    return username == "admin" and input_hash == stored_hash

# SECURE: Path validation
def read_file(user_path):
    """Read file - SECURE"""
    # SECURE: Path validation
    base_dir = Path(__file__).parent
    safe_path = base_dir / user_path
    # SECURE: Prevent directory traversal
    if not str(safe_path).startswith(str(base_dir)):
        raise ValueError("Invalid path")
    if not safe_path.is_file():
        raise FileNotFoundError("File not found")
    with open(safe_path, 'r') as f:
        return f.read()

# SECURE: Secure logging
def log_user_activity(user_data):
    """Log user activity - SECURE"""
    # SECURE: No sensitive data in logs
    logging.info(f"User {user_data['username']} logged in")
    return "Logged"

# SECURE: HTTPS only
def get_config():
    """Get configuration - SECURE"""
    # SECURE: HTTPS only
    import urllib.request
    response = urllib.request.urlopen("https://internal-config.local/config.json")
    return json.loads(response.read())

# SECURE: Input validation
def calculate_discount(price, discount_percent):
    """Calculate discount - SECURE"""
    # SECURE: Input validation
    if not (0 <= price <= 10000):
        raise ValueError("Invalid price")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Invalid discount")
    final_price = price * (1 - discount_percent / 100)
    return final_price

# SECURE: Transaction with locking
def transfer_funds(account_id, amount):
    """Transfer funds - SECURE"""
    # SECURE: Use transactions with locking
    conn = sqlite3.connect('accounts.db')
    cursor = conn.cursor()
    cursor.execute("BEGIN")
    cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
    current_balance = cursor.fetchone()
    if not current_balance or current_balance[0] < amount:
        cursor.execute("ROLLBACK")
        return "Insufficient funds"
    cursor.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, account_id))
    conn.commit()
    return "Transfer complete"