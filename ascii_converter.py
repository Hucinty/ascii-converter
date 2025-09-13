#!/usr/bin/env python
"""
media2ascii.py - Convert image, GIF, or video into ASCII frames in ONE text file

Usage:
    python media2ascii.py input_file output.txt

Dependencies:
    pip install pillow opencv-python
    (ffmpeg recommended for videos)
"""

import sys, os
from PIL import Image, ImageSequence
import cv2  # OpenCV for videos

# ==== CONFIG ====
WIDTH, HEIGHT = 80, 40      # ASCII resolution
CHARS = "@%#*+=-:. "        # ASCII gradient
SEPARATOR = "\n`,
\n"  # Marker between frames

def image_to_ascii(img, width=WIDTH, height=HEIGHT):
    """Convert a PIL image to ASCII string"""
    img = img.convert("L")  # grayscale
    img = img.resize((width, height))
    ascii_str = ""
    for y in range(height):
        for x in range(width):
            pixel = img.getpixel((x, y))
            ascii_str += CHARS[pixel * len(CHARS) // 256]
        ascii_str += "\n"
    return ascii_str

def process_image(image_path, out_file):
    """Convert single image to ASCII"""
    img = Image.open(image_path)
    ascii_art = image_to_ascii(img)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(ascii_art)
    print(f"✅ Done! Single image saved to {out_file}")

def process_gif(gif_path, out_file):
    """Convert GIF to ASCII frames in one file"""
    gif = Image.open(gif_path)
    frame_num = 0
    with open(out_file, "w", encoding="utf-8") as f:
        for frame in ImageSequence.Iterator(gif):
            ascii_art = image_to_ascii(frame)
            f.write(ascii_art)
            f.write(SEPARATOR)
            frame_num += 1
    print(f"✅ Done! {frame_num} GIF frames saved to {out_file}")

def process_video(video_path, out_file, frame_skip=2):
    """Convert video to ASCII frames in one file"""
    cap = cv2.VideoCapture(video_path)
    frame_num = 0
    written_frames = 0
    with open(out_file, "w", encoding="utf-8") as f:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            if frame_num % frame_skip == 0:
                # Convert OpenCV frame (BGR) to PIL image
                img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                ascii_art = image_to_ascii(img)
                f.write(ascii_art)
                f.write(SEPARATOR)
                written_frames += 1
            frame_num += 1
    cap.release()
    print(f"✅ Done! {written_frames} video frames saved to {out_file}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python media2ascii.py input_file output.txt")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    ext = os.path.splitext(input_file)[1].lower()

    if ext in [".jpg", ".jpeg", ".png", ".bmp", ".webp"]:
        process_image(input_file, output_file)
    elif ext in [".gif"]:
        process_gif(input_file, output_file)
    elif ext in [".mp4", ".avi", ".mov", ".mkv", ".webm"]:
        process_video(input_file, output_file, frame_skip=2)  # skip frames for speed
    else:
        print("❌ Unsupported file format. Use image, gif, or video.")
