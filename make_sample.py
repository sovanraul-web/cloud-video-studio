import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import VideoClip, AudioClip

W, H = 1280, 720
DURATION = 5
FPS = 30

def make_frame(t):
    img = Image.new("RGB", (W, H), (18, 22, 42))
    draw = ImageDraw.Draw(img)
    
    progress = min(1.0, t / 1.5)
    bar_width = int(700 * progress)
    x0 = (W - bar_width) // 2
    draw.rounded_rectangle([x0, H // 2 + 10, x0 + bar_width, H // 2 + 18], radius=4, fill=(99, 102, 241))
    
    font_large = ImageFont.load_default(size=64)
    font_small = ImageFont.load_default(size=30)
    
    title = "Cloud Video Studio"
    subtitle = f"Rendered in GitHub Codespaces  |  {t:.1f}s"
    
    draw.text((W // 2, H // 2 - 50), title, fill=(255, 255, 255), font=font_large, anchor="mm")
    if t > 0.8:
        draw.text((W // 2, H // 2 + 65), subtitle, fill=(180, 195, 255), font=font_small, anchor="mm")
        
    return np.array(img)

def make_audio(t):
    freq = 440.0 if np.ndim(t) == 0 and t < 0.5 else np.where(t < 0.5, 440.0, 554.37)
    envelope = np.exp(-3.0 * (t % 0.5)) * (t < 1.5)
    wave = 0.2 * envelope * np.sin(2 * np.pi * freq * t)
    return np.column_stack([wave, wave]) if np.ndim(t) > 0 else [wave, wave]

video = VideoClip(make_frame, duration=DURATION)
audio = AudioClip(make_audio, duration=DURATION, fps=44100)
final = video.with_audio(audio)

final.write_videofile("sample_studio.mp4", fps=FPS, codec="libx264", audio_codec="aac")
print("Done! Saved sample_studio.mp4")
