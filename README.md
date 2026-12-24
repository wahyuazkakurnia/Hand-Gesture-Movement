# Hand Gesture Mouse (HGM)

A Windows virtual mouse application that uses a webcam and MediaPipe hand tracking to move the cursor and perform common mouse actions with hand gestures.

## Features

- Move the mouse using the index-finger tip
- Perform left and right mouse clicks
- Perform double clicks
- Scroll up or down
- Smooth cursor movement
- Keep the OpenCV preview window on top

## Gesture Controls

| Action | Gesture |
| --- | --- |
| Move cursor | Point with the index finger |
| Left click | Bring the thumb close to the index-finger tip |
| Double left click | Repeat a left-click gesture within 0.5 seconds |
| Right click | Bring the thumb close to the middle-finger tip |
| Double right click | Repeat a right-click gesture within 0.5 seconds |
| Scroll up/down | Raise the index and middle fingers while lowering the ring and pinky fingers, then move the fingers vertically |
| Exit | Press `Q` while the preview window is focused |

The click and right-click gestures have a one-second delay to help prevent repeated actions.

## Requirements

- Windows
- Python 3.10, 3.11, or 3.12
- A webcam
- Webcam permission enabled for desktop applications

This project uses `pywin32` and Windows-specific APIs, so it does not run natively on Linux or macOS.

## Installation

Clone the repository and enter the project directory:

```powershell
git clone <your-repository-url>
cd HGM
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, activate the environment with Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirement.txt
```

## Running the Application

Make sure the webcam is available, then run:

```powershell
python main.py
```

The application opens a window named `virtual mouse`. Point at the webcam to control the cursor. Press `Q` in the preview window to stop the application.

To verify that OpenCV can access your webcam, run:

```powershell
python test.py
```

## Project Structure

```text
HGM/
|-- main.py                # Application entry point
|-- test.py                # Webcam diagnostic script
|-- requirement.txt        # Python dependencies
|-- config/
|   `-- settings.py        # Screen and gesture configuration values
`-- utils/
    |-- hand_detector.py   # Hand-landmark detection and gesture recognition
    |-- mouse_control.py   # Windows cursor and mouse actions
    `-- smoothing.py       # Cursor-position smoothing
```

## Troubleshooting

### Camera is not opening

- Close other applications that may be using the webcam.
- Check Windows camera privacy settings.
- Run `python test.py` to confirm the camera dimensions and frame rate.
- Confirm that OpenCV can access the correct camera index.

### Mouse movement is unstable

- Improve lighting and keep your hand within the webcam view.
- Keep a plain background behind the hand.
- Position the camera directly in front of you.

### Application exits immediately

- Verify that all dependencies were installed inside the active virtual environment.
- Run `python main.py` from the project root.
- Confirm that `pywin32` is installed on Windows.

## Repository Preparation

Before uploading to GitHub:

1. Make sure the virtual environment and cache folders are not staged.
2. Review files with `git status`.
3. Create the initial commit.
4. Add the GitHub repository as a remote and push:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-repository-url>
git push -u origin main
```
