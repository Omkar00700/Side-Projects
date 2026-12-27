# Live Footage Detector

A Windows desktop prototype that detects people in a live camera feed and displays a running count. Built with Python, OpenCV, and Ultralytics YOLO11 Pose. The default input is the DroidCam Client preview.

## Features

- Live person bounding boxes and count
- Landscape display with aspect ratio preserved
- Keyboard rotation and configurable detection confidence
- Visual Studio solution and Python command-line support
- Local inference without saving footage or identifying faces

## Requirements

- Windows 10 or 11 and Python 3.11 (64-bit)
- DroidCam on your phone and DroidCam Client on your PC, or another webcam
- Visual Studio with the **Python development** workload if you want to use the solution

## Setup

Clone or download this repository, then open PowerShell in the project folder. Create an environment and install the dependencies.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The included `yolo11n-pose.pt` model is loaded locally. The first run may take a few seconds while Python loads the model.

## Run with DroidCam

1. Connect your phone to DroidCam Client and confirm its preview is live.
2. Keep the client open and unminimized. The preview capture expects the **DroidCam Controls** dock on the right and the default source layout used by this project.
3. Run the detector.

```powershell
.\.venv\Scripts\python.exe main.py
```

The default rotation is 90 degrees clockwise. Press **R** in the detector window to rotate again, or **Q** to quit.

## Other camera inputs

For a webcam, pass its index and set rotation for an upright image.

```powershell
.\.venv\Scripts\python.exe main.py --source 0 --rotate 0
```

For a compatible video stream URL, pass the URL as `--source`. Increase `--confidence` to reduce false positives, which can also cause missed detections.

```powershell
.\.venv\Scripts\python.exe main.py --source 0 --rotate 0 --confidence 0.8
```

Open `LiveFootageDetector.sln` in Visual Studio and select the `.venv` Python environment to run `main.py` with F5.

## Publish to GitHub

Create an empty repository on GitHub, then open PowerShell in this project folder. If the folder is not already a Git repository, run `git init -b main` first. Review the files before committing.

```powershell
git status --short
git add .
git diff --cached --stat
git commit -m "Initial live footage detector"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your repository URL. The `.gitignore` excludes the virtual environment, caches, logs, and local captures. The model file is included in the repository.

## Troubleshooting

- **No DroidCam preview** — Start the phone stream and keep the client unminimized. Check that the dock and source layout match the expected crop in `droidcam_preview.py`.
- **Sideways image** — Press **R**, or use `--rotate 0`, `90`, `180`, or `270`.
- **Missed people** — Improve lighting and camera placement. Try a lower confidence threshold.
- **False detections** — Try `--confidence 0.8`. This prototype is unsuitable as the sole basis for security decisions.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Camera input, person detection, and display |
| `droidcam_preview.py` | Windows capture of the DroidCam preview |
| `yolo11n-pose.pt` | Pretrained YOLO11 Pose weights |
| `requirements.txt` | Python dependencies |
| `LiveFootageDetector.sln` | Visual Studio solution |
| `third_party/` | Upstream license and model attribution |

## Privacy and licensing

Use the camera with the permission of people who may appear in the feed. The application does not save images or identify individuals.

YOLO11 and its pretrained weights are offered under AGPL-3.0 or an Ultralytics Enterprise license. The upstream license is included in `third_party/ULTRALYTICS-LICENSE.txt`. Review the [YOLO11 documentation](https://docs.ultralytics.com/models/yolo11/) and [Ultralytics licensing terms](https://www.ultralytics.com/license) before redistributing or deploying the project. No license has been selected here for the original project code.
