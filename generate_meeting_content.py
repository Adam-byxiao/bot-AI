import json
import os
import requests
from datetime import datetime

# 这里需要替换为你的大模型API配置
# 示例使用OpenAI API，你可以根据实际情况调整
API_KEY = "your_api_key_here"  # 请替换为你的API密钥
API_BASE_URL = "https://api.openai.com/v1/chat/completions"  # 请根据实际情况调整

# 模拟模式标志 - 设置为True时跳过API调用
SIMULATION_MODE = True

def generate_meeting_content(meeting_pattern):
    """
    调用大模型接口生成会议对话内容
    """
    if SIMULATION_MODE:
        print(f"🎭 模拟模式：为 {meeting_pattern['name']} 生成示例数据")
        return create_sample_meeting_data(meeting_pattern)
    
    prompt = f"""
请生成一个完整的{meeting_pattern['name']}会议对话内容。

会议信息：
- 会议类型：{meeting_pattern['name']}
- 会议描述：{meeting_pattern['description']}
- 典型时长：{meeting_pattern['typical_duration']}
- 参与人数：{meeting_pattern['participants']}
- 关键话题：{', '.join(meeting_pattern['key_topics'])}

要求：
1. 生成3-5个参与者的对话
2. 每个参与者都有明确的姓名和角色
3. 对话内容要符合会议类型的特点
4. 对话要自然流畅，包含开场、讨论、总结等环节
5. 每段对话都要标注说话人姓名
6. 对话总时长控制在{meeting_pattern['typical_duration']}内
7. 输出格式为JSON，包含会议信息和对话内容

请以JSON格式返回，格式如下：
{{
    "meeting_info": {{
        "type": "会议类型",
        "title": "会议标题",
        "participants": ["参与者1", "参与者2", ...],
        "duration": "预计时长"
    }},
    "conversation": [
        {{
            "speaker": "说话人姓名",
            "content": "对话内容",
            "timestamp": "时间戳"
        }}
    ]
}}
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "gpt-3.5-turbo",  # 或使用其他模型
        "messages": [
            {"role": "system", "content": "你是一个专业的会议内容生成助手，能够生成真实、自然的会议对话。"},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 2000
    }
    
    try:
        response = requests.post(API_BASE_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        result = response.json()
        content = result['choices'][0]['message']['content']
        
        # 尝试解析JSON内容
        try:
            meeting_data = json.loads(content)
            return meeting_data
        except json.JSONDecodeError:
            # 如果返回的不是标准JSON，创建一个示例数据
            return create_sample_meeting_data(meeting_pattern)
            
    except Exception as e:
        print(f"⚠️ API调用失败: {e}")
        print("使用示例数据...")
        return create_sample_meeting_data(meeting_pattern)

def create_sample_meeting_data(meeting_pattern):
    """
    创建示例会议数据（当API调用失败时使用）
    """
    if meeting_pattern['id'] == 'daily_standup':
        return {
            "meeting_info": {
                "type": meeting_pattern['name'],
                "title": "每日站会 - 项目进度同步",
                "participants": ["张经理", "李工程师", "王设计师", "陈测试员"],
                "duration": "20分钟"
            },
            "conversation": [
                {"speaker": "张经理", "content": "大家早上好，我们开始今天的站会。李工程师，你先说说昨天的进展。", "timestamp": "09:00"},
                {"speaker": "李工程师", "content": "好的，我昨天完成了用户登录模块的开发，已经提交了代码。今天计划开始开发用户权限管理功能。", "timestamp": "09:01"},
                {"speaker": "王设计师", "content": "我昨天完成了首页的UI设计稿，已经发给前端团队了。今天需要设计用户管理页面的界面。", "timestamp": "09:02"},
                {"speaker": "陈测试员", "content": "我昨天测试了登录功能，发现了一个小bug，已经反馈给开发团队了。今天继续测试其他功能模块。", "timestamp": "09:03"},
                {"speaker": "张经理", "content": "很好，大家进度都不错。有什么阻碍需要我协助解决的吗？", "timestamp": "09:04"},
                {"speaker": "李工程师", "content": "我需要了解一下权限管理的具体需求，可能需要和产品经理沟通一下。", "timestamp": "09:05"},
                {"speaker": "张经理", "content": "好的，我下午安排一下会议。还有其他问题吗？", "timestamp": "09:06"},
                {"speaker": "王设计师", "content": "没有其他问题了。", "timestamp": "09:07"},
                {"speaker": "陈测试员", "content": "我也没问题。", "timestamp": "09:08"},
                {"speaker": "张经理", "content": "好的，那今天的站会就到这里，大家继续工作。", "timestamp": "09:09"}
            ]
        }
    elif meeting_pattern['id'] == 'project_review':
        return {
            "meeting_info": {
                "type": meeting_pattern['name'],
                "title": "项目评审会 - 智能会议设备开发进度评审",
                "participants": ["项目经理", "技术负责人", "产品经理", "测试负责人", "UI设计师"],
                "duration": "75分钟"
            },
            "conversation": [
                {"speaker": "项目经理", "content": "欢迎大家参加今天的项目评审会。我们主要讨论智能会议设备的开发进度。", "timestamp": "14:00"},
                {"speaker": "技术负责人", "content": "硬件部分已经完成80%，音视频模块测试通过，AI模块集成进度良好。", "timestamp": "14:05"},
                {"speaker": "产品经理", "content": "用户反馈显示界面需要优化，特别是会议纪要的展示方式。", "timestamp": "14:15"},
                {"speaker": "UI设计师", "content": "我已经重新设计了会议纪要界面，增加了实时编辑功能。", "timestamp": "14:25"},
                {"speaker": "测试负责人", "content": "目前发现3个关键bug，主要是语音识别准确率问题。", "timestamp": "14:35"},
                {"speaker": "技术负责人", "content": "我们正在优化语音识别算法，预计下周能解决这个问题。", "timestamp": "14:45"},
                {"speaker": "项目经理", "content": "好的，大家还有什么问题需要讨论的吗？", "timestamp": "14:55"},
                {"speaker": "产品经理", "content": "建议增加一个会议总结功能，自动生成会议要点。", "timestamp": "15:00"},
                {"speaker": "技术负责人", "content": "这个功能我们已经在开发中，预计下个版本发布。", "timestamp": "15:05"},
                {"speaker": "项目经理", "content": "很好，今天的评审会就到这里，大家继续推进项目。", "timestamp": "15:10"}
            ]
        }
    elif meeting_pattern['id'] == 'brainstorming':
        return {
            "meeting_info": {
                "type": meeting_pattern['name'],
                "title": "头脑风暴会 - 智能会议设备新功能创意",
                "participants": ["产品经理", "技术专家", "用户体验设计师", "市场分析师"],
                "duration": "60分钟"
            },
            "conversation": [
                {"speaker": "产品经理", "content": "今天我们讨论智能会议设备的新功能创意，大家有什么想法？", "timestamp": "10:00"},
                {"speaker": "技术专家", "content": "我建议增加实时翻译功能，支持多语言会议。", "timestamp": "10:05"},
                {"speaker": "用户体验设计师", "content": "可以考虑增加手势控制功能，让会议操作更直观。", "timestamp": "10:15"},
                {"speaker": "市场分析师", "content": "根据市场调研，用户最需要的是会议效率提升功能。", "timestamp": "10:25"},
                {"speaker": "技术专家", "content": "我们可以开发智能会议助手，自动安排会议时间。", "timestamp": "10:35"},
                {"speaker": "用户体验设计师", "content": "还可以增加情绪分析功能，了解参会者的参与度。", "timestamp": "10:45"},
                {"speaker": "产品经理", "content": "这些想法都很好，我们优先考虑技术可行性高的功能。", "timestamp": "10:55"},
                {"speaker": "市场分析师", "content": "建议先做用户调研，确定最受欢迎的功能。", "timestamp": "11:00"},
                {"speaker": "产品经理", "content": "好的，我们下周安排用户调研，今天的头脑风暴会结束。", "timestamp": "11:05"}
            ]
        }
    else:
        # 为其他会议类型创建通用示例
        return {
            "meeting_info": {
                "type": meeting_pattern['name'],
                "title": f"{meeting_pattern['name']} - 示例会议",
                "participants": ["主持人", "参与者A", "参与者B", "参与者C"],
                "duration": meeting_pattern['typical_duration']
            },
            "conversation": [
                {"speaker": "主持人", "content": f"欢迎大家参加今天的{meeting_pattern['name']}。", "timestamp": "开始"},
                {"speaker": "参与者A", "content": "我想分享一下我的想法。", "timestamp": "讨论中"},
                {"speaker": "参与者B", "content": "这个想法很有价值，我建议我们可以这样实施。", "timestamp": "讨论中"},
                {"speaker": "参与者C", "content": "我同意这个方案，我们可以开始执行了。", "timestamp": "讨论中"},
                {"speaker": "主持人", "content": "好的，今天的会议就到这里，感谢大家的参与。", "timestamp": "结束"}
            ]
        }

def generate_all_meetings():
    """
    为所有会议模式生成对话内容
    """
    # 读取会议模式
    with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
        meeting_patterns = json.load(f)
    
    print("🚀 开始生成会议对话内容...")
    
    for pattern in meeting_patterns:
        print(f"📝 正在生成 {pattern['name']} 的对话内容...")
        
        # 生成会议内容
        meeting_data = generate_meeting_content(pattern)
        
        # 保存到文件
        filename = f"meeting_content/{pattern['id']}_meeting.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(meeting_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 已保存到 {filename}")
    
    print("🎉 所有会议对话内容生成完成！")

if __name__ == "__main__":
    # 确保会议模式文件存在
    if not os.path.exists("meeting_content/meeting_patterns.json"):
        print("❌ 请先运行 meeting_patterns.py 生成会议模式文件")
    else:
        generate_all_meetings() 