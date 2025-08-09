#!/usr/bin/env python3
"""
演示优化后的聊天Agent功能
"""

import os
import json
from langchain_advanced_agent import AdvancedMeetingAgent, UserIntent

def demo_intent_recognition():
    """演示意图识别功能"""
    print("🧠 演示意图识别功能")
    print("=" * 40)
    
    agent = AdvancedMeetingAgent()
    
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
    
    agent = AdvancedMeetingAgent()
    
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
    
    agent = AdvancedMeetingAgent()
    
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
    
    agent = AdvancedMeetingAgent()
    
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
            print(f"🤖 执行结果: {result[:100]}...")
        except Exception as e:
            print(f"❌ 错误: {e}")

def main():
    """主演示函数"""
    print("🎯 智能聊天Agent功能演示")
    print("=" * 60)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ 警告: 未设置OPENAI_API_KEY环境变量")
        print("💡 提示: 创建.env文件并添加 OPENAI_API_KEY=your_key_here")
        print("\n📝 演示将在模拟模式下运行...")
    
    try:
        # 运行各项演示
        demo_intent_recognition()
        demo_context_analysis()
        demo_personalized_suggestions()
        demo_smart_workflow()
        
        print("\n🎉 演示完成！")
        print("✅ Agent优化成功，支持智能聊天功能")
        print("\n💡 提示: 运行 'python langchain_advanced_agent.py' 开始交互式对话")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")

if __name__ == "__main__":
    main() 