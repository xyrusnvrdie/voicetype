#!/bin/bash

echo "🎙️ Installing VoiceType..."

# Install system dependencies
echo "📦 Installing system dependencies..."
sudo pacman -S --needed wtype wl-clipboard libnotify python

# Create virtual environment
echo "🐍 Setting up Python environment..."
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Set up .env
if [ ! -f .env ]; then
    cp .env.example .env
    echo ""
    echo "⚠️  Add your Groq API key to .env file:"
    echo "    nano .env"
else
    echo "✅ .env already exists, skipping"
fi

# Get absolute path
INSTALL_PATH="$(pwd)"
PYTHON_PATH="$INSTALL_PATH/.venv/bin/python"
SCRIPT_PATH="$INSTALL_PATH/voicetype.py"

echo ""
echo "✅ VoiceType installed!"
echo ""
echo "📌 Add this to your Hyprland keybinds config:"
echo ""
echo "    bind = SUPER, F5, exec, $PYTHON_PATH $SCRIPT_PATH"
echo ""
echo "Then run: hyprctl reload"
