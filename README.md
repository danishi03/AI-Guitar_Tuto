# 🎸 AI Guitar Coach

AI Guitar Coach is a capstone project that aims to provide real-time feedback to guitar players using audio processing, computer vision, and machine learning.

The system is designed to listen to and eventually observe a guitarist while playing, detect the note being played, and provide feedback on whether the correct note is being played.

## Current Development Status

The project is currently under development.

Current progress:

- [x] Python project environment setup
- [x] Audio recording
- [x] Audio file analysis
- [x] Initial pitch detection using Librosa
- [x] Frequency-to-note conversion
- [ ] Improve pitch detection accuracy
- [ ] Fix harmonic/fundamental frequency detection
- [ ] Real-time pitch detection
- [ ] Computer vision guitar/fret detection
- [ ] Audio + vision integration
- [ ] Real-time coaching feedback
- [ ] User interface

**Current issue:** The pitch detector can sometimes identify a harmonic instead of the fundamental frequency. For example, an A4 note may be detected as E5. This is the current focus of development.

## Project Structure

```text
AI-Guitar-Coach/
│
├── src/
│   ├── audio/
│   │   ├── __init__.py
│   │   ├── analyze_recording.py
│   │   ├── pitch_detector.py
│   │   └── record_audio.py
│   │
│   ├── coaching/
│   ├── vision/
│   └── __init__.py
│
├── tests/
│   ├── __init__.py
│   └── test_pitch_detector.py
│
├── data/
├── models/
├── .gitignore
├── requirements.txt
└── README.md
```

## Technologies

The project currently uses or plans to use:

- Python
- Librosa
- NumPy
- SoundDevice
- OpenCV
- PyTorch
- Ultralytics YOLO
- Machine Learning
- Computer Vision
- Digital Signal Processing

---

# Setup Instructions

## 1. Install Required Software

Before cloning the project, install:

- Python
- Git
- Visual Studio Code

For VS Code, also install the **Python extension**.

## 2. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/danishi03/AI-Guitar_Tuto.git
```

Then enter the project folder:

```bash
cd AI-Guitar_Tuto
```

Open the folder in VS Code:

```bash
code .
```

## 3. Create a Virtual Environment

Each team member should create their own virtual environment.

```bash
python -m venv .venv
```

### Windows PowerShell

Activate it using:

```powershell
.\.venv\Scripts\Activate.ps1
```

After activation, the terminal should show:

```text
(.venv)
```

Do not upload the `.venv` folder to GitHub.

## 4. Install Dependencies

With the virtual environment activated:

```bash
pip install -r requirements.txt
```

> Note: Some dependencies, particularly the CUDA version of PyTorch, may require different installation steps depending on the computer's GPU and operating system.

## 5. Select Python Interpreter in VS Code

Press:

```text
Ctrl + Shift + P
```

Search for:

```text
Python: Select Interpreter
```

Select the Python interpreter inside:

```text
.venv
```

## 6. Test the Project

To record audio:

```bash
python -m src.audio.record_audio
```

To analyze the recorded audio:

```bash
python -m src.audio.analyze_recording
```

---

# Git Workflow for Team Members

Before starting work, get the latest version:

```bash
git pull
```

After making changes:

```bash
git add .
git commit -m "Describe your changes"
git push
```

Team members should pull the latest changes regularly to reduce merge conflicts.

## Important

Do not upload:

- `.venv`
- `.env`
- Temporary `.wav` recordings
- Large AI model files
- Passwords, API keys, or other secrets

These files are excluded through `.gitignore`.

---

# Project Goal

The long-term goal is to create an AI-powered guitar coaching system capable of combining:

**Audio Analysis + Computer Vision + Machine Learning**

to provide real-time feedback while a user plays guitar.

The project will first focus on reliable note and pitch detection before expanding to visual string/fret recognition and real-time coaching.