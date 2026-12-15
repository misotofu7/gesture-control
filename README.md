
# 🖐️ Gesture Control

Gesture Control is a computer vision project that uses real-time hand tracking and gesture recognition through a webcam, with the goal of enabling hands-free desktop interaction.

The project explores gesture-based human-computer interaction by allowing users to eventually navigate tabs, control windows, switch desktops, launch applications, and trigger custom workflows using natural hand movements.

> 🚧 This project is currently a work in progress.

## ✨ Current Features

- Real-time webcam input
- Hand detection and landmark tracking
- Visual display of detected hand landmarks
- Finger-counting recognition with terminal output
- Real-time video processing using OpenCV and MediaPipe

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam input and real-time video processing |
| Google MediaPipe | Hand detection and landmark tracking |

Future development may incorporate macOS automation APIs and keyboard shortcuts for desktop interaction.

## ⚙️ Getting Started

### Prerequisites

- Python
- A working webcam
- OpenCV and MediaPipe installed in your Python environment

### Running the Application

1. Open the project folder in your terminal or code editor.
2. Run the following command from the project root:

```bash
python main.py
```

3. Allow camera access if prompted.
4. Hold your hand in front of the camera to begin hand tracking and finger counting.
5. Press `Q` while the camera window is active to exit the application.

## 🧠 How It Works

The current implementation follows this pipeline:

1. Capture live video from the webcam using OpenCV.
2. Detect and track hands using MediaPipe.
3. Extract and display hand landmarks.
4. Analyze detected landmarks to determine the number of raised fingers.
5. Output the detected finger count to the terminal.

Future implementations will extend this pipeline to recognize more complex gestures, map them to desktop commands, and execute corresponding operating-system actions.

## 🚀 Planned Features

- Static and motion-based gesture recognition
- Switch browser tabs using finger numbers
- Pinch gestures for zooming in and out
- Swipe gestures for switching desktops
- Custom gestures for launching applications and workspaces
- Two-hand gestures such as claps
- Grab-and-drag gestures for moving windows
- Configurable gesture-to-action mappings

### Example Gesture Mappings

The following are proposed interactions for future development.

| Gesture | Intended Action |
|---|---|
| Hold up 3 fingers | Switch to browser tab 3 |
| Spread two fingers | Zoom in |
| Pinch two fingers together | Zoom out |
| Swipe left/right | Switch desktop |
| Double clap | Launch a saved workspace |
| Grab and move hand | Move active window |

## 📌 Development Roadmap

- [x] Set up webcam input
- [x] Detect and track hands
- [x] Display hand landmarks
- [x] Implement finger counting
- [ ] Implement first desktop command
- [ ] Recognize motion-based gestures
- [ ] Implement gesture-to-action mappings
- [ ] Reduce accidental gesture activation
- [ ] Support customizable gestures

## 🎯 Learning Objectives

This project is being developed to explore:

- Computer vision
- Real-time video processing
- Hand landmark detection
- Gesture recognition
- Motion tracking
- Human-computer interaction (HCI)
- Desktop automation
- Software architecture for real-time systems

The long-term goal is to create a natural and intuitive way to interact with computers without relying entirely on traditional input devices.

## ⚠️ Disclaimer

Gesture Control is an experimental project. Future desktop automation features may incorporate safeguards to prevent unintended actions, such as accidentally closing windows or tabs.
