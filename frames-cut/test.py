import cv2
import numpy as np
import os
import tkinter as tk
from tkinter import filedialog

# -----------------------------
# Let user select video file
# -----------------------------
root = tk.Tk()
root.withdraw()  # hide main window

video_path = filedialog.askopenfilename(
    title="Select Video File",
    filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
)

if not video_path:
    print("No video selected. Exiting.")
    exit()

# -----------------------------
# Folder to save detected frames
# -----------------------------
output_folder = 'detected_frames'
os.makedirs(output_folder, exist_ok=True)

# -----------------------------
# Video processing
# -----------------------------
cap = cv2.VideoCapture(video_path)
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to HSV for color detection
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define green color range
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([80, 255, 255])

    # Create mask for green
    mask = cv2.inRange(hsv, lower_green, upper_green)

    # If green pixels detected, save frame
    if cv2.countNonZero(mask) > 1000:  # adjust threshold if needed
        filename = os.path.join(output_folder, f'green_frame_{frame_count}.jpg')
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")

    # Show video in a window
    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):  # press 'q' to quit
        break

    frame_count += 1

cap.release()
cv2.destroyAllWindows()
import cv2
import numpy as np
import os
import tkinter as tk
from tkinter import filedialog

# -----------------------------
# Let user select video file
# -----------------------------
root = tk.Tk()
root.withdraw()  # hide main window

video_path = filedialog.askopenfilename(
    title="Select Video File",
    filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
)

if not video_path:
    print("No video selected. Exiting.")
    exit()

# -----------------------------
# Folder to save detected frames
# -----------------------------
output_folder = 'detected_frames'
os.makedirs(output_folder, exist_ok=True)

# -----------------------------
# Video processing
# -----------------------------
cap = cv2.VideoCapture(video_path)
frame_count = 0
saved_frames = 0
max_frames_to_save = 3

while saved_frames < max_frames_to_save:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to HSV for color detection
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define healthy green color range
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([80, 255, 255])

    # Create mask for green (healthy crops)
    mask_green = cv2.inRange(hsv, lower_green, upper_green)

    # Invert mask to detect non-green areas (potential damaged crops)
    mask_damage = cv2.bitwise_not(mask_green)

    # If damaged area detected, save frame
    if cv2.countNonZero(mask_damage) > 1000:  # adjust threshold if needed
        filename = os.path.join(output_folder, f'damaged_frame_{saved_frames}.jpg')
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")
        saved_frames += 1

    # Show video in a window
    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):  # press 'q' to quit
        break

    frame_count += 1

cap.release()
cv2.destroyAllWindows()
print("Processing finished.")