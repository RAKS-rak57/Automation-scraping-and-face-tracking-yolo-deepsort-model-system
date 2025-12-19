import requests
import os


def download_video(url, save_path, max_size_mb=None):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    print("[INFO] Downloading video...")

    response = requests.get(url, stream=True, timeout=(10, 30))
    response.raise_for_status()

    downloaded = 0
    max_bytes = max_size_mb * 1024 * 1024 if max_size_mb else None

    with open(save_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if not chunk:
                continue

            f.write(chunk)
            downloaded += len(chunk)

            if max_bytes and downloaded > max_bytes:
                raise Exception("File size exceeded limit")

    print("[INFO] Download completed")
