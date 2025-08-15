import os
import cv2
import numpy as np


video_folder = "C:/Users/DHARMESH M/Documents/Projects/Videxp/CCTV Dataset/Videos/Videos/fall"
output_size = (128, 128)
frames_per_video = 10  

frames_dataset = []

for filename in os.listdir(video_folder):
    if filename.lower().endswith(".mp4"):
        video_path = os.path.join(video_folder, filename)
        cap = cv2.VideoCapture(video_path)

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        interval = max(1, total_frames // frames_per_video)

        count = 0
        grabbed = 0

        while grabbed < frames_per_video and cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            if count % interval == 0:
                frame = cv2.resize(frame, output_size)
                frame = frame.astype(np.float32) / 255.0  
                frames_dataset.append(frame)
                grabbed += 1
            count += 1

        cap.release()

    if len(frames_dataset) >= 200:  
        break

frames_array = np.array(frames_dataset)
print(f"✅ Total frames collected: {frames_array.shape}")
