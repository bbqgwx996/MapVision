# 🌍 地点识别与3D展示系统

一个端到端的地点识别系统，能够从图片中识别地标并展示Google Maps 3D视图。

## ✨ 功能特性

- 📸 **图片上传**: 支持拖拽上传和点击选择
- 🔍 **地标识别**: 使用Google Vision API进行高精度地标识别
- 🗺️ **多视图展示**: 支持卫星视图和街景视图切换
- 📱 **响应式设计**: 支持桌面和移动设备
- ⚡ **实时预览**: 上传后立即预览图片
- 🎯 **置信度显示**: 显示识别结果的置信度

## 🚀 快速开始

### 方法一：从GitHub克隆

```bash
# 克隆项目
git clone https://github.com/your-username/MapVision.git
cd MapVision

# 安装依赖
pip install -r requirements.txt

# 配置API密钥
cp env_example.txt .env
# 编辑 .env 文件，填入你的API密钥

# 运行应用
python app.py
```

### 方法二：本地开发

1. **安装依赖**
```bash
pip install -r requirements.txt
```

2. **配置API密钥**
编辑 `env_example.txt` 文件：
```
GOOGLE_VISION_API_KEY=your_google_vision_api_key_here
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
```

复制 `env_example.txt` 为 `.env` 文件，并填入你的API密钥：
```bash
cp env_example.txt .env
```

3. **运行应用**
```bash
python app.py
```

访问 http://localhost:5000 即可使用系统。

## 🔑 Google API申请指南

### Google Vision API申请步骤

1. **访问Google Cloud Console**
   - 前往 [Google Cloud Console](https://console.cloud.google.com/)
   - 创建新项目或选择现有项目

2. **启用Vision API**
   - 在左侧菜单中选择 "API和服务" > "库"
   - 搜索 "Cloud Vision API"
   - 点击启用

3. **创建凭据**
   - 在 "API和服务" > "凭据" 中
   - 点击 "创建凭据" > "API密钥"
   - 复制生成的API密钥

4. **设置配额和计费**
   - Vision API有免费配额：每月1000次请求
   - 超出免费配额后按使用量计费
   - 建议设置预算警报

### Google Maps API申请步骤

1. **启用Maps JavaScript API**
   - 在Google Cloud Console中
   - 搜索并启用 "Maps JavaScript API"

2. **启用Maps Embed API**
   - 在Google Cloud Console中
   - 搜索并启用 "Maps Embed API"
   - 这个API用于生成嵌入式地图视图

3. **启用Street View API**
   - 在Google Cloud Console中
   - 搜索并启用 "Street View API"
   - 这个API用于生成街景视图

4. **创建API密钥**
   - 在凭据页面创建新的API密钥
   - 建议设置HTTP引用站点限制以提高安全性

5. **配置API密钥限制**
   - 限制API密钥只能访问必要的API
   - 设置域名限制（可选）

## 📡 API接口文档

### 主要接口

#### POST /api/recognize-location

识别图片中的地点并返回3D视图信息。

**请求参数:**
- `image`: 图片文件 (multipart/form-data)

**响应格式:**
```json
{
  "success": true,
  "description": "埃菲尔铁塔",
  "latitude": 48.8584,
  "longitude": 2.2945,
  "confidence": 0.95,
  "map_url": "https://www.google.com/maps/embed/v1/view?...",
  "3d_view_url": "https://www.google.com/maps/embed/v1/view?...",
  "street_view_url": "https://www.google.com/maps/embed/v1/streetview?..."
}
```

**错误响应:**
```json
{
  "success": false,
  "error": "无法识别图片中的地标"
}
```

#### GET /api/health

健康检查接口。

**响应:**
```json
{
  "status": "healthy",
  "message": "服务正常运行"
}
```

### 使用示例

#### cURL示例
```bash
curl -X POST \
  http://localhost:5000/api/recognize-location \
  -H 'Content-Type: multipart/form-data' \
  -F 'image=@/path/to/your/image.jpg'
```

#### Python示例
```python
import requests

url = "http://localhost:5000/api/recognize-location"
files = {'image': open('image.jpg', 'rb')}

response = requests.post(url, files=files)
result = response.json()

if result['success']:
    print(f"识别结果: {result['description']}")
    print(f"位置: {result['latitude']}, {result['longitude']}")
    print(f"3D视图: {result['map_url']}")
else:
    print(f"识别失败: {result['error']}")
```

#### JavaScript示例
```javascript
const formData = new FormData();
formData.append('image', fileInput.files[0]);

fetch('/api/recognize-location', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => {
    if (data.success) {
        console.log('识别结果:', data.description);
        console.log('3D视图:', data.map_url);
    } else {
        console.error('识别失败:', data.error);
    }
});
```

## 🛠️ 技术架构

- **后端**: Flask (Python)
- **前端**: HTML5 + CSS3 + JavaScript
- **图像识别**: Google Vision API
- **地图服务**: Google Maps JavaScript API + Maps Embed API + Street View API
- **文件处理**: Pillow (PIL)

## 📁 项目结构

```
MapVision/
├── app.py                 # 主应用文件
├── landmark_detector.py   # 地标检测模块
├── requirements.txt       # Python依赖
├── env_example.txt        # 环境变量示例
├── README.md             # 项目文档
├── templates/
│   └── index.html        # 前端界面
├── uploads/              # 上传文件临时目录
└── example/
    └── eiffelhero.jpg    # 示例图片
```

## 🔧 配置选项

### 环境变量

| 变量名 | 说明 | 必需 |
|--------|------|------|
| `GOOGLE_VISION_API_KEY` | Google Vision API密钥 | 是 |
| `GOOGLE_MAPS_API_KEY` | Google Maps API密钥（支持JavaScript API、Embed API和Street View API） | 否（有备用方案） |
| `FLASK_ENV` | Flask环境 | 否 |
| `FLASK_DEBUG` | 调试模式 | 否 |

### 应用配置

- **最大文件大小**: 16MB
- **支持格式**: JPEG, PNG, GIF, BMP
- **上传目录**: `uploads/`
- **端口**: 5000

## 🚨 注意事项

1. **API配额**: 
   - Google Vision API有免费配额限制，请注意使用量
   - Maps Embed API有每日请求限制，请查看Google Cloud Console
   - Street View API有每日请求限制，请查看Google Cloud Console
2. **图片质量**: 清晰的图片识别效果更好
3. **地标类型**: 主要识别知名地标建筑和景点
4. **网络要求**: 需要稳定的网络连接访问Google API
5. **隐私保护**: 上传的图片会被临时存储，处理完成后自动删除
6. **API密钥安全**: 请妥善保管API密钥，不要提交到代码仓库

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

MIT License

## 📞 支持

如有问题，请提交Issue或联系开发者。 