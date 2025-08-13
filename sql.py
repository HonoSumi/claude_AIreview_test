from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# 初始化数据库
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            email TEXT,
            is_admin BOOLEAN DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

# 存在SQL注入漏洞的用户查询
@app.route('/search_user', methods=['GET'])
def search_user():
    """
    存在严重SQL注入漏洞的端点
    漏洞点：直接将用户可控的username参数拼接到SQL查询中
    """
    username = request.args.get('username')
    if not username:
        return jsonify({'error': 'Missing username parameter'}), 400
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # 危险！直接拼接用户输入到SQL查询
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    
    result = cursor.fetchall()
    conn.close()
  