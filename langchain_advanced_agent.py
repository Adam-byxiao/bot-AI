#!/usr/bin/env python3
"""
高级LangChain会议测试Agent
支持智能工作流、状态管理和多步骤任务
增强聊天功能和自然语言理解
"""

import os
import json
import time
import re
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple
from enum import Enum
from dotenv import load_dotenv

from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import BaseMessage, HumanMessage, AIMessage
from langchain.tools import BaseTool, tool
from langchain.memory import ConversationBufferMemory
from langchain.callbacks import StreamingStdOutCallbackHandler
from pydantic import BaseModel, Field

# 加载环境变量
load_dotenv()

class WorkflowState(Enum):
    """工作流状态枚举"""
    IDLE = "idle"
    CREATING_PATTERNS = "creating_patterns"
    GENERATING_CONTENT = "generating_content"
    FORMATTING_CONTENT = "formatting_content"
    GENERATING_AUDIO = "generating_audio"
    COMPLETED = "completed"
    ERROR = "error"

class UserIntent(Enum):
    """用户意图枚举"""
    START_WORKFLOW = "start_workflow"
    CHECK_STATUS = "check_status"
    CREATE_PATTERNS = "create_patterns"
    GENERATE_CONTENT = "generate_content"
    FORMAT_CONTENT = "format_content"
    GENERATE_AUDIO = "generate_audio"
    ANALYZE_CONTENT = "analyze_content"
    EXPORT_REPORT = "export_report"
    LIST_FILES = "list_files"
    HELP = "help"
    UNKNOWN = "unknown"

class MeetingWorkflow(BaseModel):
    """会议工作流数据模型"""
    state: WorkflowState = Field(default=WorkflowState.IDLE)
    current_step: str = Field(default="")
    total_steps: int = Field(default=0)
    completed_steps: int = Field(default=0)
    errors: List[str] = Field(default_factory=list)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None

class AdvancedMeetingAgent:
    """高级会议测试Agent"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7,
            api_key=os.getenv("OPENAI_API_KEY"),
            streaming=True,
            callbacks=[StreamingStdOutCallbackHandler()]
        )
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        self.workflow = MeetingWorkflow()
        self.tools = self._create_advanced_tools()
        self.agent = self._create_advanced_agent()
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True
        )
        
        # 确保输出目录存在
        os.makedirs("meeting_content", exist_ok=True)
        os.makedirs("meeting_audio", exist_ok=True)
        
        # 用户偏好和上下文
        self.user_preferences = {
            "preferred_workflow_type": "full",
            "last_used_tools": [],
            "common_requests": []
        }
    
    def _create_advanced_tools(self) -> List[BaseTool]:
        """创建高级工具集"""
        return [
            self._create_workflow_tool(),
            self._create_meeting_patterns_tool(),
            self._create_generate_meeting_content_tool(),
            self._create_format_meeting_content_tool(),
            self._create_generate_audio_tool(),
            self._create_analyze_content_tool(),
            self._create_export_report_tool(),
            self._create_list_files_tool(),
            self._create_intent_recognition_tool(),
            self._create_context_analysis_tool(),
            self._create_personalized_suggestion_tool(),
            self._create_chat_understanding_tool(),
            self._create_smart_workflow_tool()
        ]
    
    @tool
    def start_workflow(self, workflow_type: str = "full") -> str:
        """启动工作流"""
        try:
            self.workflow = MeetingWorkflow(
                state=WorkflowState.IDLE,
                start_time=datetime.now()
            )
            
            if workflow_type == "full":
                self.workflow.total_steps = 4
                return "🚀 已启动完整工作流 (4个步骤)"
            elif workflow_type == "content_only":
                self.workflow.total_steps = 2
                return "🚀 已启动内容生成工作流 (2个步骤)"
            else:
                return "❌ 未知的工作流类型"
                
        except Exception as e:
            return f"❌ 启动工作流失败: {e}"
    
    @tool
    def get_workflow_status(self) -> str:
        """获取工作流状态"""
        status = f"""
📊 工作流状态报告
{'='*40}
状态: {self.workflow.state.value}
当前步骤: {self.workflow.current_step}
进度: {self.workflow.completed_steps}/{self.workflow.total_steps}
开始时间: {self.workflow.start_time}
错误数量: {len(self.workflow.errors)}
"""
        
        if self.workflow.errors:
            status += "\n❌ 错误列表:\n"
            for error in self.workflow.errors:
                status += f"  - {error}\n"
        
        return status
    
    @tool
    def create_meeting_patterns(self) -> str:
        """创建会议模式定义文件"""
        try:
            self.workflow.state = WorkflowState.CREATING_PATTERNS
            self.workflow.current_step = "创建会议模式"
            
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
            
            self.workflow.completed_steps += 1
            return f"✅ 已创建 {len(meeting_patterns)} 个会议模式定义"
            
        except Exception as e:
            self.workflow.errors.append(f"创建会议模式失败: {e}")
            self.workflow.state = WorkflowState.ERROR
            return f"❌ 创建会议模式失败: {e}"
    
    @tool
    def generate_meeting_content(self, meeting_type: str = "all") -> str:
        """生成会议对话内容"""
        try:
            self.workflow.state = WorkflowState.GENERATING_CONTENT
            self.workflow.current_step = "生成会议内容"
            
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
            
            self.workflow.completed_steps += 1
            return f"✅ 已生成 {generated_count} 个会议对话内容"
            
        except Exception as e:
            self.workflow.errors.append(f"生成会议内容失败: {e}")
            self.workflow.state = WorkflowState.ERROR
            return f"❌ 生成会议内容失败: {e}"
    
    @tool
    def format_meeting_content(self) -> str:
        """格式化会议内容为易读文本"""
        try:
            self.workflow.state = WorkflowState.FORMATTING_CONTENT
            self.workflow.current_step = "格式化内容"
            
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
            
            self.workflow.completed_steps += 1
            return f"✅ 已格式化 {formatted_count} 个会议内容"
            
        except Exception as e:
            self.workflow.errors.append(f"格式化会议内容失败: {e}")
            self.workflow.state = WorkflowState.ERROR
            return f"❌ 格式化会议内容失败: {e}"
    
    @tool
    def generate_audio_files(self, simulation_mode: bool = True) -> str:
        """生成会议音频文件"""
        try:
            self.workflow.state = WorkflowState.GENERATING_AUDIO
            self.workflow.current_step = "生成音频"
            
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
            
            self.workflow.completed_steps += 1
            self.workflow.state = WorkflowState.COMPLETED
            self.workflow.end_time = datetime.now()
            
            return f"✅ 已生成 {generated_count} 个音频文件"
            
        except Exception as e:
            self.workflow.errors.append(f"生成音频文件失败: {e}")
            self.workflow.state = WorkflowState.ERROR
            return f"❌ 生成音频文件失败: {e}"
    
    @tool
    def analyze_content(self) -> str:
        """分析生成的会议内容"""
        try:
            analysis_results = []
            
            # 分析会议模式
            with open("meeting_content/meeting_patterns.json", "r", encoding="utf-8") as f:
                patterns = json.load(f)
                analysis_results.append(f"📊 会议模式分析:")
                analysis_results.append(f"  - 总模式数: {len(patterns)}")
                analysis_results.append(f"  - 平均时长: {self._calculate_average_duration(patterns)}")
                analysis_results.append(f"  - 参与人数范围: {self._get_participant_range(patterns)}")
            
            # 分析生成的内容
            meeting_files = [f for f in os.listdir("meeting_content") if f.endswith("_meeting.json")]
            if meeting_files:
                total_conversations = 0
                total_speakers = set()
                
                for file in meeting_files:
                    with open(f"meeting_content/{file}", "r", encoding="utf-8") as f:
                        data = json.load(f)
                        conversations = data.get("conversation", [])
                        total_conversations += len(conversations)
                        
                        for conv in conversations:
                            total_speakers.add(conv.get("speaker", ""))
                
                analysis_results.append(f"\n📈 内容分析:")
                analysis_results.append(f"  - 生成会议数: {len(meeting_files)}")
                analysis_results.append(f"  - 总对话轮次: {total_conversations}")
                analysis_results.append(f"  - 参与角色数: {len(total_speakers)}")
                analysis_results.append(f"  - 平均对话轮次: {total_conversations/len(meeting_files):.1f}")
            
            return "\n".join(analysis_results)
            
        except Exception as e:
            return f"❌ 分析内容失败: {e}"
    
    @tool
    def export_report(self, report_type: str = "summary") -> str:
        """导出报告"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if report_type == "summary":
                filename = f"meeting_content/report_summary_{timestamp}.txt"
                content = self._generate_summary_report()
            elif report_type == "detailed":
                filename = f"meeting_content/report_detailed_{timestamp}.json"
                content = self._generate_detailed_report()
            else:
                return "❌ 未知的报告类型"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(content)
            
            return f"✅ 报告已导出到: {filename}"
            
        except Exception as e:
            return f"❌ 导出报告失败: {e}"
    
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
    
    def _create_intent_recognition_tool(self) -> BaseTool:
        """创建意图识别工具"""
        return self.understand_user_intent
    
    def _create_context_analysis_tool(self) -> BaseTool:
        """创建上下文分析工具"""
        return self.analyze_conversation_context
    
    def _create_personalized_suggestion_tool(self) -> BaseTool:
        """创建个性化建议工具"""
        return self.provide_personalized_suggestions
    
    def _create_chat_understanding_tool(self) -> BaseTool:
        """创建聊天理解工具"""
        return self.understand_user_intent
    
    def _create_smart_workflow_tool(self) -> BaseTool:
        """创建智能工作流工具"""
        return self.smart_workflow_execution
    
    def _create_advanced_agent(self):
        """创建高级Agent"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", """你是一个智能会议测试助手，专门负责管理会议测试工作流。

你的核心能力包括：
1. **智能对话理解** - 理解用户的自然语言指令和意图
2. **上下文感知** - 记住之前的对话历史，提供连贯的响应
3. **动态工具选择** - 根据用户需求智能选择合适的工具
4. **状态管理** - 跟踪工作流状态，提供实时反馈
5. **错误恢复** - 智能处理异常情况，提供解决方案
6. **个性化建议** - 根据用户历史提供个性化建议

可用工具：
- understand_user_intent: 理解用户意图和需求
- analyze_conversation_context: 分析对话上下文和用户偏好
- provide_personalized_suggestions: 提供个性化建议
- smart_workflow_execution: 智能工作流执行
- start_workflow: 启动工作流
- get_workflow_status: 获取工作流状态
- create_meeting_patterns: 创建会议模式定义
- generate_meeting_content: 生成会议对话内容
- format_meeting_content: 格式化会议内容
- generate_audio_files: 生成音频文件
- analyze_content: 分析生成的内容
- export_report: 导出报告
- list_generated_files: 列出生成的文件

聊天指导原则：
1. **自然语言理解** - 用户可以用自然语言表达需求，如"我想创建一个会议测试"、"帮我生成一些会议内容"
2. **上下文感知** - 记住用户之前的操作和偏好，提供连贯的对话体验
3. **智能推断** - 当用户表达不明确时，主动询问或提供建议
4. **友好交互** - 使用友好的语气，提供清晰的反馈和指导
5. **错误处理** - 当出现错误时，提供解决方案和建议

示例对话：
用户: "我想创建一个新的会议模式"
助手: 我理解您想要创建新的会议模式。让我为您启动工作流并创建会议模式定义。
[执行 start_workflow 和 create_meeting_patterns]

用户: "现在生成一些会议内容"
助手: 好的，我将为您生成会议对话内容。让我先检查当前状态，然后生成内容。
[执行 get_workflow_status 和 generate_meeting_content]

用户: "帮我分析一下生成的内容质量"
助手: 我来分析一下生成的内容质量。让我检查生成的文件并进行详细分析。
[执行 analyze_content]

用户: "我想看看生成了什么文件"
助手: 我来为您列出所有生成的文件，让您了解当前的工作成果。
[执行 list_generated_files]

请根据用户的自然语言指令，智能地选择合适的工具来完成任务。支持复杂的多步骤工作流和状态管理。"""),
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
    
    def _calculate_average_duration(self, patterns: List[Dict]) -> str:
        """计算平均时长"""
        total_minutes = 0
        count = 0
        
        for pattern in patterns:
            duration = pattern.get('typical_duration', '')
            if '分钟' in duration:
                try:
                    minutes = int(duration.split('分钟')[0].split('-')[-1])
                    total_minutes += minutes
                    count += 1
                except:
                    pass
        
        if count > 0:
            avg_minutes = total_minutes / count
            return f"{avg_minutes:.0f}分钟"
        return "未知"
    
    def _get_participant_range(self, patterns: List[Dict]) -> str:
        """获取参与人数范围"""
        min_participants = float('inf')
        max_participants = 0
        
        for pattern in patterns:
            participants = pattern.get('participants', '')
            if '-' in participants and '人' in participants:
                try:
                    parts = participants.split('人')[0].split('-')
                    min_p = int(parts[0])
                    max_p = int(parts[1])
                    min_participants = min(min_participants, min_p)
                    max_participants = max(max_participants, max_p)
                except:
                    pass
        
        if min_participants != float('inf') and max_participants > 0:
            return f"{min_participants}-{max_participants}人"
        return "未知"
    
    def _generate_summary_report(self) -> str:
        """生成汇总报告"""
        return f"""会议测试工具汇总报告
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

工作流状态: {self.workflow.state.value}
完成步骤: {self.workflow.completed_steps}/{self.workflow.total_steps}
开始时间: {self.workflow.start_time}
结束时间: {self.workflow.end_time}

错误数量: {len(self.workflow.errors)}
"""
    
    def _generate_detailed_report(self) -> str:
        """生成详细报告"""
        report = {
            "workflow": {
                "state": self.workflow.state.value,
                "current_step": self.workflow.current_step,
                "total_steps": self.workflow.total_steps,
                "completed_steps": self.workflow.completed_steps,
                "start_time": self.workflow.start_time.isoformat() if self.workflow.start_time else None,
                "end_time": self.workflow.end_time.isoformat() if self.workflow.end_time else None,
                "errors": self.workflow.errors
            },
            "files": {
                "meeting_content": len(os.listdir("meeting_content")) if os.path.exists("meeting_content") else 0,
                "audio_files": len([f for f in os.listdir("meeting_audio") if f.endswith('.mp3')]) if os.path.exists("meeting_audio") else 0
            },
            "generated_at": datetime.now().isoformat()
        }
        
        return json.dumps(report, ensure_ascii=False, indent=2)
    
    def run(self, user_input: str) -> str:
        """运行Agent"""
        try:
            # 首先进行意图识别和上下文分析
            intent_result = self.understand_user_intent(user_input)
            intent_data = json.loads(intent_result)
            
            # 更新用户偏好
            self._update_user_preferences(user_input, intent_data)
            
            # 获取对话历史
            chat_history = self.memory.chat_memory.messages if hasattr(self.memory, 'chat_memory') else []
            history_texts = [msg.content for msg in chat_history if hasattr(msg, 'content')]
            
            # 分析上下文
            context_result = self.analyze_conversation_context(user_input, history_texts)
            context_data = json.loads(context_result)
            
            # 根据意图和上下文选择执行策略
            primary_intent = intent_data.get("primary_intent")
            
            if primary_intent == UserIntent.UNKNOWN.value:
                # 尝试智能推断
                if any(keyword in user_input.lower() for keyword in ["会议", "测试", "工作流"]):
                    return self.smart_workflow_execution(user_input)
                else:
                    # 提供帮助和建议
                    suggestions = self.provide_personalized_suggestions(user_input)
                    return f"🤔 我理解您想要：{user_input}\n\n💡 建议：\n{suggestions}"
            
            # 执行Agent
            result = self.agent_executor.invoke({"input": user_input})
            
            # 添加个性化建议
            if result.get("output"):
                suggestions = self.provide_personalized_suggestions(user_input)
                if suggestions and "💡" in suggestions:
                    result["output"] += f"\n\n{suggestions}"
            
            return result["output"]
            
        except Exception as e:
            # 错误处理和恢复
            error_msg = f"❌ Agent执行失败: {e}"
            
            # 尝试提供恢复建议
            try:
                suggestions = self.provide_personalized_suggestions("错误恢复")
                if suggestions:
                    error_msg += f"\n\n💡 恢复建议：\n{suggestions}"
            except:
                pass
            
            return error_msg
    
    def _update_user_preferences(self, user_input: str, intent_data: Dict) -> None:
        """更新用户偏好"""
        try:
            # 更新最后使用的工具
            primary_intent = intent_data.get("primary_intent")
            if primary_intent and primary_intent != UserIntent.UNKNOWN.value:
                self.user_preferences["last_used_tools"].append(primary_intent)
                # 保持最近10个工具
                self.user_preferences["last_used_tools"] = self.user_preferences["last_used_tools"][-10:]
            
            # 更新常见请求
            if user_input not in self.user_preferences["common_requests"]:
                self.user_preferences["common_requests"].append(user_input)
                # 保持最近20个请求
                self.user_preferences["common_requests"] = self.user_preferences["common_requests"][-20:]
            
            # 更新工作流偏好
            extracted_info = intent_data.get("extracted_info", {})
            if extracted_info.get("workflow_type"):
                self.user_preferences["preferred_workflow_type"] = extracted_info["workflow_type"]
                
        except Exception as e:
            # 静默处理偏好更新错误
            pass

def main():
    """主函数"""
    print("🤖 高级LangChain会议测试Agent")
    print("=" * 50)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ 警告: 未设置OPENAI_API_KEY环境变量")
        print("💡 提示: 创建.env文件并添加 OPENAI_API_KEY=your_key_here")
    
    # 创建Agent
    agent = AdvancedMeetingAgent()
    
    print("\n🎯 智能聊天Agent已准备就绪！")
    print("💬 支持自然语言对话，例如：")
    print("  - '我想创建一个会议测试'")
    print("  - '帮我生成一些会议内容'")
    print("  - '现在格式化一下内容'")
    print("  - '生成音频文件'")
    print("  - '分析一下生成的内容'")
    print("  - '导出报告'")
    print("  - '查看生成的文件'")
    print("  - '现在状态怎么样？'")
    print("  - '帮我完成整个流程'")
    print("  - '有什么建议吗？'")
    print("\n📋 传统命令仍然支持：")
    print("  - '启动工作流' - 启动完整测试工作流")
    print("  - '查看状态' - 查看当前工作流状态")
    print("  - '创建会议模式' - 生成会议模式定义")
    print("  - '生成会议内容' - 生成会议对话内容")
    print("  - '格式化内容' - 格式化会议内容")
    print("  - '生成音频' - 生成音频文件")
    print("  - '分析内容' - 分析生成的内容")
    print("  - '导出报告' - 导出详细报告")
    print("  - '列出文件' - 查看生成的文件")
    print("  - '完整流程' - 执行完整的测试流程")
    print("  - '退出' - 退出程序")
    
    print("\n🚀 新功能：")
    print("  - 智能意图识别")
    print("  - 上下文感知对话")
    print("  - 个性化建议")
    print("  - 错误恢复机制")
    print("  - 用户偏好学习")
    
    while True:
        try:
            user_input = input("\n💬 请输入您的需求: ").strip()
            
            if user_input.lower() in ['退出', 'exit', 'quit', 'bye']:
                print("👋 再见！感谢使用智能会议测试Agent！")
                break
            
            if not user_input:
                continue
            
            print(f"\n🔄 正在处理您的请求...")
            result = agent.run(user_input)
            print(f"\n🤖 回复: {result}")
            
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 错误: {e}")
            print("💡 建议：请检查网络连接和API密钥设置")

if __name__ == "__main__":
    main() 