import requests
from pathlib import Path
from tqdm import tqdm
import uuid

class VideoScraper:
    def __init__(self, save_dir="data/raw_videos"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def download_video(self, video_url):
        filename = f"{uuid.uuid4().hex}.mp4"
        file_path = self.save_dir / filename

        print(f"[INFO] Downloading video from: {video_url}")

        response = requests.get(video_url, stream=True, timeout=15)
        response.raise_for_status()

        with open(file_path, "wb") as f:
            for chunk in tqdm(response.iter_content(chunk_size=1024)):
                if chunk:
                    f.write(chunk)

        print(f"[INFO] Saved video as {file_path}")
        return str(file_path)
