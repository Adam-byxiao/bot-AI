#!/usr/bin/env python3
"""
会议测试工具 - 模拟测试脚本
验证整个流程而不产生API费用
"""

import json
import os
import time
from datetime import datetime

def test_step_1():
    """测试步骤1：分析会议模式"""
    print("🚀 步骤1: 分析会议模式")
    
    try:
        # 导入并运行会议模式生成
        from meeting_patterns import create_meeting_patterns
        patterns = create_meeting_patterns()
        
        # 验证文件是否生成
        if os.path.exists("meeting_content/meeting_patterns.json"):
            print("✅ 步骤1成功：会议模式文件已生成")
            return True
        else:
            print("❌ 步骤1失败：会议模式文件未生成")
            return False
    except Exception as e:
        print(f"❌ 步骤1异常：{e}")
        return False

def test_step_2():
    """测试步骤2：生成会议对话内容"""
    print("🚀 步骤2: 生成会议对话内容")
    
    try:
        # 导入并运行会议内容生成
        from generate_meeting_content import generate_all_meetings
        generate_all_meetings()
        
        # 验证文件是否生成
        meeting_files = []
        for file in os.listdir("meeting_content"):
            if file.endswith("_meeting.json"):
                meeting_files.append(file)
        
        if len(meeting_files) >= 8:  # 应该有8个会议文件
            print(f"✅ 步骤2成功：生成了 {len(meeting_files)} 个会议文件")
            return True
        else:
            print(f"❌ 步骤2失败：只生成了 {len(meeting_files)} 个会议文件")
            return False
    except Exception as e:
        print(f"❌ 步骤2异常：{e}")
        return False

def test_step_3():
    """测试步骤3：格式化会议内容"""
    print("🚀 步骤3: 格式化会议内容")
    
    try:
        # 导入并运行格式化
        from format_meeting_content import format_meeting_content
        format_meeting_content()
        
        # 验证文件是否生成
        formatted_files = []
        for file in os.listdir("meeting_content"):
            if file.endswith("_formatted.txt"):
                formatted_files.append(file)
        
        if len(formatted_files) >= 8:  # 应该有8个格式化文件
            print(f"✅ 步骤3成功：生成了 {len(formatted_files)} 个格式化文件")
            return True
        else:
            print(f"❌ 步骤3失败：只生成了 {len(formatted_files)} 个格式化文件")
            return False
    except Exception as e:
        print(f"❌ 步骤3异常：{e}")
        return False

def test_step_4():
    """测试步骤4：生成会议音频"""
    print("🚀 步骤4: 生成会议音频")
    
    try:
        # 导入并运行音频生成
        from generate_meeting_audio import generate_all_meeting_audio
        generate_all_meeting_audio()
        
        # 验证文件是否生成
        if os.path.exists("meeting_audio"):
            audio_files = []
            for file in os.listdir("meeting_audio"):
                if file.endswith('.mp3'):
                    audio_files.append(file)
            
            if len(audio_files) > 0:
                print(f"✅ 步骤4成功：生成了 {len(audio_files)} 个音频文件")
                return True
            else:
                print("❌ 步骤4失败：未生成音频文件")
                return False
        else:
            print("❌ 步骤4失败：音频文件夹未创建")
            return False
    except Exception as e:
        print(f"❌ 步骤4异常：{e}")
        return False

def show_test_results(results):
    """显示测试结果"""
    print(f"\n{'='*60}")
    print("📊 测试结果汇总")
    print(f"{'='*60}")
    
    success_count = sum(results.values())
    total_steps = len(results)
    
    for step_name, success in results.items():
        status = "✅ 通过" if success else "❌ 失败"
        print(f"  {step_name}: {status}")
    
    print(f"\n总体结果: {success_count}/{total_steps} 步骤通过")
    
    if success_count == total_steps:
        print("🎉 所有测试通过！流程验证成功")
    else:
        print("⚠️ 部分测试失败，请检查错误信息")
    
    return success_count == total_steps

def list_generated_files():
    """列出生成的文件"""
    print(f"\n📁 生成的文件列表:")
    print(f"{'='*60}")
    
    # 会议内容文件
    if os.path.exists("meeting_content"):
        print("📂 meeting_content/ 文件夹:")
        for file in sorted(os.listdir("meeting_content")):
            file_path = f"meeting_content/{file}"
            if os.path.isfile(file_path):
                file_size = os.path.getsize(file_path)
                print(f"  📄 {file} ({file_size} bytes)")
    
    # 音频文件
    if os.path.exists("meeting_audio"):
        print("\n📂 meeting_audio/ 文件夹:")
        audio_files = [f for f in os.listdir("meeting_audio") if f.endswith('.mp3')]
        if audio_files:
            for file in sorted(audio_files):
                file_path = f"meeting_audio/{file}"
                file_size = os.path.getsize(file_path)
                print(f"  🎤 {file} ({file_size} bytes)")
        else:
            print("  ❌ 未找到音频文件")

def main():
    """主测试函数"""
    print("🎯 会议测试工具 - 模拟测试")
    print(f"⏰ 开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🎭 当前为模拟模式，不会产生API费用")
    
    # 执行测试步骤
    results = {}
    
    print(f"\n{'='*60}")
    results["步骤1: 分析会议模式"] = test_step_1()
    time.sleep(1)
    
    print(f"\n{'='*60}")
    results["步骤2: 生成会议对话"] = test_step_2()
    time.sleep(1)
    
    print(f"\n{'='*60}")
    results["步骤3: 格式化内容"] = test_step_3()
    time.sleep(1)
    
    print(f"\n{'='*60}")
    results["步骤4: 生成音频"] = test_step_4()
    
    # 显示结果
    all_passed = show_test_results(results)
    
    # 列出生成的文件
    list_generated_files()
    
    print(f"\n⏰ 结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    if all_passed:
        print("\n🎉 恭喜！所有测试通过，工具链工作正常")
        print("💡 提示：要使用真实API，请修改相应脚本中的 SIMULATION_MODE = False")
    else:
        print("\n⚠️ 部分测试失败，请检查错误信息并修复")

if __name__ == "__main__":
    main() 