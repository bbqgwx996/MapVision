import os
import requests
from PIL import Image
import io
import base64
from typing import Optional, Tuple, Union
import json
from dotenv import load_dotenv
load_dotenv()

# Google Vision API配置
GOOGLE_VISION_API_KEY = os.getenv('GOOGLE_VISION_API_KEY', '')
print(f"[DEBUG] 当前读取的 API_KEY 是: {GOOGLE_VISION_API_KEY}")
GOOGLE_MAPS_API_KEY = os.getenv('GOOGLE_MAPS_API_KEY', '')

def detect_landmarks_with_google_vision(image_path: str) -> Optional[Tuple[str, float, float, float]]:
    """
    使用Google Vision API识别地标
    返回: (描述, 纬度, 经度, 置信度) 或 None
    """
    if not GOOGLE_VISION_API_KEY:
        print("警告: 未设置GOOGLE_VISION_API_KEY环境变量")
        return None
    
    try:
        # 读取图片并转换为base64
        with open(image_path, 'rb') as image_file:
            image_content = image_file.read()
        
        image_base64 = base64.b64encode(image_content).decode('utf-8')
        
        # 调用Google Vision API
        url = f"https://vision.googleapis.com/v1/images:annotate?key={GOOGLE_VISION_API_KEY}"
        
        request_data = {
            "requests": [
                {
                    "image": {
                        "content": image_base64
                    },
                    "features": [
                        {
                            "type": "LANDMARK_DETECTION",
                            "maxResults": 5
                        }
                    ]
                }
            ]
        }
        
        response = requests.post(url, json=request_data)
        response.raise_for_status()
        
        result = response.json()

        # DEBUG
        print(json.dumps(result, indent=2, ensure_ascii=False))
        
        if 'responses' in result and result['responses']:
            response_data = result['responses'][0]
            
            if 'landmarkAnnotations' in response_data and response_data['landmarkAnnotations']:
                landmark = response_data['landmarkAnnotations'][0]
                
                description = landmark.get('description', '未知地标')
                confidence = landmark.get('score', 0.0)
                
                # 获取位置信息
                if 'locations' in landmark and landmark['locations']:
                    location = landmark['locations'][0]
                    if 'latLng' in location:
                        lat = location['latLng']['latitude']
                        lon = location['latLng']['longitude']
                        return description, lat, lon, confidence



        
        return None
        
    except Exception as e:
        print(f"Google Vision API调用失败: {str(e)}")
        return None

def detect_landmarks_with_geocoding(image_path: str) -> Optional[Tuple[str, float, float, float]]:
    """
    备用方案：使用图像描述+地理编码
    """
    try:
        # 这里可以集成其他图像识别服务
        # 例如：Azure Computer Vision, AWS Rekognition等
        pass
    except Exception as e:
        print(f"备用识别方案失败: {str(e)}")
        return None

def generate_google_maps_3d_url(latitude: float, longitude: float) -> str:
    """
    生成Google Maps 3D视图URL
    """
    # 使用Google Maps JavaScript API的3D视图
    if GOOGLE_MAPS_API_KEY:
        return f"https://www.google.com/maps/embed/v1/view?key={GOOGLE_MAPS_API_KEY}&center={latitude},{longitude}&zoom=18&maptype=satellite"
    else:
        # 备用方案：使用公共Google Maps URL
        return f"https://www.google.com/maps/@?api=1&map_action=map&center={latitude},{longitude}&zoom=18&basemap=satellite"

def generate_google_maps_street_view_url(latitude: float, longitude: float) -> str:
    """
    生成Google Street View URL
    """
    if GOOGLE_MAPS_API_KEY:
        return f"https://www.google.com/maps/embed/v1/streetview?key={GOOGLE_MAPS_API_KEY}&location={latitude},{longitude}&heading=210&pitch=10&fov=90"
    else:
        # 备用方案：使用公共Google Street View URL
        return f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={latitude},{longitude}"

def generate_google_maps_street_view_embed_url(latitude: float, longitude: float) -> str:
    """
    生成Google Street View嵌入式URL（用于iframe）
    """
    if GOOGLE_MAPS_API_KEY:
        return f"https://www.google.com/maps/embed/v1/streetview?key={GOOGLE_MAPS_API_KEY}&location={latitude},{longitude}&heading=210&pitch=10&fov=90"
    else:
        return f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={latitude},{longitude}"

# 兼容旧版本的函数
def detect_landmarks(path: str) -> Optional[Tuple[str, float, float]]:
    """
    兼容旧版本的函数
    """
    result = detect_landmarks_with_google_vision(path)
    if result:
        description, lat, lon, _ = result
        return description, lat, lon
    return None 