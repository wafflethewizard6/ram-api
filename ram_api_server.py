from flask import Flask, request, jsonify
import json
import os

# Configuration
HOST = "0.0.0.0"  # Listen on all interfaces
PORT = 7000  # Set to 7000
ACCOUNTS_FILE = r"C:\Users\oklol\Documents\ALL TOOLS\Roblox Account Farmer\REQUIREMENTS-1\accounts.json"

# Initialize Flask app
app = Flask(__name__)

# Initialize accounts file
if not os.path.exists(ACCOUNTS_FILE):
    os.makedirs(os.path.dirname(ACCOUNTS_FILE), exist_ok=True)
    with open(ACCOUNTS_FILE, 'w', encoding='utf-8') as f:
        json.dump({'accounts': []}, f)

# Helper to load accounts
def load_accounts():
    try:
        with open(ACCOUNTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f).get('accounts', [])
    except json.JSONDecodeError:
        return []

# Helper to save accounts
def save_accounts(accounts):
    with open(ACCOUNTS_FILE, 'w', encoding='utf-8') as f:
        json.dump({'accounts': accounts}, f, indent=4)

# API endpoint: /ImportCookie
@app.route('/ImportCookie', methods=['GET'])
def import_cookie():
    cookie = request.args.get('Cookie')
    if not cookie:
        return jsonify({'ok': False, 'error': 'No cookie provided'}), 400
    
    accounts = load_accounts()
    for account in accounts:
        if account.get('cookie') == cookie:
            return jsonify({'ok': False, 'error': 'Cookie already exists'}), 400
    
    username = request.args.get('Username', f'account_{len(accounts) + 1}')
    accounts.append({'username': username, 'cookie': cookie})
    save_accounts(accounts)
    return jsonify({'ok': True, 'message': 'Account imported successfully'}), 200

# API endpoint: /GetAccounts
@app.route('/GetAccounts', methods=['GET'])
def get_accounts():
    accounts = load_accounts()
    return jsonify({'accounts': [{'Username': acc['username']} for acc in accounts]}), 200

# Run the server
if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=False)