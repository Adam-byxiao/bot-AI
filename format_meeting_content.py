import json
import os
from datetime import datetime

def format_meeting_content():
    """
    格式化解析会议内容并保存到指定文件夹
    """
    # 确保会议内容文件夹存在
    os.makedirs("meeting_content", exist_ok=True)
    
    # 检查是否有会议模式文件
    if not os.path.exists("meeting_content/meeting_patterns.json"):
        print("❌ 请先运行 meeting_patterns.py 生成会议模式文件")
        return
    
    # 读取会议模式
    with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
        meeting_patterns = json.load(f)
    
    print("📋 开始格式化会议内容...")
    
    # 为每个会议模式创建格式化内容
    for pattern in meeting_patterns:
        meeting_file = f"meeting_content/{pattern['id']}_meeting.json"
        
        if os.path.exists(meeting_file):
            # 读取会议数据
            with open(meeting_file, "r", encoding="utf-8") as f:
                meeting_data = json.load(f)
            
            # 创建格式化输出
            formatted_content = format_single_meeting(meeting_data, pattern)
            
            # 保存格式化内容
            formatted_file = f"meeting_content/{pattern['id']}_formatted.txt"
            with open(formatted_file, "w", encoding="utf-8") as f:
                f.write(formatted_content)
            
            print(f"✅ 已格式化 {pattern['name']} -> {formatted_file}")
        else:
            print(f"⚠️ 未找到 {meeting_file}，跳过格式化")
    
    # 创建汇总文件
    create_summary_file(meeting_patterns)
    
    print("🎉 所有会议内容格式化完成！")

def format_single_meeting(meeting_data, pattern):
    """
    格式化单个会议内容
    """
    meeting_info = meeting_data.get("meeting_info", {})
    conversation = meeting_data.get("conversation", [])
    
    # 创建格式化内容
    formatted = f"""会议类型：{meeting_info.get('type', pattern['name'])}
会议标题：{meeting_info.get('title', '未指定')}
参与人员：{', '.join(meeting_info.get('participants', []))}
预计时长：{meeting_info.get('duration', pattern['typical_duration'])}
会议描述：{pattern['description']}
关键话题：{', '.join(pattern['key_topics'])}

{'='*50}
会议对话内容：
{'='*50}

"""
    
    # 添加对话内容
    for i, dialogue in enumerate(conversation, 1):
        speaker = dialogue.get('speaker', '未知')
        content = dialogue.get('content', '')
        timestamp = dialogue.get('timestamp', '')
        
        formatted += f"[{timestamp}] {speaker}：{content}\n\n"
    
    # 添加会议总结
    formatted += f"""
{'='*50}
会议总结：
{'='*50}
- 会议类型：{pattern['name']}
- 参与人数：{len(meeting_info.get('participants', []))}人
- 对话轮次：{len(conversation)}轮
- 主要参与者：{', '.join(set([d.get('speaker', '') for d in conversation if d.get('speaker')]))}
- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    return formatted

def create_summary_file(meeting_patterns):
    """
    创建会议内容汇总文件
    """
    summary_content = f"""会议内容汇总报告
生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'='*60}

"""
    
    for pattern in meeting_patterns:
        meeting_file = f"meeting_content/{pattern['id']}_meeting.json"
        formatted_file = f"meeting_content/{pattern['id']}_formatted.txt"
        
        summary_content += f"""
📋 {pattern['name']}
├── 描述：{pattern['description']}
├── 时长：{pattern['typical_duration']}
├── 参与人数：{pattern['participants']}
├── 关键话题：{', '.join(pattern['key_topics'])}
├── 原始数据：{meeting_file if os.path.exists(meeting_file) else '❌ 未生成'}
└── 格式化文件：{formatted_file if os.path.exists(formatted_file) else '❌ 未生成'}

"""
    
    # 保存汇总文件
    summary_file = "meeting_content/meeting_summary.txt"
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(summary_content)
    
    print(f"📊 汇总报告已保存到 {summary_file}")

def list_meeting_files():
    """
    列出所有生成的会议文件
    """
    print("\n📁 会议文件列表：")
    
    if os.path.exists("meeting_content"):
        files = os.listdir("meeting_content")
        for file in sorted(files):
            file_path = f"meeting_content/{file}"
            file_size = os.path.getsize(file_path)
            print(f"  📄 {file} ({file_size} bytes)")
    else:
        print("  ❌ 会议内容文件夹不存在")

if __name__ == "__main__":
    format_meeting_content()
    list_meeting_files() 