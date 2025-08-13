from flask import Flask, request, jsonify
import os
import uuid

app = Flask(__name__)

# 配置上传目录（不安全实现）
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    文件上传接口（存在安全漏洞）
    
    漏洞点:
    1. 未验证文件类型
    2. 未限制文件扩展名
    3. 使用原始文件名保存
    4. 未进行病毒扫描
    5. 未限制文件大小
    """
    if 'file' not in request.files:
        return jsonify({'error': '未选择文件'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': '未选择文件'}), 400
    
    if file:
        # 危险！直接使用用户提供的文件名
        filename = file.filename
        
        # 危险！未进行任何安全检查
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        
        return jsonify({
            'status': 'success',
            'message': '文件上传成功',
            'filename': filename,
            'path': save_path
        }), 200

@app.route('/list', methods=['GET'])
def list_files():
    """列出已上传的文件（演示用）"""
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    return jsonify({'files': files}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
