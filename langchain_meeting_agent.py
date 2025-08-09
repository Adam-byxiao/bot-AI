#!/usr/bin/env python3
"""
基于LangChain的会议测试Agent
使用Agent工作流来管理会议测试流程
"""

import os
import json
import time
from datetime import datetime
from typing import List, Dict, Any
from dotenv import load_dotenv

from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import BaseMessage, HumanMessage, AIMessage
from langchain.tools import BaseTool, tool
from langchain.memory import ConversationBufferMemory
from pydantic import BaseModel, Field

# 加载环境变量
load_dotenv()

class MeetingPattern(BaseModel):
    """会议模式数据模型"""
    id: str = Field(description="会议模式ID")
    name: str = Field(description="会议名称")
    description: str = Field(description="会议描述")
    typical_duration: str = Field(description="典型时长")
    participants: str = Field(description="参与人数")
    key_topics: List[str] = Field(description="关键话题")

class MeetingContent(BaseModel):
    """会议内容数据模型"""
    meeting_info: Dict[str, Any] = Field(description="会议信息")
    conversation: List[Dict[str, str]] = Field(description="对话内容")

class MeetingTestAgent:
    """会议测试Agent主类"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7,
            api_key=os.getenv("OPENAI_API_KEY")
        )
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        self.tools = self._create_tools()
        self.agent = self._create_agent()
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True
        )
        
        # 确保输出目录存在
        os.makedirs("meeting_content", exist_ok=True)
        os.makedirs("meeting_audio", exist_ok=True)
    
    def _create_tools(self) -> List[BaseTool]:
        """创建工具集"""
        return [
            self._create_meeting_patterns_tool(),
            self._create_generate_meeting_content_tool(),
            self._create_format_meeting_content_tool(),
            self._create_generate_audio_tool(),
            self._create_list_files_tool()
        ]
    
    @tool
    def create_meeting_patterns(self) -> str:
        """创建会议模式定义文件"""
        meeting_patterns = [
            {
                "id": "daily_standup",
                "name": "每日站会",
                "description": "团队成员每日快速同步工作进度和遇到的问题",
                "typical_duration": "15-30分钟",
                "participants": "3-8人",
                "key_topics": ["昨日完成", "今日计划", "遇到的阻碍"]
            },
            {
                "id": "project_review",
                "name": "项目评审会",
                "description": "对项目进展进行阶段性评审和讨论",
                "typical_duration": "60-90分钟",
                "participants": "5-12人",
                "key_topics": ["项目进度", "风险评估", "资源分配", "下一步计划"]
            },
            {
                "id": "brainstorming",
                "name": "头脑风暴会",
                "description": "团队集思广益，讨论新想法和解决方案",
                "typical_duration": "45-60分钟",
                "participants": "4-10人",
                "key_topics": ["问题分析", "创意提出", "方案讨论", "可行性评估"]
            },
            {
                "id": "client_meeting",
                "name": "客户会议",
                "description": "与客户进行需求讨论、方案展示或项目汇报",
                "typical_duration": "60-120分钟",
                "participants": "3-8人",
                "key_topics": ["需求确认", "方案展示", "问题解答", "后续安排"]
            },
            {
                "id": "technical_discussion",
                "name": "技术讨论会",
                "description": "技术团队讨论技术方案、架构设计或技术难题",
                "typical_duration": "45-90分钟",
                "participants": "3-8人",
                "key_topics": ["技术方案", "架构设计", "技术选型", "实现细节"]
            },
            {
                "id": "planning_meeting",
                "name": "规划会议",
                "description": "制定项目计划、目标设定或战略规划",
                "typical_duration": "90-180分钟",
                "participants": "5-15人",
                "key_topics": ["目标设定", "计划制定", "资源分配", "时间安排"]
            },
            {
                "id": "retrospective",
                "name": "回顾会议",
                "description": "项目结束后进行经验总结和教训学习",
                "typical_duration": "60-90分钟",
                "participants": "4-10人",
                "key_topics": ["成功经验", "问题分析", "改进建议", "行动计划"]
            },
            {
                "id": "training_session",
                "name": "培训会议",
                "description": "团队成员技能培训或知识分享",
                "typical_duration": "60-120分钟",
                "participants": "5-20人",
                "key_topics": ["知识讲解", "技能演示", "互动讨论", "实践练习"]
            }
        ]
        
        # 保存到文件
        with open("meeting_content/meeting_patterns.json", "w", encoding="utf-8") as f:
            json.dump(meeting_patterns, f, ensure_ascii=False, indent=2)
        
        return f"✅ 已创建 {len(meeting_patterns)} 个会议模式定义"
    
    @tool
    def generate_meeting_content(self, meeting_type: str = "all") -> str:
        """生成会议对话内容"""
        try:
            # 读取会议模式
            with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
                meeting_patterns = json.load(f)
            
            generated_count = 0
            
            for pattern in meeting_patterns:
                if meeting_type != "all" and pattern["id"] != meeting_type:
                    continue
                
                # 生成示例会议内容
                meeting_data = self._generate_sample_meeting_data(pattern)
                
                # 保存到文件
                filename = f"meeting_content/{pattern['id']}_meeting.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(meeting_data, f, ensure_ascii=False, indent=2)
                
                generated_count += 1
            
            return f"✅ 已生成 {generated_count} 个会议对话内容"
            
        except Exception as e:
            return f"❌ 生成会议内容失败: {e}"
    
    @tool
    def format_meeting_content(self) -> str:
        """格式化会议内容为易读文本"""
        try:
            # 读取会议模式
            with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
                meeting_patterns = json.load(f)
            
            formatted_count = 0
            
            for pattern in meeting_patterns:
                meeting_file = f"meeting_content/{pattern['id']}_meeting.json"
                
                if os.path.exists(meeting_file):
                    # 读取会议数据
                    with open(meeting_file, "r", encoding="utf-8") as f:
                        meeting_data = json.load(f)
                    
                    # 创建格式化内容
                    formatted_content = self._format_meeting_content(meeting_data, pattern)
                    
                    # 保存格式化内容
                    formatted_file = f"meeting_content/{pattern['id']}_formatted.txt"
                    with open(formatted_file, "w", encoding="utf-8") as f:
                        f.write(formatted_content)
                    
                    formatted_count += 1
            
            # 创建汇总文件
            self._create_summary_file(meeting_patterns)
            
            return f"✅ 已格式化 {formatted_count} 个会议内容"
            
        except Exception as e:
            return f"❌ 格式化会议内容失败: {e}"
    
    @tool
    def generate_audio_files(self, simulation_mode: bool = True) -> str:
        """生成会议音频文件"""
        try:
            # 查找所有会议JSON文件
            meeting_files = []
            for file in os.listdir("meeting_content"):
                if file.endswith("_meeting.json"):
                    meeting_files.append(f"meeting_content/{file}")
            
            if not meeting_files:
                return "❌ 未找到会议文件，请先生成会议内容"
            
            generated_count = 0
            
            for meeting_file in meeting_files:
                # 读取会议数据
                with open(meeting_file, "r", encoding="utf-8") as f:
                    meeting_data = json.load(f)
                
                conversation = meeting_data.get("conversation", [])
                
                for dialogue in conversation:
                    speaker = dialogue.get('speaker', '未知')
                    content = dialogue.get('content', '')
                    timestamp = dialogue.get('timestamp', 'unknown')
                    
                    if simulation_mode:
                        # 创建模拟音频文件
                        safe_speaker = speaker.replace(" ", "_")
                        safe_timestamp = timestamp.replace(":", "_").replace(" ", "_")
                        filename = f"meeting_audio/{safe_speaker}_{safe_timestamp}.mp3"
                        
                        with open(filename, "wb") as f:
                            f.write(b"# Simulation audio file")
                        
                        generated_count += 1
                    else:
                        # 这里可以集成真实的音频生成API
                        pass
            
            return f"✅ 已生成 {generated_count} 个音频文件"
            
        except Exception as e:
            return f"❌ 生成音频文件失败: {e}"
    
    @tool
    def list_generated_files(self) -> str:
        """列出所有生成的文件"""
        try:
            result = []
            
            # 会议内容文件
            if os.path.exists("meeting_content"):
                files = os.listdir("meeting_content")
                result.append(f"📂 meeting_content/ 文件夹: {len(files)} 个文件")
                for file in sorted(files):
                    file_path = f"meeting_content/{file}"
                    if os.path.isfile(file_path):
                        file_size = os.path.getsize(file_path)
                        result.append(f"  📄 {file} ({file_size} bytes)")
            
            # 音频文件
            if os.path.exists("meeting_audio"):
                audio_files = [f for f in os.listdir("meeting_audio") if f.endswith('.mp3')]
                result.append(f"\n📂 meeting_audio/ 文件夹: {len(audio_files)} 个音频文件")
                for file in sorted(audio_files):
                    file_path = f"meeting_audio/{file}"
                    file_size = os.path.getsize(file_path)
                    result.append(f"  🎤 {file} ({file_size} bytes)")
            
            return "\n".join(result)
            
        except Exception as e:
            return f"❌ 列出文件失败: {e}"
    
    def _create_agent(self):
        """创建Agent"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", """你是一个智能会议测试助手，专门负责生成和管理会议测试数据。

            你的主要职责包括：
            1. 创建会议模式定义
            2. 生成会议对话内容
            3. 格式化会议内容
            4. 生成音频文件
            5. 管理文件结构
            
            请根据用户的需求，选择合适的工具来完成任务。"""),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        return create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
    
    def _generate_sample_meeting_data(self, pattern: Dict) -> Dict:
        """生成示例会议数据"""
        if pattern['id'] == 'daily_standup':
            return {
                "meeting_info": {
                    "type": pattern['name'],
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
        else:
            return {
                "meeting_info": {
                    "type": pattern['name'],
                    "title": f"{pattern['name']} - 示例会议",
                    "participants": ["主持人", "参与者A", "参与者B", "参与者C"],
                    "duration": pattern['typical_duration']
                },
                "conversation": [
                    {"speaker": "主持人", "content": f"欢迎大家参加今天的{pattern['name']}。", "timestamp": "开始"},
                    {"speaker": "参与者A", "content": "我想分享一下我的想法。", "timestamp": "讨论中"},
                    {"speaker": "参与者B", "content": "这个想法很有价值，我建议我们可以这样实施。", "timestamp": "讨论中"},
                    {"speaker": "参与者C", "content": "我同意这个方案，我们可以开始执行了。", "timestamp": "讨论中"},
                    {"speaker": "主持人", "content": "好的，今天的会议就到这里，感谢大家的参与。", "timestamp": "结束"}
                ]
            }
    
    def _format_meeting_content(self, meeting_data: Dict, pattern: Dict) -> str:
        """格式化会议内容"""
        meeting_info = meeting_data.get("meeting_info", {})
        conversation = meeting_data.get("conversation", [])
        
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
        
        for dialogue in conversation:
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
    
    def _create_summary_file(self, meeting_patterns: List[Dict]) -> None:
        """创建会议内容汇总文件"""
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
    
    def run(self, user_input: str) -> str:
        """运行Agent"""
        try:
            result = self.agent_executor.invoke({"input": user_input})
            return result["output"]
        except Exception as e:
            return f"❌ Agent执行失败: {e}"

def main():
    """主函数"""
    print("🤖 LangChain会议测试Agent")
    print("=" * 50)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ 警告: 未设置OPENAI_API_KEY环境变量")
        print("💡 提示: 创建.env文件并添加 OPENAI_API_KEY=your_key_here")
    
    # 创建Agent
    agent = MeetingTestAgent()
    
    print("\n🎯 Agent已准备就绪！")
    print("📋 可用命令:")
    print("  - '创建会议模式' - 生成会议模式定义")
    print("  - '生成会议内容' - 生成会议对话内容")
    print("  - '格式化内容' - 格式化会议内容")
    print("  - '生成音频' - 生成音频文件")
    print("  - '列出文件' - 查看生成的文件")
    print("  - '完整流程' - 执行完整的测试流程")
    print("  - '退出' - 退出程序")
    
    while True:
        try:
            user_input = input("\n🤖 请输入命令: ").strip()
            
            if user_input.lower() in ['退出', 'exit', 'quit']:
                print("👋 再见！")
                break
            
            if not user_input:
                continue
            
            print(f"\n🔄 正在处理: {user_input}")
            result = agent.run(user_input)
            print(f"\n📤 结果: {result}")
            
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 错误: {e}")

if __name__ == "__main__":
    main()