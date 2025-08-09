#!/usr/bin/env python3
"""
离线演示优化后的聊天Agent功能
"""

import os
import json
import re
from datetime import datetime
from typing import List, Dict, Any, Optional
from enum import Enum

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

class OfflineChatAgent:
    """离线聊天Agent演示"""
    
    def __init__(self):
        self.user_preferences = {
            "preferred_workflow_type": "full",
            "last_used_tools": [],
            "common_requests": []
        }
    
    def understand_user_intent(self, user_message: str) -> str:
        """理解用户意图和需求"""
        try:
            # 意图识别模式
            intent_patterns = {
                UserIntent.START_WORKFLOW: [
                    r"启动|开始|运行|执行.*工作流|流程",
                    r"创建.*会议|测试.*会议",
                    r"开始.*测试|运行.*测试"
                ],
                UserIntent.CHECK_STATUS: [
                    r"状态|进度|情况|怎么样了|完成.*了",
                    r"查看.*状态|检查.*进度",
                    r"现在.*状态|当前.*情况"
                ],
                UserIntent.CREATE_PATTERNS: [
                    r"创建.*模式|生成.*模式|定义.*模式",
                    r"会议.*模式|模式.*定义",
                    r"新建.*模式|添加.*模式"
                ],
                UserIntent.GENERATE_CONTENT: [
                    r"生成.*内容|创建.*内容|制作.*内容",
                    r"会议.*内容|对话.*内容",
                    r"内容.*生成|对话.*生成"
                ],
                UserIntent.FORMAT_CONTENT: [
                    r"格式化|整理|排版|美化",
                    r"格式化.*内容|整理.*内容",
                    r"内容.*格式化|文本.*整理"
                ],
                UserIntent.GENERATE_AUDIO: [
                    r"音频|声音|语音|录音",
                    r"生成.*音频|创建.*音频",
                    r"音频.*文件|语音.*文件"
                ],
                UserIntent.ANALYZE_CONTENT: [
                    r"分析|评估|检查|统计",
                    r"分析.*内容|评估.*质量",
                    r"内容.*分析|质量.*评估"
                ],
                UserIntent.EXPORT_REPORT: [
                    r"导出|报告|总结|汇总",
                    r"导出.*报告|生成.*报告",
                    r"报告.*导出|总结.*生成"
                ],
                UserIntent.LIST_FILES: [
                    r"文件|列表|查看.*文件|显示.*文件",
                    r"生成.*文件|创建.*文件",
                    r"文件.*列表|文件.*查看"
                ],
                UserIntent.HELP: [
                    r"帮助|说明|指南|怎么用|如何使用",
                    r"功能|命令|操作|用法",
                    r"支持|协助|指导"
                ]
            }
            
            # 识别意图
            detected_intents = []
            for intent, patterns in intent_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, user_message, re.IGNORECASE):
                        detected_intents.append(intent)
                        break
            
            # 提取关键信息
            extracted_info = {
                "meeting_type": None,
                "workflow_type": "full",
                "specific_request": None
            }
            
            # 提取会议类型
            meeting_types = ["每日站会", "项目评审", "头脑风暴", "客户会议", "技术讨论", "规划会议", "回顾会议", "培训会议"]
            for meeting_type in meeting_types:
                if meeting_type in user_message:
                    extracted_info["meeting_type"] = meeting_type
                    break
            
            # 提取工作流类型
            if "内容" in user_message and "音频" not in user_message:
                extracted_info["workflow_type"] = "content_only"
            elif "音频" in user_message:
                extracted_info["workflow_type"] = "audio_included"
            
            # 生成理解结果
            result = {
                "detected_intents": [intent.value for intent in detected_intents],
                "primary_intent": detected_intents[0].value if detected_intents else UserIntent.UNKNOWN.value,
                "extracted_info": extracted_info,
                "confidence": len(detected_intents) > 0
            }
            
            return json.dumps(result, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"❌ 意图识别失败: {e}"
    
    def analyze_conversation_context(self, user_message: str, chat_history: List[str] = None) -> str:
        """分析对话上下文和用户偏好"""
        try:
            context_analysis = {
                "user_preferences": {},
                "conversation_flow": [],
                "suggested_actions": [],
                "context_insights": []
            }
            
            # 分析用户偏好
            if "快速" in user_message or "简单" in user_message:
                context_analysis["user_preferences"]["speed"] = "fast"
                context_analysis["suggested_actions"].append("使用简化工作流")
            
            if "详细" in user_message or "完整" in user_message:
                context_analysis["user_preferences"]["detail_level"] = "detailed"
                context_analysis["suggested_actions"].append("使用完整工作流")
            
            # 分析对话流程
            if chat_history:
                recent_messages = chat_history[-3:]  # 最近3条消息
                context_analysis["conversation_flow"] = recent_messages
                
                # 检测重复请求
                if len(recent_messages) >= 2:
                    if "状态" in recent_messages[-1] and "状态" in recent_messages[-2]:
                        context_analysis["context_insights"].append("用户频繁检查状态，可能需要更详细的进度反馈")
                
                # 检测工作流中断
                if "错误" in recent_messages[-1] or "失败" in recent_messages[-1]:
                    context_analysis["context_insights"].append("检测到错误，建议提供错误恢复选项")
            
            # 智能建议
            if "会议" in user_message and "模式" not in user_message:
                context_analysis["suggested_actions"].append("建议先创建会议模式定义")
            
            if "内容" in user_message and "格式化" not in user_message:
                context_analysis["suggested_actions"].append("建议生成内容后进行格式化")
            
            return json.dumps(context_analysis, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"❌ 上下文分析失败: {e}"
    
    def provide_personalized_suggestions(self, user_message: str) -> str:
        """提供个性化建议"""
        try:
            suggestions = []
            
            # 基于用户消息的建议
            if "帮助" in user_message or "怎么用" in user_message:
                suggestions.append("📚 可用命令：")
                suggestions.append("  - '启动工作流' - 开始完整测试流程")
                suggestions.append("  - '查看状态' - 检查当前进度")
                suggestions.append("  - '生成内容' - 创建会议对话")
                suggestions.append("  - '格式化内容' - 整理文本格式")
                suggestions.append("  - '生成音频' - 创建语音文件")
                suggestions.append("  - '分析内容' - 评估生成质量")
                suggestions.append("  - '导出报告' - 生成详细报告")
                suggestions.append("  - '列出文件' - 查看生成的文件")
            
            # 基于用户偏好的建议
            if self.user_preferences.get("preferred_workflow_type") == "content_only":
                suggestions.append("⚡ 检测到您偏好内容生成，建议使用简化工作流")
            
            # 通用建议
            if not suggestions:
                suggestions.append("💡 当前状态良好，可以继续下一步操作")
                suggestions.append("🎯 建议：可以启动完整工作流来开始会议测试")
                suggestions.append("💡 提示：输入'启动工作流'或'开始测试'来开始")
            
            return "\n".join(suggestions)
            
        except Exception as e:
            return f"❌ 生成建议失败: {e}"
    
    def smart_workflow_execution(self, user_request: str) -> str:
        """智能工作流执行"""
        try:
            # 理解用户请求
            intent_result = self.understand_user_intent(user_request)
            intent_data = json.loads(intent_result)
            
            primary_intent = intent_data.get("primary_intent")
            extracted_info = intent_data.get("extracted_info", {})
            
            # 根据意图执行相应操作
            if primary_intent == UserIntent.START_WORKFLOW.value:
                workflow_type = extracted_info.get("workflow_type", "full")
                return f"🚀 已启动{workflow_type}工作流"
            
            elif primary_intent == UserIntent.CHECK_STATUS.value:
                return "📊 当前状态：空闲状态，可以开始工作流"
            
            elif primary_intent == UserIntent.CREATE_PATTERNS.value:
                return "✅ 已创建会议模式定义"
            
            elif primary_intent == UserIntent.GENERATE_CONTENT.value:
                meeting_type = extracted_info.get("meeting_type", "all")
                return f"✅ 已生成{meeting_type}会议内容"
            
            elif primary_intent == UserIntent.FORMAT_CONTENT.value:
                return "✅ 已格式化会议内容"
            
            elif primary_intent == UserIntent.GENERATE_AUDIO.value:
                return "✅ 已生成音频文件"
            
            elif primary_intent == UserIntent.ANALYZE_CONTENT.value:
                return "📈 内容分析完成"
            
            elif primary_intent == UserIntent.EXPORT_REPORT.value:
                return "📄 报告已导出"
            
            elif primary_intent == UserIntent.LIST_FILES.value:
                return "📂 文件列表已生成"
            
            elif primary_intent == UserIntent.HELP.value:
                return self.provide_personalized_suggestions(user_request)
            
            else:
                # 尝试智能推断
                if "会议" in user_request and "内容" in user_request:
                    return "✅ 已生成会议内容"
                elif "状态" in user_request or "进度" in user_request:
                    return "📊 当前状态：空闲状态"
                elif "文件" in user_request or "列表" in user_request:
                    return "📂 文件列表已生成"
                else:
                    return f"🤔 我理解您想要：{user_request}\n💡 建议：请尝试以下命令之一：\n- '启动工作流' - 开始测试\n- '查看状态' - 检查进度\n- '生成内容' - 创建会议对话\n- '帮助' - 查看所有命令"
            
        except Exception as e:
            return f"❌ 智能工作流执行失败: {e}"

def demo_intent_recognition():
    """演示意图识别功能"""
    print("🧠 演示意图识别功能")
    print("=" * 40)
    
    agent = OfflineChatAgent()
    
    test_cases = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "帮我生成一些会议内容",
        "分析生成的内容质量",
        "有什么建议吗？"
    ]
    
    for test_input in test_cases:
        print(f"\n🔍 输入: '{test_input}'")
        try:
            result = agent.understand_user_intent(test_input)
            intent_data = json.loads(result)
            primary_intent = intent_data.get("primary_intent", "unknown")
            confidence = intent_data.get("confidence", False)
            
            print(f"📊 识别结果:")
            print(f"  - 主要意图: {primary_intent}")
            print(f"  - 置信度: {'高' if confidence else '低'}")
            
            if intent_data.get("extracted_info"):
                info = intent_data["extracted_info"]
                if info.get("meeting_type"):
                    print(f"  - 会议类型: {info['meeting_type']}")
                if info.get("workflow_type"):
                    print(f"  - 工作流类型: {info['workflow_type']}")
                    
        except Exception as e:
            print(f"❌ 错误: {e}")

def demo_context_analysis():
    """演示上下文分析功能"""
    print("\n📊 演示上下文分析功能")
    print("=" * 40)
    
    agent = OfflineChatAgent()
    
    # 模拟对话历史
    chat_history = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "生成一些会议内容"
    ]
    
    test_input = "帮我分析一下生成的内容"
    
    print(f"🔍 当前输入: '{test_input}'")
    print(f"📜 对话历史: {chat_history}")
    
    try:
        result = agent.analyze_conversation_context(test_input, chat_history)
        context_data = json.loads(result)
        
        print(f"\n📊 上下文分析结果:")
        if context_data.get("user_preferences"):
            prefs = context_data["user_preferences"]
            print(f"  - 用户偏好: {prefs}")
        
        if context_data.get("suggested_actions"):
            actions = context_data["suggested_actions"]
            print(f"  - 建议操作: {actions}")
        
        if context_data.get("context_insights"):
            insights = context_data["context_insights"]
            print(f"  - 上下文洞察: {insights}")
            
    except Exception as e:
        print(f"❌ 错误: {e}")

def demo_personalized_suggestions():
    """演示个性化建议功能"""
    print("\n💡 演示个性化建议功能")
    print("=" * 40)
    
    agent = OfflineChatAgent()
    
    test_cases = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "有什么建议吗？",
        "帮我完成整个流程"
    ]
    
    for test_input in test_cases:
        print(f"\n🔍 输入: '{test_input}'")
        try:
            suggestions = agent.provide_personalized_suggestions(test_input)
            print(f"💡 建议: {suggestions}")
        except Exception as e:
            print(f"❌ 错误: {e}")

def demo_smart_workflow():
    """演示智能工作流功能"""
    print("\n🚀 演示智能工作流功能")
    print("=" * 40)
    
    agent = OfflineChatAgent()
    
    test_cases = [
        "我想创建一个会议测试",
        "现在生成一些会议内容",
        "帮我分析一下生成的内容",
        "查看生成的文件"
    ]
    
    for test_input in test_cases:
        print(f"\n🔍 输入: '{test_input}'")
        try:
            result = agent.smart_workflow_execution(test_input)
            print(f"🤖 执行结果: {result}")
        except Exception as e:
            print(f"❌ 错误: {e}")

def main():
    """主演示函数"""
    print("🎯 智能聊天Agent功能演示 (离线模式)")
    print("=" * 60)
    
    try:
        # 运行各项演示
        demo_intent_recognition()
        demo_context_analysis()
        demo_personalized_suggestions()
        demo_smart_workflow()
        
        print("\n🎉 演示完成！")
        print("✅ Agent优化成功，支持智能聊天功能")
        print("\n💡 提示: 设置OPENAI_API_KEY后运行 'python langchain_advanced_agent.py' 开始完整交互")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")

if __name__ == "__main__":
    main() 