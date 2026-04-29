# Pymodoro

![Pymodoro](icons/pymorodo.png)

A minimal Pomodoro timer desktop app built with Python and CustomTkinter.

## Features

- 25-minute work sessions with automatic short (5 min) and long (30 min) breaks
- Bell sound notification when a session ends
- Start, pause, reset, and skip controls
- Color-coded UI — red for work, green for breaks
- Round tracking (long break every 3 rounds)

## Requirements

- Python 3.x
- [customtkinter](https://github.com/TomSchimansky/CustomTkinter)
- pygame

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
```

Install dependencies:

```bash
pip install -r requirment.txt
```

## Run

```bash
python pomodoro.py
```

## Build (macOS)

```bash
pyinstaller Pydoromo.spec
```

The app bundle will be output to `dist/Pymodoro.app`.

## Credits

- **Bell sound**: [Egg Timer, Ticking, Ringing](https://freesound.org/s/468081/) by Kinoton — License: Creative Commons 0

## Project Structure

```
pomodoro.py       # Main application
bell.mp3          # Notification sound
icons/            # App icons
Pydoromo.spec     # PyInstaller build spec
requirment.txt    # Python dependencies
```
