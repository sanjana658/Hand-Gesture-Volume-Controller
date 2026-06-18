# Gesture Volume Controller 🎵✋

A real-time Computer Vision project that allows users to control their Mac system volume using hand gestures.

The application uses OpenCV and MediaPipe to detect hand landmarks, track the distance between the thumb and index finger, and map that distance to the system volume level. The volume can be adjusted without touching the keyboard or mouse.

## Features

* Real-time hand tracking using webcam
* Thumb and index finger detection
* Distance-based volume control
* Dynamic volume percentage display
* Interactive volume bar visualization
* macOS system volume integration
* Touch-free Human Computer Interaction (HCI)

## Tech Stack

* Python
* OpenCV
* MediaPipe
* NumPy
* AppleScript (macOS)

## How It Works

1. Webcam captures live video.
2. MediaPipe detects hand landmarks.
3. Thumb tip (Landmark 4) and Index tip (Landmark 8) are tracked.
4. Distance between fingertips is calculated.
5. Distance is mapped to a volume range (0–100%).
6. macOS system volume is updated in real time.

## Project Workflow

Webcam
↓
OpenCV
↓
MediaPipe Hand Tracking
↓
Landmark Detection
↓
Distance Calculation
↓
Volume Mapping
↓
macOS System Volume Control

## Installation

Clone the repository:

git clone https://github.com/your-username/gesture-volume-controller.git

Navigate to the project folder:

cd gesture-volume-controller

Install dependencies:

pip install -r requirements.txt

Run the application:

python hand_tracking.py

## Controls

* Move thumb and index finger closer → Decrease volume
* Move thumb and index finger apart → Increase volume
* Press Q to quit the application

## Future Enhancements

* Gesture-based media controls
* Air Mouse functionality
* Brightness control using hand gestures
* Multi-hand support
* Custom gesture recognition

## Learning Outcomes

This project demonstrates:

* Computer Vision
* Hand Landmark Detection
* Real-Time Video Processing
* Human Computer Interaction (HCI)
* System Automation using Python

## Author

Sanjana Thanabalan
Artificial Intelligence & Data Science Student
