# jeeves
# Jeeves - Advanced Voice Assistant

A modular, intelligent voice assistant for Windows with offline capabilities and LLM integration.

## Features

- 🎤 **Voice Recognition** - Google Speech Recognition
- 🔊 **Text-to-Speech** - Piper-ONNX for natural speech
- 🤖 **Local AI** - llama.cpp integration for conversational AI
- 🌤️ **Weather Information** - Real-time weather via Open-Meteo
- 💻 **System Control** - Full Windows automation
- 🌐 **Web Integration** - Google, YouTube, Wikipedia, and more
- 📊 **System Monitoring** - Battery, internet speed, system info
- 🎮 **Interactive Games** - Built-in entertainment

## Project Structure

```
jeeves/
├── main.py                          # Main entry point
├── config.env                       # Configuration file
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── logs/                           # Log files directory
│   └── jeeves.log                  # Main log file (auto-created)
├── temp/                           # Temporary files (auto-created)
├── models/                         # TTS and LLM models
│   ├── en_US-danny-low.onnx       # Piper TTS model
│   └── llama-model.gguf           # LLM model (optional)
└── modules/
    ├── core/
    │   ├── __init__.py
    │   ├── config.py               # Configuration management
    │   ├── logger.py               # Logging system
    │   ├── speech.py               # Text-to-speech engine
    │   ├── listener.py             # Voice recognition
    │   └── assistant.py            # Main orchestrator
    ├── services/
    │   ├── __init__.py
    │   ├── weather.py              # Weather service
    │   ├── system_info.py          # System information
    │   └── llm_service.py          # Local LLM integration
    └── handlers/
        ├── __init__.py
        ├── system_commands.py      # System commands
        ├── app_commands.py         # Application commands
        └── web_commands.py         # Web commands
```

## Installation

### Prerequisites

1. **Python 3.8+**
2. **Piper-TTS** - Download from [rhasspy/piper](https://github.com/rhasspy/piper)
3. **llama.cpp** (Optional) - For AI features from [ggerganov/llama.cpp](https://github.com/ggerganov/llama.cpp)

### Setup Steps

1. **Clone or download the project**

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Download Piper TTS model**
   - Download a voice model from [Piper Voices](https://github.com/rhasspy/piper/blob/master/VOICES.md)
   - Place the `.onnx` file in the `models/` directory
   - Recommended: `en_US-danny-low.onnx` or `en_US-lessac-medium.onnx`

4. **Configure the assistant**
   - Edit `config.env` with your preferences:
   ```env
   NAME=User
   PLACE=New York
   PASSWORD=jeeves
   PIPER_MODEL_PATH=./models/en_US-danny-low.onnx
   PIPER_EXECUTABLE=piper
   VERBOSE_MODE=false
   ```

5. **Optional: Setup LLM for AI mode**
   - Download `llama-cli` from llama.cpp releases
   - Download a GGUF model (e.g., Mistral, Llama, Phi)
   - Update `config.env`:
   ```env
   LLM_MODEL_PATH=./models/your-model.gguf
   LLM_EXECUTABLE=llama-cli
   ```

## Usage

### Starting Jeeves

```bash
python main.py
```

### Voice Activation

Say **"Jeeves"** or your configured password to activate.

### Example Commands

#### System Control
- "Open settings"
- "Lock the system"
- "Shutdown the system"
- "Take screenshot"
- "What time is it?"

#### Web & Search
- "Open YouTube"
- "Search Python tutorial on Google"
- "What is artificial intelligence search on Wikipedia"
- "Play song Hotel California"

#### System Information
- "What's the weather?"
- "What's the temperature?"
- "Battery status"
- "Internet speed"
- "Where am I?"

#### Application Control
- "Open Chrome"
- "Close the window"
- "New tab"
- "Switch window"
- "Minimize all windows"

#### Text & Navigation
- "Type hello world"
- "Copy this"
- "Paste"
- "Scroll down"
- "Find Python"

#### AI Mode
- "Activate AI mode"
  - Then have a conversation with the LLM
  - Say "deactivate" or "exit" to leave AI mode

#### Media Controls
- "Play" / "Pause"
- "Next video"
- "Full screen"
- "Volume up"
- "Mute"

## Configuration Options

### config.env Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `NAME` | Your name | User |
| `PLACE` | Your location for weather | New York |
| `PASSWORD` | Voice activation password | jeeves |
| `PIPER_MODEL_PATH` | Path to Piper TTS model | ./models/en_US-danny-low.onnx |
| `PIPER_EXECUTABLE` | Piper executable path | piper |
| `VERBOSE_MODE` | Detailed responses (true/false) | false |
| `LOG_LEVEL` | Logging level (DEBUG/INFO/WARNING/ERROR) | INFO |
| `LLM_MODEL_PATH` | Path to LLM model | ./models/llama-model.gguf |
| `LLM_EXECUTABLE` | llama.cpp executable | llama-cli |
| `LLM_CONTEXT_SIZE` | LLM context window | 2048 |
| `LLM_TEMPERATURE` | LLM temperature (0-1) | 0.7 |

## Architecture

### Core Modules

- **config.py** - Manages all configuration and environment variables
- **logger.py** - Handles logging to file and console with different levels
- **speech.py** - Text-to-speech engine using Piper-ONNX
- **listener.py** - Voice recognition using Google Speech API
- **assistant.py** - Main orchestrator that ties everything together

### Services

- **weather.py** - Weather information via Open-Meteo API
- **system_info.py** - System monitoring (battery, IP, location, speed)
- **llm_service.py** - Local LLM integration for conversational AI

### Handlers

- **system_commands.py** - System-level operations (shutdown, lock, volume)
- **app_commands.py** - Application control (browser, typing, media)
- **web_commands.py** - Web services (Google, YouTube, Wikipedia)

## Battery Monitoring

Jeeves automatically monitors your battery and will alert you:
- When charger is plugged/unplugged
- When battery is full (100%)
- At 15%, 10%, 5%, and 2% battery levels
- Critical battery warnings

## Time Announcements

Jeeves announces time:
- Every hour on the hour
- With special greetings at 7 AM, 12 PM, 4 PM, and 9 PM

## Logging

All activities are logged to `logs/jeeves.log` with:
- Timestamps
- Log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Command execution status
- Error traces for debugging

## Extending Jeeves

### Adding New Commands

1. **For system commands**: Edit `modules/handlers/system_commands.py`
2. **For app commands**: Edit `modules/handlers/app_commands.py`
3. **For web commands**: Edit `modules/handlers/web_commands.py`
4. **Add command processing**: Edit `modules/core/assistant.py` in `process_command()`

### Adding New Services

Create a new service file in `modules/services/` following this pattern:

```python
from modules.core.logger import get_logger
from modules.core.speech import get_speech_engine

class MyService:
    def __init__(self):
        self.logger = get_logger()
        self.speech = get_speech_engine()
    
    def do_something(self):
        self.speech.speak("Doing something")
        self.logger.info("Action completed")

# Global instance
my_service = None

def get_my_service():
    global my_service
    if my_service is None:
        my_service = MyService()
    return my_service
```

## Troubleshooting

### Microphone Issues
- Ensure microphone permissions are granted
- Test microphone in Windows settings
- Check that your microphone is set as default recording device

### TTS Not Working
- Verify Piper executable is in PATH or provide full path
- Ensure TTS model file exists at the configured path
- Check audio output device is working

### LLM Not Responding
- Verify llama-cli is installed and in PATH
- Check that the model file exists and is a valid GGUF format
- Review logs for specific error messages

### Commands Not Recognized
- Speak clearly and at moderate pace
- Check logs to see what was recognized
- Ensure no background noise interfering with recognition

## Performance Tips

1. **For faster responses**: Set `VERBOSE_MODE=false` in config
2. **For better accuracy**: Use a quality microphone
3. **For lower latency**: Use a smaller Piper TTS model
4. **For better AI**: Use a larger LLM model with more context

## Contributing

Feel free to extend Jeeves with:
- New command handlers
- Additional services
- Improved voice recognition
- Better error handling
- Platform support (macOS, Linux)

## License

This project is provided as-is for educational and personal use.

## Acknowledgments

- **Piper-TTS** by Rhasspy for neural text-to-speech
- **llama.cpp** by Georgi Gerganov for local LLM inference
- **Open-Meteo** for free weather API
- **Google Speech Recognition** for voice recognition
