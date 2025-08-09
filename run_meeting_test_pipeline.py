#!/usr/bin/env python3
"""
会议测试工具主控制脚本
按顺序执行整个测试流程
"""

import os
import sys
import subprocess
import time
from datetime import datetime

def run_step(step_name, script_name, description):
    """
    执行单个步骤
    """
    print(f"\n{'='*60}")
    print(f"🚀 步骤: {step_name}")
    print(f"📝 描述: {description}")
    print(f"📄 脚本: {script_name}")
    print(f"{'='*60}")
    
    try:
        # 检查脚本文件是否存在
        if not os.path.exists(script_name):
            print(f"❌ 脚本文件 {script_name} 不存在")
            return False
        
        # 执行脚本
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print(f"✅ {step_name} 执行成功")
            if result.stdout:
                print("📤 输出:")
                print(result.stdout)
            return True
        else:
            print(f"❌ {step_name} 执行失败")
            if result.stderr:
                print("❌ 错误信息:")
                print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ 执行 {step_name} 时发生异常: {e}")
        return False

def check_dependencies():
    """
    检查依赖项
    """
    print("🔍 检查依赖项...")
    
    required_packages = ['requests', 'json', 'os', 'datetime']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ 缺少依赖包: {', '.join(missing_packages)}")
        print("请运行: pip install requests")
        return False
    
    print("✅ 依赖项检查通过")
    return True

def show_pipeline_overview():
    """
    显示流程概览
    """
    print("""
🎯 会议测试工具流程概览
========================

📋 步骤1: 分析会议模式
   - 脚本: meeting_patterns.py
   - 功能: 定义8种常见会议模式并保存到JSON文件
   - 输出: meeting_content/meeting_patterns.json

📝 步骤2: 生成会议对话内容
   - 脚本: generate_meeting_content.py
   - 功能: 调用大模型API生成完整的会议对话
   - 输出: meeting_content/*_meeting.json

📋 步骤3: 格式化会议内容
   - 脚本: format_meeting_content.py
   - 功能: 将会议内容格式化为易读的文本格式
   - 输出: meeting_content/*_formatted.txt

🎵 步骤4: 生成会议音频
   - 脚本: generate_meeting_audio.py
   - 功能: 为每个对话生成不同音色的音频文件
   - 输出: meeting_audio/*.mp3

📊 最终输出:
   - 会议模式定义文件
   - 8个会议对话JSON文件
   - 8个格式化文本文件
   - 多个音频文件（每人每句话一个）
   - 汇总报告文件
""")

def main():
    """
    主函数
    """
    print("🎯 会议测试工具 - 完整流程执行")
    print(f"⏰ 开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 显示流程概览
    show_pipeline_overview()
    
    # 检查依赖项
    if not check_dependencies():
        return
    
    # 定义执行步骤
    steps = [
        {
            "name": "分析会议模式",
            "script": "meeting_patterns.py",
            "description": "定义8种常见会议模式并保存到本地文档"
        },
        {
            "name": "生成会议对话内容",
            "script": "generate_meeting_content.py",
            "description": "调用大模型接口生成完整的会议对话内容"
        },
        {
            "name": "格式化会议内容",
            "script": "format_meeting_content.py",
            "description": "将会议内容格式化为易读的文本格式"
        },
        {
            "name": "生成会议音频",
            "script": "generate_meeting_audio.py",
            "description": "为每个对话生成不同音色的音频文件"
        }
    ]
    
    # 执行每个步骤
    success_count = 0
    for i, step in enumerate(steps, 1):
        print(f"\n📌 执行步骤 {i}/{len(steps)}")
        
        if run_step(step["name"], step["script"], step["description"]):
            success_count += 1
            print(f"✅ 步骤 {i} 完成")
        else:
            print(f"❌ 步骤 {i} 失败")
            print("⚠️ 是否继续执行后续步骤？(y/n)")
            choice = input().lower()
            if choice != 'y':
                print("🛑 用户选择停止执行")
                break
        
        # 步骤间延迟
        if i < len(steps):
            print("⏳ 等待3秒后继续...")
            time.sleep(3)
    
    # 显示执行结果
    print(f"\n{'='*60}")
    print("📊 执行结果汇总")
    print(f"{'='*60}")
    print(f"✅ 成功步骤: {success_count}/{len(steps)}")
    print(f"❌ 失败步骤: {len(steps) - success_count}/{len(steps)}")
    
    if success_count == len(steps):
        print("🎉 所有步骤执行成功！")
        print("\n📁 生成的文件:")
        
        # 列出生成的文件
        if os.path.exists("meeting_content"):
            print("  📂 meeting_content/ 文件夹:")
            for file in os.listdir("meeting_content"):
                print(f"    📄 {file}")
        
        if os.path.exists("meeting_audio"):
            print("  📂 meeting_audio/ 文件夹:")
            audio_files = [f for f in os.listdir("meeting_audio") if f.endswith('.mp3')]
            print(f"    🎵 {len(audio_files)} 个音频文件")
    else:
        print("⚠️ 部分步骤执行失败，请检查错误信息")
    
    print(f"\n⏰ 结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main() 