import os
import random
import json
from datetime import datetime
import boto3

# CONFIG
video_dir = "C:/Users/DHARMESH M/Documents/Projects/Videxp/CCTV Dataset/Videos/Videos/lying_down"  # Folder with .mp4s or dummy video filenames
output_dir = "C:/Users/DHARMESH M/Documents/Projects/Videxp/generated_labels"


# Labels and Descriptions to randomly pick from
label_options = [
    ("fall", "A person is falling to the ground."),
    ("fight", "A violent interaction is observed."),
    ("fire", "Smoke or fire is seen."),
    ("intrusion", "A suspicious person appears."),
    ("normal", "No significant event detected.")
]



# Ensure output dir exists
os.makedirs(output_dir, exist_ok=True)

# Simulate for all video files
for filename in os.listdir(video_dir):
    if not filename.endswith(".mp4"):
        continue

    label, desc = random.choice(label_options)
    confidence = round(random.uniform(0.5, 0.98), 2)
    timestamps = sorted([round(random.uniform(0, 9), 2) for _ in range(random.randint(1, 2))])
    
    metadata = {
        "video": filename,
        "predicted_label": label,
        "confidence": confidence,
        "description": desc,
        "timestamps": timestamps,
        "detected_on": datetime.utcnow().isoformat()
    }

    json_filename = filename.replace(".mp4", ".json")
    json_path = os.path.join(output_dir, json_filename)

    # Save locally
    with open(json_path, "w") as f:
        json.dump(metadata, f)

    
print("🎉 Done generating and uploading metadata files.")
