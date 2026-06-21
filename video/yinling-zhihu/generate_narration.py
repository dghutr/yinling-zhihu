import asyncio
import edge_tts
import os

# 旁白文本分段（对应各个场景）
narrations = [
    ("01_intro", "欢迎使用银龄知护，这是一款专为银龄群体设计的语音生活助手。"),
    ("02_home", "打开银龄知护，您会看到这个绿色的麦克风按钮。按住它，就可以和助手对话了。"),
    ("03_buttons", "首页有四个大按钮，不用说话也能用。第一个是阅读助手，帮您读书、读药盒。第二个是报告解读，帮您看懂体检单。第三个是用 药提醒，到时间提醒您吃药。第四个是照护端，方便家人了解您的情况。"),
    ("04_voice", "您可以直接问助手问题。比如问：今天该吃什么药？助手会告诉您，早上吃降压药，晚上吃降脂药。说慢一点，助手听得更清楚。"),
    ("05_camera", "如果说话不方便，您可以点击右下角的相机按钮。对准药盒或者报告拍一张照片，助手会自动识别上面的文字，读给您听。"),
    ("06_emergency", "左下角有个红色的按钮，这是紧急呼叫。如果遇到紧急情况，点击它就能联系到您的家人。您也可以摇一摇手机来呼叫。"),
    ("07_outro", "银龄知护，让科技温暖每一位长者。祝您健康幸福！"),
]

# edge-tts 中文女声音色（温暖亲切）
VOICE = "zh-CN-XiaoxiaoNeural"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "audio", "narration")

async def generate_audio():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    for filename, text in narrations:
        output_path = os.path.join(OUTPUT_DIR, f"{filename}.mp3")
        print(f"Generating: {filename}.mp3")
        
        communicate = edge_tts.Communicate(
            text=text,
            voice=VOICE,
            rate="-10%",  # 慢速，适合老年人
            volume="+0%",
            pitch="+0Hz"
        )
        
        await communicate.save(output_path)
        print(f"  → Saved: {output_path}")
    
    print("\nAll narration files generated successfully!")

if __name__ == "__main__":
    asyncio.run(generate_audio())
