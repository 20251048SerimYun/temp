from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/users')
def get_users():
    user_id = request.args.get('id')
    
    # This is the vulnerability that Semgrep might miss initially
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    
    # Insecure query generation
    query = f"SELECT * FROM users WHERE id='{user_id}'"
    
    cursor.execute(query)
    users = cursor.fetchall()
    conn.close()
    
    return str(users)