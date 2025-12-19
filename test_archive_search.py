from scraper.archive_search import search_archive_video

keyword = "close up face interview"

url = search_archive_video(keyword)
print("Found video URL:", url)
