from scraper.video_scraper import VideoScraper

# Example LEGAL public video (replace with another if needed)
VIDEO_URL = "https://dn721902.ca.archive.org/0/items/tomasparks-watched.201804/20180401-G5CdhwPo5uc-WatchMojo.com-Top%2010%20Biggest%20Scandals%20that%20Cursed%20Movies.ia.mp4"

scraper = VideoScraper()
video_path = scraper.download_video(VIDEO_URL)

print("Downloaded video path:", video_path)
