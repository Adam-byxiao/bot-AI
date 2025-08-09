# 会议测试工具使用指南

## 🎯 工具概述

这是一个完整的智能会议设备测试工具链，支持生成各种类型的会议对话内容并转换为音频文件，用于测试AI livenote、insight等功能。

## 📋 功能特点

### ✅ 已完成功能
1. **会议模式分析** - 定义8种常见会议模式
2. **对话内容生成** - 生成真实的会议对话内容
3. **内容格式化** - 将对话内容格式化为易读文本
4. **音频生成** - 为每个对话生成不同音色的音频文件
5. **模拟测试** - 支持模拟模式，避免API费用

### 🎭 模拟模式 vs 真实模式

| 模式 | 特点 | 适用场景 |
|------|------|----------|
| 模拟模式 | 不调用API，生成示例数据 | 流程验证、开发测试 |
| 真实模式 | 调用真实API，生成真实内容 | 正式测试、生产环境 |

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install requests

# 检查Python版本（建议3.7+）
python --version
```

### 2. 配置API密钥

#### ElevenLabs API（语音生成）
编辑 `generate_meeting_audio.py`：
```python
API_KEY = "your_elevenlabs_api_key_here"
SIMULATION_MODE = False  # 改为False使用真实API
```

#### 大模型API（对话生成）
编辑 `generate_meeting_content.py`：
```python
API_KEY = "your_openai_api_key_here"
API_BASE_URL = "https://api.openai.com/v1/chat/completions"
SIMULATION_MODE = False  # 改为False使用真实API
```

### 3. 运行测试

#### 模拟测试（推荐首次使用）
```bash
python test_pipeline_simulation.py
```

#### 完整流程测试
```bash
python run_meeting_test_pipeline.py
```

#### 单独运行各步骤
```bash
# 步骤1: 分析会议模式
python meeting_patterns.py

# 步骤2: 生成会议对话内容
python generate_meeting_content.py

# 步骤3: 格式化会议内容
python format_meeting_content.py

# 步骤4: 生成会议音频
python generate_meeting_audio.py
```

## 📁 输出文件说明

### 会议内容文件 (`meeting_content/`)

| 文件名 | 说明 | 格式 |
|--------|------|------|
| `meeting_patterns.json` | 会议模式定义 | JSON |
| `*_meeting.json` | 会议对话数据 | JSON |
| `*_formatted.txt` | 格式化文本 | TXT |
| `meeting_summary.txt` | 汇总报告 | TXT |
| `*_audio_record.json` | 音频生成记录 | JSON |

### 音频文件 (`meeting_audio/`)

| 文件名 | 说明 | 格式 |
|--------|------|------|
| `*_*.mp3` | 音频文件 | MP3 |
| `audio_manifest.json` | 音频清单 | JSON |

### 文件命名规则

#### 会议文件
- `{meeting_id}_meeting.json` - 原始会议数据
- `{meeting_id}_formatted.txt` - 格式化文本
- `{meeting_id}_audio_record.json` - 音频记录

#### 音频文件
- `{speaker_name}_{timestamp}.mp3` - 音频文件

## 🎵 音频配置

### 语音ID映射

| 参与者 | 语音ID | 性别 | 特点 |
|--------|--------|------|------|
| 张经理 | pqHfZKP75CvOlQylNhV4 | 男声 | 成熟稳重 |
| 李工程师 | 21m00Tcm4TlvDq8ikWAM | 男声 | 专业清晰 |
| 王设计师 | AZnzlk1XvdvUeBnXmlld | 女声 | 温和友好 |
| 陈测试员 | EXAVITQu4vr4xnSDxMaL | 男声 | 年轻活力 |

### 自定义语音配置

编辑 `generate_meeting_audio.py` 中的 `VOICE_IDS` 字典：

```python
VOICE_IDS = {
    "新参与者": "your_voice_id_here",
    # 添加更多映射...
}
```

## 🔧 高级配置

### 自定义会议模式

编辑 `meeting_patterns.py` 添加新的会议模式：

```python
{
    "id": "custom_meeting",
    "name": "自定义会议",
    "description": "会议描述",
    "typical_duration": "60分钟",
    "participants": "5-10人",
    "key_topics": ["话题1", "话题2", "话题3"]
}
```

### 调整音频参数

编辑 `generate_meeting_audio.py` 中的音频设置：

```python
payload = {
    "text": text,
    "model_id": "eleven_monolingual_v1",
    "voice_settings": {
        "stability": 0.5,        # 稳定性 (0.0-1.0)
        "similarity_boost": 0.75  # 相似度提升 (0.0-1.0)
    }
}
```

### 调整对话生成参数

编辑 `generate_meeting_content.py` 中的生成参数：

```python
payload = {
    "model": "gpt-3.5-turbo",
    "messages": [...],
    "temperature": 0.7,    # 创造性 (0.0-1.0)
    "max_tokens": 2000     # 最大令牌数
}
```

## 🛠️ 故障排除

### 常见问题

#### 1. API调用失败
**症状**: `❌ API调用失败: ...`
**解决方案**:
- 检查API密钥是否正确
- 确认网络连接正常
- 查看API配额是否充足
- 检查API端点URL是否正确

#### 2. 音频生成失败
**症状**: `❌ 音频生成失败 ...`
**解决方案**:
- 检查ElevenLabs API密钥
- 确认文本内容不为空
- 查看API响应错误信息
- 检查语音ID是否有效

#### 3. 文件生成失败
**症状**: `❌ 文件生成失败`
**解决方案**:
- 检查文件夹权限
- 确认磁盘空间充足
- 查看文件路径是否正确
- 检查文件是否被其他程序占用

#### 4. 依赖包缺失
**症状**: `ModuleNotFoundError: No module named 'requests'`
**解决方案**:
```bash
pip install requests
```

### 调试模式

在脚本中添加调试信息：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 日志查看

查看详细的执行日志：

```bash
python test_pipeline_simulation.py 2>&1 | tee test.log
```

## 📊 性能优化

### 批量处理
- 使用模拟模式进行流程验证
- 分批处理大量会议文件
- 合理设置API调用间隔

### 资源管理
- 定期清理临时文件
- 监控API使用量
- 优化文件存储结构

## 🔄 扩展开发

### 添加新的会议类型
1. 在 `meeting_patterns.py` 中添加新模式
2. 在 `generate_meeting_content.py` 中添加示例数据
3. 在 `generate_meeting_audio.py` 中添加语音映射

### 集成其他API
1. 修改API配置
2. 调整请求格式
3. 处理响应数据

### 自定义输出格式
1. 修改格式化函数
2. 调整文件命名规则
3. 自定义输出路径

## 📞 技术支持

### 获取帮助
1. 查看 `README.md` 基础文档
2. 检查 `USAGE_GUIDE.md` 详细指南
3. 查看生成的示例文件
4. 运行模拟测试验证流程

### 报告问题
1. 记录错误信息
2. 提供复现步骤
3. 附上相关配置文件
4. 说明运行环境

---

**注意**: 使用真实API前请确保已正确配置所有密钥，并遵守相关服务的使用条款。 