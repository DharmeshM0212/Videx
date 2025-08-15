import requests
import os

api_url="https://8wwlzfbvs7.execute-api.us-east-2.amazonaws.com/prod/VideoUploadToS3"
folder="C:/Users/DHARMESH M/Documents/Projects/Videxp/CCTV Dataset/Videos/Videos/gun"

def upload_video(file_path):

    try:
        with open(file_path,'rb') as f:
            files = {'file': (os.path.basename(file_path), f, 'video/mp4')}
            response = requests.post(api_url, files=files)

            print(f"✅ Uploaded: {os.path.basename(file_path)} | Status: {response.status_code}")
            if response.status_code != 200:
                print("❌ Error:", response.text)
    except Exception as e:
            print(f"❌ Failed to upload {os.path.basename(file_path)}. Error: {e}")

if __name__ == "__main__":
    for filename in os.listdir(folder):
        if filename.lower().endswith(".mp4"):
            file_path = os.path.join(folder, filename)
            upload_video(file_path)

