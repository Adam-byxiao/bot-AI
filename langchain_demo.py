#!/usr/bin/env python3
"""
LangChain会议测试Agent演示
展示基于LangChain的智能工作流
"""

import os
import json
from datetime import datetime
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class LangChainMeetingDemo:
    """LangChain会议测试演示"""
    
    def __init__(self):
        self.workflow_state = "idle"
        self.steps_completed = 0
        self.total_steps = 4
        
        # 确保输出目录存在
        os.makedirs("meeting_content", exist_ok=True)
        os.makedirs("meeting_audio", exist_ok=True)
    
    def start_workflow(self):
        """启动工作流"""
        print("🚀 启动LangChain会议测试工作流")
        self.workflow_state = "running"
        self.steps_completed = 0
        return "工作流已启动"
    
    def step_1_create_patterns(self):
        """步骤1: 创建会议模式"""
        print("📋 步骤1: 创建会议模式定义")
        
        meeting_patterns = [
            {
                "id": "daily_standup",
                "name": "每日站会",
                "description": "团队成员每日快速同步工作进度",
                "duration": "15-30分钟",
                "participants": "3-8人"
            },
            {
                "id": "project_review", 
                "name": "项目评审会",
                "description": "对项目进展进行阶段性评审",
                "duration": "60-90分钟",
                "participants": "5-12人"
            },
            {
                "id": "brainstorming",
                "name": "头脑风暴会", 
                "description": "团队集思广益，讨论新想法",
                "duration": "45-60分钟",
                "participants": "4-10人"
            }
        ]
        
        with open("meeting_content/meeting_patterns.json", "w", encoding="utf-8") as f:
            json.dump(meeting_patterns, f, ensure_ascii=False, indent=2)
        
        self.steps_completed += 1
        return f"✅ 已创建 {len(meeting_patterns)} 个会议模式"
    
    def step_2_generate_content(self):
        """步骤2: 生成会议内容"""
        print("📝 步骤2: 生成会议对话内容")
        
        try:
            with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
                patterns = json.load(f)
            
            for pattern in patterns:
                meeting_data = {
                    "meeting_info": {
                        "type": pattern["name"],
                        "title": f"{pattern['name']} - 示例会议",
                        "participants": ["主持人", "参与者A", "参与者B"],
                        "duration": pattern["duration"]
                    },
                    "conversation": [
                        {"speaker": "主持人", "content": f"欢迎大家参加今天的{pattern['name']}。", "timestamp": "开始"},
                        {"speaker": "参与者A", "content": "我想分享一下我的想法。", "timestamp": "讨论中"},
                        {"speaker": "参与者B", "content": "这个想法很有价值。", "timestamp": "讨论中"},
                        {"speaker": "主持人", "content": "好的，今天的会议就到这里。", "timestamp": "结束"}
                    ]
                }
                
                filename = f"meeting_content/{pattern['id']}_meeting.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(meeting_data, f, ensure_ascii=False, indent=2)
            
            self.steps_completed += 1
            return f"✅ 已生成 {len(patterns)} 个会议内容"
            
        except Exception as e:
            return f"❌ 生成内容失败: {e}"
    
    def step_3_format_content(self):
        """步骤3: 格式化内容"""
        print("📋 步骤3: 格式化会议内容")
        
        try:
            with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
                patterns = json.load(f)
            
            for pattern in patterns:
                meeting_file = f"meeting_content/{pattern['id']}_meeting.json"
                
                if os.path.exists(meeting_file):
                    with open(meeting_file, "r", encoding="utf-8") as f:
                        meeting_data = json.load(f)
                    
                    # 格式化内容
                    formatted = f"""会议类型：{meeting_data['meeting_info']['type']}
会议标题：{meeting_data['meeting_info']['title']}
参与人员：{', '.join(meeting_data['meeting_info']['participants'])}
预计时长：{meeting_data['meeting_info']['duration']}

{'='*40}
会议对话内容：
{'='*40}

"""
                    
                    for dialogue in meeting_data['conversation']:
                        formatted += f"[{dialogue['timestamp']}] {dialogue['speaker']}：{dialogue['content']}\n\n"
                    
                    # 保存格式化文件
                    formatted_file = f"meeting_content/{pattern['id']}_formatted.txt"
                    with open(formatted_file, "w", encoding="utf-8") as f:
                        f.write(formatted)
            
            self.steps_completed += 1
            return "✅ 已格式化所有会议内容"
            
        except Exception as e:
            return f"❌ 格式化失败: {e}"
    
    def step_4_generate_audio(self):
        """步骤4: 生成音频"""
        print("🎵 步骤4: 生成音频文件")
        
        try:
            # 查找所有会议文件
            meeting_files = [f for f in os.listdir("meeting_content") if f.endswith("_meeting.json")]
            
            audio_count = 0
            for file in meeting_files:
                with open(f"meeting_content/{file}", "r", encoding="utf-8") as f:
                    meeting_data = json.load(f)
                
                for dialogue in meeting_data['conversation']:
                    speaker = dialogue['speaker']
                    timestamp = dialogue['timestamp']
                    
                    # 创建模拟音频文件
                    filename = f"meeting_audio/{speaker}_{timestamp}.mp3"
                    with open(filename, "wb") as f:
                        f.write(b"# Simulation audio file")
                    
                    audio_count += 1
            
            self.steps_completed += 1
            self.workflow_state = "completed"
            return f"✅ 已生成 {audio_count} 个音频文件"
            
        except Exception as e:
            return f"❌ 生成音频失败: {e}"
    
    def get_status(self):
        """获取工作流状态"""
        return f"""
📊 工作流状态
{'='*30}
状态: {self.workflow_state}
进度: {self.steps_completed}/{self.total_steps}
完成率: {(self.steps_completed/self.total_steps)*100:.1f}%
"""
    
    def list_files(self):
        """列出生成的文件"""
        result = []
        
        if os.path.exists("meeting_content"):
            files = os.listdir("meeting_content")
            result.append(f"📂 meeting_content/ 文件夹: {len(files)} 个文件")
            for file in sorted(files):
                file_path = f"meeting_content/{file}"
                if os.path.isfile(file_path):
                    file_size = os.path.getsize(file_path)
                    result.append(f"  📄 {file} ({file_size} bytes)")
        
        if os.path.exists("meeting_audio"):
            audio_files = [f for f in os.listdir("meeting_audio") if f.endswith('.mp3')]
            result.append(f"\n📂 meeting_audio/ 文件夹: {len(audio_files)} 个音频文件")
            for file in sorted(audio_files):
                file_path = f"meeting_audio/{file}"
                file_size = os.path.getsize(file_path)
                result.append(f"  🎤 {file} ({file_size} bytes)")
        
        return "\n".join(result)
    
    def run_complete_workflow(self):
        """运行完整工作流"""
        print("🎯 开始执行完整工作流")
        print("=" * 50)
        
        # 步骤1
        result1 = self.step_1_create_patterns()
        print(result1)
        
        # 步骤2
        result2 = self.step_2_generate_content()
        print(result2)
        
        # 步骤3
        result3 = self.step_3_format_content()
        print(result3)
        
        # 步骤4
        result4 = self.step_4_generate_audio()
        print(result4)
        
        print("\n🎉 工作流执行完成！")
        print(self.get_status())
        print(self.list_files())

def main():
    """主函数"""
    print("🤖 LangChain会议测试Agent演示")
    print("=" * 50)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ 注意: 未设置OPENAI_API_KEY，将使用模拟模式")
    
    # 创建演示实例
    demo = LangChainMeetingDemo()
    
    print("\n📋 可用命令:")
    print("  1. '启动' - 启动工作流")
    print("  2. '步骤1' - 创建会议模式")
    print("  3. '步骤2' - 生成会议内容")
    print("  4. '步骤3' - 格式化内容")
    print("  5. '步骤4' - 生成音频")
    print("  6. '状态' - 查看工作流状态")
    print("  7. '文件' - 列出生成的文件")
    print("  8. '完整' - 执行完整工作流")
    print("  9. '帮助' - 显示此帮助信息")
    print("  10. '退出' - 退出程序")
    
    while True:
        try:
            command = input("\n🤖 请输入命令: ").strip().lower()
            
            if command in ['退出', 'exit', 'quit']:
                print("👋 再见！")
                break
            elif command == '启动':
                print(demo.start_workflow())
            elif command == '步骤1':
                print(demo.step_1_create_patterns())
            elif command == '步骤2':
                print(demo.step_2_generate_content())
            elif command == '步骤3':
                print(demo.step_3_format_content())
            elif command == '步骤4':
                print(demo.step_4_generate_audio())
            elif command == '状态':
                print(demo.get_status())
            elif command == '文件':
                print(demo.list_files())
            elif command == '完整':
                demo.run_complete_workflow()
            elif command in ['帮助', 'help', '?']:
                print("\n📋 可用命令:")
                print("  1. '启动' - 启动工作流")
                print("  2. '步骤1' - 创建会议模式")
                print("  3. '步骤2' - 生成会议内容")
                print("  4. '步骤3' - 格式化内容")
                print("  5. '步骤4' - 生成音频")
                print("  6. '状态' - 查看工作流状态")
                print("  7. '文件' - 列出生成的文件")
                print("  8. '完整' - 执行完整工作流")
                print("  9. '帮助' - 显示此帮助信息")
                print("  10. '退出' - 退出程序")
            else:
                print("❌ 未知命令，请输入 '帮助' 查看可用命令")
                
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 错误: {e}")

if __name__ == "__main__":
    main() 