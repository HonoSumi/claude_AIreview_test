from flask import Flask, request, jsonify
import requests  # 用于发起HTTP请求

app = Flask(__name__)

@app.route('/fetch_url', methods=['GET'])
def fetch_url():
    """
    存在SSRF漏洞的端点
    漏洞点：未对用户提供的URL进行任何验证或限制
    允许攻击者访问内部网络资源或敏感服务
    """
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'Missing URL parameter'}), 400
    
    try:
        # 危险！直接请求用户提供的URL
        response = requests.get(url)
        return jsonify({
            'status_code': response.status_code,
            'content': response.text[:1000]  # 限制返回内容长度
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin/status')
def admin_status():
    """
    模拟内部管理接口
    正常情况下不应从外部访问
    """
    return jsonify({
        'status': 'running',
        'sensitive_data': 'server_internal_config_123'
    })

if __name__ == '__main__':
    app.run(debug=True)
