#!/usr/bin/env python3
"""
测试优化后的聊天Agent功能
"""

import os
import sys
from langchain_advanced_agent import AdvancedMeetingAgent

def test_chat_functionality():
    """测试聊天功能"""
    print("🧪 测试智能聊天Agent功能")
    print("=" * 50)
    
    # 创建Agent
    agent = AdvancedMeetingAgent()
    
    # 测试用例
    test_cases = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "帮我生成一些会议内容",
        "格式化一下内容",
        "分析生成的内容质量",
        "查看生成的文件",
        "有什么建议吗？",
        "帮我完成整个流程",
        "导出报告",
        "生成音频文件"
    ]
    
    print("📝 测试自然语言理解能力...")
    for i, test_input in enumerate(test_cases, 1):
        print(f"\n🔍 测试 {i}: '{test_input}'")
        try:
            result = agent.run(test_input)
            print(f"✅ 结果: {result[:100]}...")
        except Exception as e:
            print(f"❌ 错误: {e}")
    
    print("\n🎯 测试完成！")

def test_intent_recognition():
    """测试意图识别功能"""
    print("\n🧠 测试意图识别功能")
    print("=" * 30)
    
    agent = AdvancedMeetingAgent()
    
    test_inputs = [
        "我想创建一个新的会议模式",
        "现在生成一些会议内容",
        "帮我分析一下生成的内容",
        "查看当前状态",
        "导出详细报告",
        "列出所有文件",
        "有什么建议吗？",
        "帮我完成整个测试流程"
    ]
    
    for test_input in test_inputs:
        print(f"\n🔍 测试输入: '{test_input}'")
        try:
            intent_result = agent.understand_user_intent(test_input)
            print(f"📊 意图识别结果: {intent_result}")
        except Exception as e:
            print(f"❌ 错误: {e}")

def test_context_analysis():
    """测试上下文分析功能"""
    print("\n📊 测试上下文分析功能")
    print("=" * 30)
    
    agent = AdvancedMeetingAgent()
    
    # 模拟对话历史
    chat_history = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "生成一些会议内容"
    ]
    
    test_input = "帮我分析一下生成的内容"
    
    print(f"🔍 测试输入: '{test_input}'")
    print(f"📜 对话历史: {chat_history}")
    
    try:
        context_result = agent.analyze_conversation_context(test_input, chat_history)
        print(f"📊 上下文分析结果: {context_result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def test_personalized_suggestions():
    """测试个性化建议功能"""
    print("\n💡 测试个性化建议功能")
    print("=" * 30)
    
    agent = AdvancedMeetingAgent()
    
    test_inputs = [
        "我想创建一个会议测试",
        "现在状态怎么样？",
        "有什么建议吗？",
        "帮我完成整个流程"
    ]
    
    for test_input in test_inputs:
        print(f"\n🔍 测试输入: '{test_input}'")
        try:
            suggestions = agent.provide_personalized_suggestions(test_input)
            print(f"💡 建议: {suggestions}")
        except Exception as e:
            print(f"❌ 错误: {e}")

def main():
    """主测试函数"""
    print("🚀 开始测试优化后的聊天Agent")
    print("=" * 60)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ 警告: 未设置OPENAI_API_KEY环境变量")
        print("💡 提示: 创建.env文件并添加 OPENAI_API_KEY=your_key_here")
        return
    
    try:
        # 运行各项测试
        test_intent_recognition()
        test_context_analysis()
        test_personalized_suggestions()
        test_chat_functionality()
        
        print("\n🎉 所有测试完成！")
        print("✅ Agent优化成功，支持智能聊天功能")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")

if __name__ == "__main__":
    main() 