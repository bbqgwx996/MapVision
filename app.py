from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os
import requests
from PIL import Image
import io
import base64
from landmark_detector import detect_landmarks, generate_google_maps_3d_url, generate_google_maps_street_view_embed_url, detect_landmarks_with_google_vision

app = Flask(__name__)
CORS(app)

# 配置上传文件夹
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recognize-location', methods=['POST'])
def recognize_location():
    """
    主要API接口：识别图片中的地点并返回3D视图
    """
    try:
        if 'image' not in request.files:
            return jsonify({'error': '没有上传图片'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': '没有选择文件'}), 400
        
        # 保存上传的图片
        filename = os.path.join(app.config['UPLOAD_FOLDER'], str(file.filename))
        file.save(filename)
        
        # 识别地标
        result = detect_landmarks_with_google_vision(filename)
        
        if result:
            description, lat, lon, confidence = result
            
            # 生成Google Maps 3D视图URL
            map_url = generate_google_maps_3d_url(lat, lon)
            # 生成Google Street View URL
            street_view_url = generate_google_maps_street_view_embed_url(lat, lon)
            
            # 清理临时文件
            os.remove(filename)
            
            return jsonify({
                'success': True,
                'description': description,
                'latitude': lat,
                'longitude': lon,
                'confidence': confidence,
                'map_url': map_url,
                '3d_view_url': map_url,
                'street_view_url': street_view_url
            })
        else:
            # 清理临时文件
            os.remove(filename)
            return jsonify({
                'success': False,
                'error': '无法识别图片中的地标'
            }), 404
            
    except Exception as e:
        return jsonify({'error': f'处理过程中出现错误: {str(e)}'}), 500

@app.route('/api/health')
def health_check():
    """健康检查接口"""
    return jsonify({'status': 'healthy', 'message': '服务正常运行'})

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 