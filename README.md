# Gesture Control

Gesture Control is a computer vision project that uses real-time hand tracking and gesture recognition to control desktop actions through a webcam.

The goal is to explore gesture-based human-computer interaction by allowing users to navigate tabs, control windows, switch desktops, launch applications, and trigger custom workflows using hand gestures.

> 🚧 This project is currently a work in progress.

## Planned Features

- Hand detection and real-time landmark tracking
- Finger counting and static gesture recognition
- Switch browser tabs using finger numbers
- Pinch gestures for zooming in and out
- Swipe gestures for switching desktops
- Custom gestures for launching applications and workspaces
- Two-hand gestures such as claps
- Grab-and-drag gestures for moving windows
- Configurable gesture-to-action mappings

## Example Ideas

| Gesture | Action |
|---|---|
| Hold up 3 fingers | Switch to tab 3 |
| Pinch outward | Zoom in |
| Pinch inward | Zoom out |
| Swipe left/right | Switch desktop |
| Double clap | Launch a saved workspace |
| Grab + move hand | Move active window |

## How It Works

The project will follow a general pipeline:

1. Capture live video from the webcam
2. Detect and track hands
3. Extract hand landmarks
4. Recognize static or motion-based gestures
5. Map gestures to configured desktop commands
6. Trigger the corresponding operating-system action

## Tech Stack

Planned technologies include:

- Python
- OpenCV
- MediaPipe
- Computer vision
- macOS automation APIs / keyboard shortcuts

Additional tools and libraries may be added as the project develops.

## Project Status

Current focus:

- [ ] Set up webcam input
- [ ] Detect and track hands
- [ ] Display hand landmarks
- [ ] Recognize finger counts
- [ ] Implement first desktop command

Future functionality will be added incrementally as individual features.

## Goals

This project is being built to explore:

- Computer vision
- Real-time video processing
- Hand landmark detection
- Gesture recognition
- Motion tracking
- Human-computer interaction
- Desktop automation
- Software architecture for real-time systems

## Disclaimer

Gesture Control is an experimental project. Some gestures may trigger desktop actions, so safeguards and confirmation mechanisms may be added for destructive actions such as closing windows or tabs.
