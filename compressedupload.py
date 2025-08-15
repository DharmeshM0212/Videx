import os
import cv2
import numpy as np
import tensorflow as tf
import base64
import requests

# Load trained model
model = tf.keras.models.load_model("cnn_autoencoder_videxp.h5", compile=False)

# Set paths
input_folder = "C:/Users/DHARMESH M/Documents/Projects/Videxp/CCTV Dataset/Videos/Videos/gun"
output_folder = "compressed_temp"
api_url = "https://tzo5websk3.execute-api.us-east-2.amazonaws.com/prod"  

os.makedirs(output_folder, exist_ok=True)

def compress_video(input_path, output_path):
    cap = cv2.VideoCapture(input_path)
    width, height = 128, 128
    fps = cap.get(cv2.CAP_PROP_FPS) or 15
    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (width, height))
        norm = frame.astype(np.float32) / 255.0
        recon = model.predict(norm[None, ...], verbose=0)[0]
        recon = (recon * 255).astype(np.uint8)
        out.write(recon)

    cap.release()
    out.release()

def upload_to_s3_via_api(file_path):
    with open(file_path, "rb") as f:
        video_bytes = f.read()
        encoded = base64.b64encode(video_bytes).decode("utf-8")

    params = {"filename": os.path.basename(file_path)}
    url = f"{api_url}/UploadCompressedVideoToS3"  # Match your Lambda route

    response = requests.post(
        url,
        params=params,
        data=encoded,
        headers={"Content-Type": "application/octet-stream"}
    )

    print(f"✅ Uploaded: {file_path} | Status: {response.status_code}")
    if response.status_code != 200:
        print("❌ Error:", response.text)

if __name__ == "__main__":
    for fname in os.listdir(input_folder):
        if fname.endswith(".mp4"):
            in_path = os.path.join(input_folder, fname)
            out_path = os.path.join(output_folder, f"compressed_{fname}")
            print(f"🔄 Compressing {fname}...")
            compress_video(in_path, out_path)
            print(f"🚀 Uploading compressed file...")
            upload_to_s3_via_api(out_path)
