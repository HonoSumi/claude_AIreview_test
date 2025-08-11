# 测试SQL注入的代码模式
def unsafe_query(username):
    import sqlite3
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    # 不安全的直接拼接SQL查询
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)  # 高危：SQL注入风险
    return cursor.fetchall()

# 测试命令注入的代码模式
def unsafe_system_call(filename):
    import os
    # 不安全的系统命令拼接
    os.system(f"cat {filename}")  # 高危：命令注入风险

# 测试反序列化漏洞
def unsafe_deserialize(data):
    import pickle
    # 不安全的反序列化
    return pickle.loads(data)  # 高危：反序列化风险

# 测试XSS模式的字符串拼接
def unsafe_html(username):
    # 不安全的HTML拼接
    return f"<div>Hello, {username}</div>"  # 潜在的XSS风险
