# VoiceType 🎙️

A system-wide push-to-talk speech-to-text tool for Wayland desktops.

Press a hotkey → speak → release → transcript is automatically typed anywhere.

Works in every app: browsers, terminals, editors, chat apps — anything that accepts text input.

## Demo

> Record a GIF here after publishing

## Features

- 🔴 Push-to-talk with a single hotkey
- ⚡ Fast transcription via Groq Whisper API
- 🌍 Works system-wide on Wayland
- 📋 Auto-types text into any focused app
- 🔔 Desktop notifications for recording state
- 🧩 Modular backend system (more backends coming)

## Requirements

- Linux with Wayland
- Hyprland (or any compositor that supports custom keybinds)
- Python 3.10+
- `wtype` — for auto-typing
- `wl-clipboard` — for clipboard support
- `libnotify` — for desktop notifications
- Groq API key (free) — [console.groq.com](https://console.groq.com)

## Installation

### 1. Clone the repo
```bash
git clone https://github.com/xyrusnvrdie/voicetype.git
cd voicetype
```

### 2. Install system dependencies
```bash
sudo pacman -S wtype wl-clipboard libnotify python
```

### 3. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Set up API key
```bash
cp .env.example .env
nano .env  # paste your Groq API key
```

### 5. Add hotkey to Hyprland
Add this to your `~/.config/hypr/conf.d/keybinds.conf`:
```ini
bind = SUPER, F5, exec, /path/to/voicetype/.venv/bin/python /path/to/voicetype/voicetype.py
```

Reload Hyprland:
```bash
hyprctl reload
```

## Usage

- Press `Super + F5` to start recording
- Speak
- Press `Super + F5` again to stop
- Transcript is automatically typed into the focused app

## Backends

| Backend | Status | Requires |
|---|---|---|
| Groq Whisper | ✅ Available | API key |
| Faster-Whisper (local) | 🔜 Coming soon | Nothing |

## License

MIT
