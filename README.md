
# 🎯 Automated Face Detection & Tracking Pipeline  
## YOLOv8 + DeepSORT + Keyword-based Video Scraping

---

## 📌 Project Overview

This project is a complete end-to-end computer vision pipeline that:
- Automatically searches and scrapes videos from Archive.org using keywords
- Safely downloads videos with size & time protection
- Detects faces using YOLOv8 Face model
- Tracks faces using DeepSORT with stable IDs
- Falls back automatically to a default video if scraping fails
- Allows runtime selection between auto scraping and fallback mode

---
If you have any doubts please refer omto terminal commands.txt file for further full development

## 🧠 Key Features

✔ Keyword-based automatic video scraping  
✔ Archive.org JSON API based search  
✔ Safe video downloading (time & size controlled)  
✔ Robust fallback mechanism  
✔ YOLOv8 face detection  
✔ DeepSORT multi-object tracking  
✔ CLI mode selection  
✔ Local / Online fallback support  

---

## 🗂️ Project Structure

face_tracking_project/
├── advanced/
│   └── yolo_deepsort.py
├── scraper/
│   ├── archive_search.py
│   └── video_fetcher.py
├── data/
│   ├── raw_videos/
│   └── processed_videos/
├── models/
│   └── yolov8n-face.pt
├── venv/
└── README.md

---

## 🛠️ Tech Stack

- Python 3.10+
- OpenCV
- Ultralytics YOLOv8
- DeepSORT (deep-sort-realtime)
- Requests
- MediaPipe

---

## 🔧 Setup Instructions

### Python Installation
Download Python 3.10 or 3.11 from:
https://www.python.org/downloads/

Ensure “Add Python to PATH” is enabled.

---

### Virtual Environment Setup

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

---

### Install Dependencies

pip install --upgrade pip  
pip install opencv-python  
pip install ultralytics  
pip install deep-sort-realtime  
pip install mediapipe  
pip install requests  
pip install omegaconf  

---

## 📥 YOLOv8 Face Model

Create a models folder and place:

models/yolov8n-face.pt

you can download the yollov8n-face.pt file from this site 

https://github.com/Manpreet-kour/Face_recognition/blob/main/yolov8n-face.pt
---

## 🔍 How Scraping Works

1. Keyword search via Archive.org Advanced Search API  
2. Metadata verification for valid MP4 files  
3. Safe stream-based download  
4. Automatic fallback if scraping fails  
5. you can download videos from this platform and can try it out
   https://free-stock.video/human-face
---

## 🎛️ Runtime Modes

### AUTO MODE
python -m advanced.yolo_deepsort --mode auto

Flow:
Scrape → Download → Detect & Track  
If fail → Fallback → Detect & Track

---

### FALLBACK MODE
python -m advanced.yolo_deepsort --mode fallback

Flow:
Fallback Video → Detect & Track

---

## 📼 Fallback Video Options

Online:
https://archive.org/download/ElephantsDream/ed_1024_512kb.mp4

Local:
data/raw_videos/elephant_dream.mp4

---

## 🎥 Output

Processed video saved to:
data/processed_videos/yolo_deepsort_output.mp4

---

## 🧠 Why YOLOv8 + DeepSORT

YOLOv8 provides fast face detection  
DeepSORT ensures stable tracking IDs  

---

## 🧯 Reliability

✔ Scrape failure handled  
✔ Fallback guaranteed  
✔ No corrupted outputs  
✔ Safe network handling  

---

## 🧪 Run Project

Activate venv  
python -m advanced.yolo_deepsort --mode auto

Press Q to exit.

---

## 🧠 Interview Ready Summary

“This project implements a modular face tracking pipeline with automated keyword-based video scraping, YOLOv8 face detection, and DeepSORT tracking. It includes error handling, fallback mechanisms, and production-level structure.”

---

## 🚀 Future Enhancements

- CLI keyword input
- Batch processing
- Docker support
- GUI mode selection

---

## ✅ Final Note

This project is production-structured, resume-ready, and interview-strong.

## Notes
This repository includes pretrained model weights.
For public distribution, model files should be excluded.
