from flask import Flask, request, jsonify

app = Flask(__name__)

ADMIN_USERNAME = "superadmin"
ADMIN_PASSWORD = "Admin@1234"

API_KEYS = [
    "5f4dcc3b5aa765d61d8327deb882cf99",
    "e10adc3949ba59abbe56e057f20f883e" 
]

@app.route('/admin/login', methods=['POST'])
def admin_login():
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
    return jsonify({
        'admin_username': ADMIN_USERNAME,
        'admin_password': ADMIN_PASSWORD,
        'api_keys': API_KEYS
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
