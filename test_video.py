from moviepy import ColorClip

clip = ColorClip(size=(640, 360), color=(0, 128, 255), duration=3)
clip.write_videofile("output.mp4", fps=24)
