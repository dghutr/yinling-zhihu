"""
视频渲染脚本：使用静态场景关键帧 + 旁白音频
每个场景生成一张图片，然后按场景时长重复帧
"""
import asyncio
import os
from playwright.async_api import async_playwright
from moviepy import ImageClip, AudioFileClip, concatenate_audioclips, concatenate_videoclips, CompositeVideoClip

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "index.html")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
SCENES_DIR = os.path.join(OUTPUT_DIR, "scenes")
NARRATION_DIR = os.path.join(BASE_DIR, "assets", "audio", "narration")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SCENES_DIR, exist_ok=True)

# 视频参数
WIDTH = 1920
HEIGHT = 1080
FPS = 30

# 场景定义：与旁白音频时长完全一致
SCENES = [
    {"id": "scene01", "duration": 6.74},
    {"id": "scene02", "duration": 8.83},
    {"id": "scene03", "duration": 21.77},
    {"id": "scene04", "duration": 14.28},
    {"id": "scene05", "duration": 12.70},
    {"id": "scene06", "duration": 12.70},
    {"id": "scene07", "duration": 6.38},
]

async def capture_scene_screenshots():
    """为每个场景截取静态截图"""
    print("=" * 50)
    print("截取场景截图")
    print("=" * 50)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT}
        )
        page = await context.new_page()
        
        html_url = f"file://{HTML_FILE}"
        print(f"加载页面: {html_url}")
        await page.goto(html_url)
        await page.wait_for_load_state("networkidle")
        
        for scene in SCENES:
            scene_id = scene["id"]
            # 通过 JavaScript 激活特定场景
            await page.evaluate(f"""
                () => {{
                    const scenes = document.querySelectorAll('.scene');
                    scenes.forEach(s => s.classList.remove('active'));
                    const target = document.getElementById('{scene_id}');
                    if (target) target.classList.add('active');
                }}
            """)
            
            # 等待渲染
            await asyncio.sleep(0.5)
            
            # 截图
            screenshot_path = os.path.join(SCENES_DIR, f"{scene_id}.png")
            await page.screenshot(path=screenshot_path, type="png")
            print(f"已截取: {scene_id}")
        
        await browser.close()

def create_video():
    """创建最终视频"""
    print("\n" + "=" * 50)
    print("合成视频")
    print("=" * 50)
    
    # 为每个场景创建视频剪辑
    scene_clips = []
    for scene in SCENES:
        scene_id = scene["id"]
        duration = scene["duration"]
        screenshot_path = os.path.join(SCENES_DIR, f"{scene_id}.png")
        
        if not os.path.exists(screenshot_path):
            print(f"警告: {screenshot_path} 不存在，跳过")
            continue
        
        print(f"创建场景 {scene_id} ({duration}秒)")
        clip = ImageClip(screenshot_path).with_duration(duration)
        scene_clips.append(clip)
    
    # 连接所有场景
    print("连接所有场景...")
    final_video_clip = concatenate_videoclips(scene_clips)
    
    # 加载旁白音频
    print("加载旁白音频...")
    narration_files = [
        "01_intro.mp3",
        "02_home.mp3",
        "03_buttons.mp3",
        "04_voice.mp3",
        "05_camera.mp3",
        "06_emergency.mp3",
        "07_outro.mp3",
    ]
    
    audio_clips = []
    for filename in narration_files:
        filepath = os.path.join(NARRATION_DIR, filename)
        if os.path.exists(filepath):
            clip = AudioFileClip(filepath)
            audio_clips.append(clip)
    
    merged_audio = concatenate_audioclips(audio_clips)
    
    # 设置音频
    final_clip = final_video_clip.with_audio(merged_audio)
    
    # 输出
    final_video = os.path.join(OUTPUT_DIR, "yinling-zhihu-tutorial.mp4")
    print(f"\n渲染最终视频: {final_video}")
    
    final_clip.write_videofile(
        final_video,
        codec="libx264",
        audio_codec="aac",
        fps=FPS,
        preset="medium",
        bitrate="5000k",
        audio_bitrate="192k"
    )
    
    print(f"\n✓ 视频生成完成: {final_video}")
    
    # 清理
    final_clip.close()
    final_video_clip.close()
    for clip in scene_clips:
        clip.close()
    merged_audio.close()
    for clip in audio_clips:
        clip.close()

if __name__ == "__main__":
    # Step 1: 截取场景截图
    asyncio.run(capture_scene_screenshots())
    
    # Step 2: 合成视频
    create_video()
