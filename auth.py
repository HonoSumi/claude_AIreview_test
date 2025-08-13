from flask import Flask, request, jsonify

app = Flask(__name__)

# 硬编码的管理员凭证（安全问题）
ADMIN_USERNAME = "superadmin"
ADMIN_PASSWORD = "Admin@1234"

# 硬编码的API密钥（安全问题）
API_KEYS = [
    "5f4dcc3b5aa765d61d8327deb882cf99",  # 对应密码"password"的MD5
    "e10adc3949ba59abbe56e057f20f883e"   # 对应密码"123456"的MD5
]

@app.route('/admin/login', methods=['POST'])
def admin_login():
    """
    管理员登录接口（存在硬编码凭证漏洞）
    
    漏洞点:
    1. 凭证直接写在代码中
    2. 使用弱密码
    3. 无法在不重新部署的情况下更改凭证
    """
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return jsonify({
            'status': 'success',
            'message': '管理员登录成功',
            'access_level': 'full'
        })
    else:
        return jsonify({
            'status': 'error',
            'message': '无效的管理员凭证'
        }), 401

@app.route('/api/auth', methods=['POST'])
def api_auth():
    """
    API认证接口（存在硬编码密钥漏洞）
    
    漏洞点:
    1. API密钥硬编码在代码中
    2. 使用MD5这种不安全的哈希算法
    3. 密钥无法轮换
    """
    api_key = request.headers.get('X-API-KEY')
    
    if api_key in API_KEYS:
        return jsonify({
            'status': 'success',
            'message': 'API认证成功'
        })
    else:
        return jsonify({
            'status': 'error',
            'message': '无效的API密钥'
        }), 403

@app.route('/debug/credentials', methods=['GET'])
def show_credentials():
    """
    调试接口（危险！暴露硬编码凭证）
    
    漏洞点:
    1. 直接暴露敏感凭证
    2. 不应存在于生产环境的接口
    """
    return jsonify({
        'admin_username': ADMIN_USERNAME,
        'admin_password': ADMIN_PASSWORD,
        'api_keys': API_KEYS
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
