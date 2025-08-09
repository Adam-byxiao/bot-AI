import json
import os
import requests
import time
from datetime import datetime

# ElevenLabs API配置
API_KEY = "放你的API"
VOICE_IDS = {
    "张经理": "pqHfZKP75CvOlQylNhV4",  # 男声
    "李工程师": "21m00Tcm4TlvDq8ikWAM",  # 男声
    "王设计师": "AZnzlk1XvdvUeBnXmlld",  # 女声
    "陈测试员": "EXAVITQu4vr4xnSDxMaL",  # 男声
    "主持人": "pqHfZKP75CvOlQylNhV4",  # 默认男声
    "参与者A": "21m00Tcm4TlvDq8ikWAM",  # 男声
    "参与者B": "AZnzlk1XvdvUeBnXmlld",  # 女声
    "参与者C": "EXAVITQu4vr4xnSDxMaL",  # 男声
    "未知": "pqHfZKP75CvOlQylNhV4"  # 默认男声
}

# 模拟模式标志 - 设置为True时跳过API调用
SIMULATION_MODE = True

def get_voice_id(speaker):
    """
    根据说话人获取对应的语音ID
    """
    return VOICE_IDS.get(speaker, VOICE_IDS["未知"])

def generate_audio_for_text(text, speaker, timestamp):
    """
    为指定文本生成音频文件
    """
    if SIMULATION_MODE:
        print(f"🎭 模拟模式：为 {speaker} 生成音频文件")
        # 创建模拟音频文件（实际为空文件，仅用于测试流程）
        os.makedirs("meeting_audio", exist_ok=True)
        safe_speaker = speaker.replace(" ", "_")
        safe_timestamp = timestamp.replace(":", "_").replace(" ", "_")
        filename = f"meeting_audio/{safe_speaker}_{safe_timestamp}.mp3"
        
        # 创建一个空的音频文件用于测试
        with open(filename, "wb") as f:
            f.write(b"# Simulation audio file - Please configure correct API key for actual use")
        
        print(f"✅ 已生成模拟音频: {filename}")
        return filename
    
    voice_id = get_voice_id(speaker)
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "text": text,
        "model_id": "eleven_monolingual_v1",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            # 创建音频输出文件夹
            os.makedirs("meeting_audio", exist_ok=True)
            
            # 生成文件名：人名_时间戳.mp3
            safe_speaker = speaker.replace(" ", "_")
            safe_timestamp = timestamp.replace(":", "_").replace(" ", "_")
            filename = f"meeting_audio/{safe_speaker}_{safe_timestamp}.mp3"
            
            with open(filename, "wb") as f:
                f.write(response.content)
            
            print(f"✅ 已生成音频: {filename}")
            return filename
        else:
            print(f"❌ 音频生成失败 {response.status_code}: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ 音频生成异常: {e}")
        return None

def process_meeting_audio(meeting_file):
    """
    处理单个会议文件的音频生成
    """
    print(f"🎵 开始处理会议文件: {meeting_file}")
    
    try:
        with open(meeting_file, "r", encoding="utf-8") as f:
            meeting_data = json.load(f)
        
        conversation = meeting_data.get("conversation", [])
        meeting_info = meeting_data.get("meeting_info", {})
        
        print(f"📊 会议: {meeting_info.get('title', '未知会议')}")
        print(f"👥 参与者: {', '.join(meeting_info.get('participants', []))}")
        print(f"💬 对话轮次: {len(conversation)}")
        
        generated_files = []
        
        for i, dialogue in enumerate(conversation, 1):
            speaker = dialogue.get('speaker', '未知')
            content = dialogue.get('content', '')
            timestamp = dialogue.get('timestamp', f'round_{i}')
            
            print(f"\n🎤 [{i}/{len(conversation)}] {speaker}: {content[:50]}...")
            
            # 生成音频
            audio_file = generate_audio_for_text(content, speaker, timestamp)
            if audio_file:
                generated_files.append({
                    "speaker": speaker,
                    "content": content,
                    "timestamp": timestamp,
                    "audio_file": audio_file
                })
            
            # 添加延迟避免API限制
            if not SIMULATION_MODE:
                time.sleep(1)
        
        # 保存音频生成记录
        record_file = meeting_file.replace('.json', '_audio_record.json')
        with open(record_file, "w", encoding="utf-8") as f:
            json.dump({
                "meeting_info": meeting_info,
                "audio_files": generated_files,
                "generated_at": datetime.now().isoformat(),
                "simulation_mode": SIMULATION_MODE
            }, f, ensure_ascii=False, indent=2)
        
        print(f"\n📝 音频生成记录已保存到: {record_file}")
        print(f"🎉 成功生成 {len(generated_files)} 个音频文件")
        
        return generated_files
        
    except Exception as e:
        print(f"❌ 处理会议文件失败: {e}")
        return []

def generate_all_meeting_audio():
    """
    为所有会议文件生成音频
    """
    # 确保会议内容文件夹存在
    if not os.path.exists("meeting_content"):
        print("❌ 会议内容文件夹不存在，请先运行前面的步骤")
        return
    
    # 查找所有会议JSON文件
    meeting_files = []
    for file in os.listdir("meeting_content"):
        if file.endswith("_meeting.json"):
            meeting_files.append(f"meeting_content/{file}")
    
    if not meeting_files:
        print("❌ 未找到会议文件，请先运行 generate_meeting_content.py")
        return
    
    print(f"🎵 找到 {len(meeting_files)} 个会议文件")
    
    if SIMULATION_MODE:
        print("🎭 当前为模拟模式，将生成模拟音频文件")
    
    all_generated_files = []
    
    for meeting_file in meeting_files:
        print(f"\n{'='*60}")
        generated_files = process_meeting_audio(meeting_file)
        all_generated_files.extend(generated_files)
        print(f"{'='*60}")
    
    # 创建总音频清单
    create_audio_manifest(all_generated_files)
    
    print(f"\n🎉 所有音频生成完成！共生成 {len(all_generated_files)} 个音频文件")

def create_audio_manifest(all_files):
    """
    创建音频文件清单
    """
    manifest = {
        "total_files": len(all_files),
        "generated_at": datetime.now().isoformat(),
        "simulation_mode": SIMULATION_MODE,
        "files": all_files
    }
    
    manifest_file = "meeting_audio/audio_manifest.json"
    with open(manifest_file, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    
    print(f"📋 音频清单已保存到: {manifest_file}")

def list_audio_files():
    """
    列出所有生成的音频文件
    """
    print("\n🎵 音频文件列表：")
    
    if os.path.exists("meeting_audio"):
        files = os.listdir("meeting_audio")
        audio_files = [f for f in files if f.endswith('.mp3')]
        
        if audio_files:
            for file in sorted(audio_files):
                file_path = f"meeting_audio/{file}"
                file_size = os.path.getsize(file_path)
                print(f"  🎤 {file} ({file_size} bytes)")
        else:
            print("  ❌ 未找到音频文件")
    else:
        print("  ❌ 音频文件夹不存在")

if __name__ == "__main__":
    generate_all_meeting_audio()
    list_audio_files() 