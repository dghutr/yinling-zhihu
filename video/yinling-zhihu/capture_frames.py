"""
视频录制脚本：使用 Playwright 录制 HTML 动画为视频帧
"""
import asyncio
import os
from playwright.async_api import async_playwright
from moviepy import ImageSequenceClip, AudioFileClip, concatenate_audioclips

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "index.html")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
FRAMES_DIR = os.path.join(OUTPUT_DIR, "frames")
NARRATION_DIR = os.path.join(BASE_DIR, "assets", "audio", "narration")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(FRAMES_DIR, exist_ok=True)

# 视频参数
WIDTH = 1920
HEIGHT = 1080
FPS = 30
TOTAL_DURATION = 150  # 2分30秒

async def capture_frames():
    """使用 Playwright 录制 HTML 页面动画"""
    print("=" * 50)
    print("开始录制 HTML 动画帧")
    print("=" * 50)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT}
        )
        page = await context.new_page()
        
        # 加载 HTML 文件
        html_url = f"file://{HTML_FILE}"
        print(f"加载页面: {html_url}")
        await page.goto(html_url)
        
        # 等待页面加载完成
        await page.wait_for_load_state("networkidle")
        
        # 执行 JavaScript 启动动画
        await page.evaluate("play()")
        
        print(f"开始录制 {TOTAL_DURATION} 秒，{FPS} fps，共 {TOTAL_DURATION * FPS} 帧")
        
        # 逐帧捕获
        total_frames = TOTAL_DURATION * FPS
        for frame_num in range(total_frames):
            if frame_num % 30 == 0:
                print(f"已录制 {frame_num}/{total_frames} 帧 ({frame_num/total_frames*100:.1f}%)")
            
            # 捕获当前帧
            await page.screenshot(
                path=os.path.join(FRAMES_DIR, f"frame_{frame_num:06d}.png"),
                type="png"
            )
            
            # 等待下一帧
            await asyncio.sleep(1.0 / FPS)
        
        print(f"录制完成！共 {total_frames} 帧")
        await browser.close()

def create_video_from_frames():
    """将帧序列与音频合成为最终视频"""
    print("\n" + "=" * 50)
    print("合成视频")
    print("=" * 50)
    
    # 获取所有帧文件
    frame_files = sorted([
        os.path.join(FRAMES_DIR, f) 
        for f in os.listdir(FRAMES_DIR) 
        if f.startswith("frame_") and f.endswith(".png")
    ])
    
    if not frame_files:
        raise ValueError("没有找到录制的帧！")
    
    print(f"找到 {len(frame_files)} 帧")
    
    # 创建图像序列剪辑
    print("创建视频剪辑...")
    video_clip = ImageSequenceClip(
        sequence=frame_files,
        fps=FPS
    )
    
    # 加载并合并旁白音频
    print("合并旁白音频...")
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
    
    # 设置音频到视频
    final_clip = video_clip.with_audio(merged_audio)
    
    # 输出最终视频
    final_video = os.path.join(OUTPUT_DIR, "yinling-zhihu-tutorial-final.mp4")
    print(f"输出视频: {final_video}")
    
    final_clip.write_videofile(
        final_video,
        codec="libx264",
        audio_codec="aac",
        fps=FPS,
        preset="medium",
        bitrate="5000k",
        audio_bitrate="192k"
    )
    
    print(f"\n最终视频已生成: {final_video}")
    
    # 清理
    video_clip.close()
    merged_audio.close()
    for clip in audio_clips:
        clip.close()
    final_clip.close()

if __name__ == "__main__":
    # Step 1: 录制帧
    asyncio.run(capture_frames())
    
    # Step 2: 合成视频
    create_video_from_frames()
