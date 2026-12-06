# Real-Time Facial Motion Tracking and 2D Avatar Animation System

## Project Overview

This project is a real-time facial motion tracking and 2D avatar animation system developed using Python, OpenCV, MediaPipe, and Pygame.

The system captures facial movements through a webcam, detects facial expressions and head movements, and translates them into corresponding animations on a 2D avatar.




## Live Project Demo

Watch the complete project demonstration:

[![Real-Time Facial Motion Tracking and 2D Avatar Animation](https://img.youtube.com/vi/ePVzR__foiU/maxresdefault.jpg)](https://youtu.be/ePVzR__foiU)

**Demo Highlights:**
- Real-time face tracking using MediaPipe
- Eye blink and smile detection
- Mouth and eyebrow movement detection
- Head pose estimation
- Real-time 2D avatar animation

[Click here to watch the full demo on YouTube](https://youtu.be/ePVzR__foiU)




## Project Screenshots

### 1. Application Interface
![Application Interface](screenshots/application.png)

### 2. Facial Expression Detection
![Facial Expressions](screenshots/facial_expressions.png)

### 3. Head Movement Tracking
![Head Movements](screenshots/head_movements.png)


## Features

- Real-time face tracking using MediaPipe.
- Eye blink detection.
- Smile detection.
- Mouth-open detection.
- Eyebrow movement detection.
- Head pose estimation:
  - Head turned left and right.
  - Looking up and down.
  - Head tilted left and right.
- Real-time 2D avatar animation.
- Live webcam feed and facial movement information.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Pygame
- Matplotlib
- Pandas

## Project Structure

```text
Facial-Animation-System/
│
├── main.py
├── face_tracking.py
├── expression_detection.py
├── head_pose.py
├── avatar.py
├── requirements.txt
├── .gitignore
│
├── models/
│   └── face_landmarker.task
│
├── assets/
│   ├── neutral.png
│   ├── blink.png
│   ├── smile.png
│   ├── mouth_open.png
│   ├── eyebrows_up.png
│   └── head movement images
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sampathkumarpujari0806/Facial-Animation-System.git
cd Facial-Animation-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the project

```bash
python main.py
```

Make sure your webcam is connected and the MediaPipe model file is available in the models folder.

## How It Works

1. The webcam captures live facial input.
2. MediaPipe Face Landmarker detects facial landmarks and blendshape scores.
3. Facial expression detection identifies eye blinks, smiles, mouth movements, and eyebrow movements.
4. Head pose estimation calculates head orientation.
5. The detected movements are mapped to corresponding 2D avatar images.
6. Pygame displays the animated avatar in real time.

## Future Improvements

- Add more natural avatar transitions.
- Improve facial movement accuracy.
- Support multiple avatar designs.
- Add customizable avatar controls.

## Author

Pujari Sampath Kumar  <br>
🎓 B.Tech <br>
📧 Email: sampathkumarpujari4@gmail.com  <br>
🔗 LinkedIn:http://www.linkedin.com/in/sampathkumarpujari  <br>
💻 GitHub: https://github.com/Sampathkumarpujari0806

**Project Category:** Machine Learning | Computer Vision | Real-Time Animation
