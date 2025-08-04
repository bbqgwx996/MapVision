#!/usr/bin/env python3
"""
API测试脚本
"""

import requests
import os

def test_health_api():
    """测试健康检查API"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        print(f"健康检查API: {response.status_code}")
        print(f"响应: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"健康检查API失败: {e}")
        return False

def test_upload_api(image_path):
    """测试上传识别API"""
    if not os.path.exists(image_path):
        print(f"图片文件不存在: {image_path}")
        return False
    
    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post('http://localhost:5000/api/recognize-location', files=files)
        
        print(f"上传识别API: {response.status_code}")
        result = response.json()
        print(f"响应: {result}")
        
        if result.get('success'):
            print(f"✅ 识别成功: {result['description']}")
            print(f"📍 位置: {result['latitude']}, {result['longitude']}")
            print(f"🎯 置信度: {result['confidence']}")
            print(f"🗺️  3D视图: {result['map_url']}")
        else:
            print(f"❌ 识别失败: {result.get('error', '未知错误')}")
        
        return result.get('success', False)
        
    except Exception as e:
        print(f"上传识别API失败: {e}")
        return False

if __name__ == '__main__':
    print("🧪 开始API测试...")
    
    # 测试健康检查
    if test_health_api():
        print("✅ 健康检查通过")
    else:
        print("❌ 健康检查失败")
        exit(1)
    
    # 测试上传识别（如果有示例图片）
    example_image = 'example/eiffelhero.jpg'
    if os.path.exists(example_image):
        print(f"\n📸 测试图片识别: {example_image}")
        test_upload_api(example_image)
    else:
        print(f"\n⚠️  示例图片不存在: {example_image}")
        print("请准备一张地标图片进行测试") 