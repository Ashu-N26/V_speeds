
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from moviepy.editor import ImageSequenceClip, concatenate_videoclips, TextClip, CompositeVideoClip
import numpy as np
import os

# --- Parameters ---
DURATION = 120  # seconds
FPS = 24
FRAMES = DURATION * FPS

# V-speed markers (knots)
v_speeds = {
    "V_SO": 45,
    "V_FE": 85,
    "V_S1": 55,
    "V_NO": 129,
    "V_A": 113,
    "V_NE": 160,
}

max_speed = 180

# --- Generate frames ---
frames = []
for i in range(FRAMES):
    speed = (i / FRAMES) * max_speed  # simulate increasing speed profile
    
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    
    # --- Left: Simple airplane graphic ---
    ax1 = axes[0]
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    
    # airplane path: taxi -> climb -> cruise -> descend
    if speed < 60:
        ax1.plot([1, 3], [2, 2], "k-")  # runway
        ax1.text(2, 2.2, "Takeoff Roll", ha="center")
        ax1.plot(2, 2, marker=">", markersize=15, color="blue")
    elif speed < 120:
        ax1.plot([2, 6], [2, 6], "k--")
        ax1.text(4, 6.5, "Climb", ha="center")
        ax1.plot(4, 4, marker=">", markersize=15, color="blue")
    elif speed < 150:
        ax1.plot([3, 8], [6, 6], "k-")
        ax1.text(6, 6.5, "Cruise", ha="center")
        ax1.plot(6, 6, marker=">", markersize=15, color="blue")
    else:
        ax1.plot([6, 9], [6, 3], "k--")
        ax1.text(8, 3.2, "Descent", ha="center")
        ax1.plot(8, 4.5, marker=">", markersize=15, color="blue")
    
    # --- Right: Airspeed Indicator ---
    ax2 = axes[1]
    ax2.set_xlim(-1.2, 1.2)
    ax2.set_ylim(-1.2, 1.2)
    ax2.axis("off")
    
    # Draw circular gauge
    circle = plt.Circle((0,0), 1, fill=False)
    ax2.add_patch(circle)
    
    # Draw ticks every 20 kts
    for v in range(0, max_speed+1, 20):
        angle = np.deg2rad(270 - (v/max_speed)*270)
        x, y = np.cos(angle), np.sin(angle)
        ax2.plot([0.9*x, x], [0.9*y, y], "k-")
        ax2.text(1.1*x, 1.1*y, str(v), ha="center", va="center", fontsize=6)
    
    # Needle
    angle = np.deg2rad(270 - (speed/max_speed)*270)
    ax2.plot([0, 0.8*np.cos(angle)], [0, 0.8*np.sin(angle)], "r-", linewidth=2)
    
    # Callouts for V-speeds
    for label, v in v_speeds.items():
        angle_v = np.deg2rad(270 - (v/max_speed)*270)
        xv, yv = np.cos(angle_v), np.sin(angle_v)
        ax2.plot([0.8*xv], [0.8*yv], "go", markersize=4)
        ax2.text(1.2*xv, 1.2*yv, label, fontsize=6, ha="center")
    
    # Add title text for clarity
    ax2.set_title(f"Speed: {int(speed)} kts", fontsize=8)
    
    # Save frame
    fname = f"frame_{i:04d}.png"
    plt.savefig(fname)
    frames.append(fname)
    plt.close(fig)

# --- Convert frames to video ---
clip = ImageSequenceClip(frames, fps=FPS)

# Intro & Outro
intro = TextClip("Created by Ashutosh Nanaware\nV-Speeds Training Module", fontsize=40, color='white', bg_color='black', size=(640,360)).set_duration(4)
outro = TextClip("End of Training\nV-Speeds Explained", fontsize=40, color='white', bg_color='black', size=(640,360)).set_duration(4)

final = concatenate_videoclips([intro, clip, outro])
final.write_videofile("vspeeds_training.mp4", fps=FPS)

# Cleanup frames
for f in frames:
    os.remove(f)
