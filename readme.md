# YOLO Object detection Project:
This project performs Car detection and counting using a YOLO Detect model.  

## Features:

It supports:
- Detecting and cars crossing a specified virtual line
- Saving output video
- argparse for CLI execution

##  Requirements:

- Python 3.13.5
- `pip` package manager
- All required Packages in requirements.txt

## Start Guide:
-Open Terminal

# 1. Create Virtual Environment:
```python 
python -m venv venv
venv\Scripts\activate
``` 
# 2. Install Dependencies:
```python
pip install -r requirements.txt
```
# 3. Project Structure:
```
project/
│
├── main.py
├── requirements.txt
│
├── models/
│   └── detection.py
│
├── utils/
│   └── frame_processing.py
│   └── video_processing.py
│   └── args_parse.py
│
└── weights/
    └── yolo11l.pt

```
# 4. Usage:
The script uses following arguments:

**1. --video (required):**

Accepts:
Video path

**2. --model (optional):**

must place model in weights/

**3. --line_y (optional):**

default is 350

**4. --line_x_start (optional):**

default is 350

**5. --line_x_end (optional):**

default is 500

**6.Run on a Video:**
```python
python main.py --video myvideo.mp4
```

# 5. Output Files:
```python
output.mp4
```