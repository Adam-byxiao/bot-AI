# 会议测试工具

这是一个用于智能会议设备测试的完整工具链，支持生成各种类型的会议对话内容并转换为音频文件。

## 🎯 项目目标

为智能会议设备开发一套完整的测试工具，包括：
- 分析日常会议模式
- 生成真实的会议对话内容
- 将对话转换为不同音色的音频文件
- 支持AI livenote、insight等功能的测试

## 📁 项目结构

```
bot-AI/
├── meeting_patterns.py          # 步骤1: 分析会议模式
├── generate_meeting_content.py  # 步骤2: 生成会议对话
├── format_meeting_content.py    # 步骤3: 格式化会议内容
├── generate_meeting_audio.py    # 步骤4: 生成会议音频
├── run_meeting_test_pipeline.py # 主控制脚本
├── testAItrans.py              # ElevenLabs API测试
├── meeting_content/             # 会议内容文件夹
│   ├── meeting_patterns.json    # 会议模式定义
│   ├── *_meeting.json          # 会议对话数据
│   ├── *_formatted.txt         # 格式化文本
│   └── meeting_summary.txt     # 汇总报告
├── meeting_audio/              # 音频文件文件夹
│   ├── *.mp3                  # 音频文件
│   └── audio_manifest.json    # 音频清单
└── README.md                  # 项目说明
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install requests

# 配置API密钥
# 编辑 generate_meeting_content.py 中的 API_KEY
# 编辑 generate_meeting_audio.py 中的 API_KEY
```

### 2. 运行完整流程

```bash
python run_meeting_test_pipeline.py
```

### 3. 单独运行各步骤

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

## 📋 会议模式

工具支持以下8种常见会议模式：

1. **每日站会** - 团队成员每日快速同步工作进度
2. **项目评审会** - 对项目进展进行阶段性评审和讨论
3. **头脑风暴会** - 团队集思广益，讨论新想法和解决方案
4. **客户会议** - 与客户进行需求讨论、方案展示或项目汇报
5. **技术讨论会** - 技术团队讨论技术方案、架构设计或技术难题
6. **规划会议** - 制定项目计划、目标设定或战略规划
7. **回顾会议** - 项目结束后进行经验总结和教训学习
8. **培训会议** - 团队成员技能培训或知识分享

## 🎵 音频生成

### 语音配置

每个参与者都有对应的语音ID：

| 参与者 | 语音ID | 性别 |
|--------|--------|------|
| 张经理 | pqHfZKP75CvOlQylNhV4 | 男声 |
| 李工程师 | 21m00Tcm4TlvDq8ikWAM | 男声 |
| 王设计师 | AZnzlk1XvdvUeBnXmlld | 女声 |
| 陈测试员 | EXAVITQu4vr4xnSDxMaL | 男声 |

### 音频文件命名

音频文件按以下格式命名：
```
{说话人姓名}_{时间戳}.mp3
```

例如：
- `张经理_09_00.mp3`
- `李工程师_09_01.mp3`
- `王设计师_09_02.mp3`

## 🔧 配置说明

### API配置

1. **ElevenLabs API** (用于语音生成)
   - 文件: `generate_meeting_audio.py`
   - 配置项: `API_KEY`

2. **大模型API** (用于生成会议对话)
   - 文件: `generate_meeting_content.py`
   - 配置项: `API_KEY`, `API_BASE_URL`

### 自定义配置

你可以通过修改以下文件来自定义配置：

- `meeting_patterns.py` - 添加新的会议模式
- `generate_meeting_audio.py` - 修改语音ID映射
- `generate_meeting_content.py` - 调整对话生成参数

## 📊 输出文件

### 会议内容文件

- `meeting_content/meeting_patterns.json` - 会议模式定义
- `meeting_content/*_meeting.json` - 会议对话数据
- `meeting_content/*_formatted.txt` - 格式化文本
- `meeting_content/meeting_summary.txt` - 汇总报告

### 音频文件

- `meeting_audio/*.mp3` - 音频文件
- `meeting_audio/audio_manifest.json` - 音频清单

## 🛠️ 故障排除

### 常见问题

1. **API调用失败**
   - 检查API密钥是否正确
   - 确认网络连接正常
   - 查看API配额是否充足

2. **音频生成失败**
   - 检查ElevenLabs API密钥
   - 确认文本内容不为空
   - 查看API响应错误信息

3. **文件生成失败**
   - 检查文件夹权限
   - 确认磁盘空间充足
   - 查看文件路径是否正确

### 调试模式

在脚本中添加调试信息：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 项目Issues
- 邮箱: [your-email@example.com]

---

**注意**: 请确保在使用前正确配置所有API密钥，并遵守相关服务的使用条款。 