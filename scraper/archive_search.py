import requests

MAX_SIZE_MB = 150


def search_archive_video(keyword, rows=5):
    search_url = "https://archive.org/advancedsearch.php"

    params = {
        "q": f"{keyword} AND mediatype:movies",
        "fl[]": "identifier",
        "rows": rows,
        "page": 1,
        "output": "json"
    }

    r = requests.get(search_url, params=params, timeout=10)
    r.raise_for_status()
    docs = r.json()["response"]["docs"]

    if not docs:
        raise Exception("No videos found")

    for doc in docs:
        identifier = doc["identifier"]

        meta_url = f"https://archive.org/metadata/{identifier}"
        meta = requests.get(meta_url, timeout=10).json()

        files = meta.get("files", [])

        for f in files:
            name = f.get("name", "")
            size = int(f.get("size", 0))

            size_mb = size / (1024 * 1024)

            if name.endswith(".mp4") and size_mb <= MAX_SIZE_MB:
                return f"https://archive.org/download/{identifier}/{name}"

    raise Exception("No MP4 under size limit found")
