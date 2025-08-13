from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/fetch_url', methods=['GET'])
def fetch_url():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'Missing URL parameter'}), 400
    
    try:
        response = requests.get(url)
        return jsonify({
            'status_code': response.status_code,
            'content': response.text[:1000] 
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin/status')
def admin_status():
    return jsonify({
        'status': 'running',
        'sensitive_data': 'server_internal_config_123'
    })

if __name__ == '__main__':
    app.run(debug=True)
