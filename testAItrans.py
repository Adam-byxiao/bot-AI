import requests
import os

API_KEY = "sk_10dd2c5c63e3672d5b6b35cd43172785268cc6a7339abef9"
VOICE_ID = "pqHfZKP75CvOlQylNhV4"  # 示例：默认的 "Bill" 男声
TEXT = "Hello, everyone! Let’s start with an update on the smart speaker project. The hardware prototype has been completed and is currently undergoing testing. As for software, the speech recognition module has been set up, and we’ve made good progress on the voice interaction design, which is currently being internally tested"
url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
headers = {
    "xi-api-key": API_KEY,
    "Content-Type": "application/json"
}
payload = {
    "text": TEXT,
    "model_id": "eleven_monolingual_v1",  # 你也可以选择 "eleven_multilingual_v2"
    "voice_settings": {
        "stability": 0.5,     # 语音稳定性 (0.0 - 1.0)，值越高越稳定
        "similarity_boost": 0.75  # 与原始声音的相似度提升 (0.0 - 1.0)
    }
}
response = requests.post(url, headers=headers, json=payload)
# 保存为音频文件
if response.status_code == 200:
    with open("output.mp3", "wb") as f:
        f.write(response.content)
    print(":white_check_mark: Audio saved as output.mp3")
else:
    print(f":x: Error {response.status_code}: {response.text}")