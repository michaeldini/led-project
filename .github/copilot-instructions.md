# LED Project - AI Coding Agent Instructions

## Project Overview
Simple Raspberry Pi 5 project to control 3 LEDs via user input. First hardware control project using Python 3.14 and UV package management.

## Hardware Setup
- **Platform**: Raspberry Pi 5 (running live on device)
- **Hardware**: 3 individual LEDs connected to GPIO pins
- **Goal**: User input controls LED states (on/off, patterns)

## Development Environment
- **Python Version**: 3.14.0 (managed by UV)
- **Virtual Environment**: `.venv/` (UV-managed, prompt: `led-project`)
- **Package Manager**: UV (modern Python package manager)
- **Running on**: Raspberry Pi 5 hardware

## Key Dependencies
Essential packages for this specific project:
```bash
# GPIO control (primary dependency)
uv add gpiozero

# Web GUI interface
uv add flask           # For web-based toggle button interface
```

## GPIO Pin Management
- Use GPIO pins that support standard output (avoid special-purpose pins)
- Common safe pins for LEDs: GPIO 18, 19, 20, 21
- Always include proper cleanup in scripts (`GPIO.cleanup()` or context managers)

## Basic Code Pattern
Flask web interface with LED control structure:
```python
from flask import Flask, render_template, request, jsonify
from gpiozero import LED
import atexit

app = Flask(__name__)

# Global LED objects
leds = {}

def initialize_leds():
    global leds
    leds[1] = LED(18)
    leds[2] = LED(19) 
    leds[3] = LED(20)

@app.route('/')
def index():
    led_states = {}
    for led_num, led in leds.items():
        led_states[led_num] = {
            'is_on': led.is_lit,
            'label': f'LED {led_num}',
            'pin': led.pin.number
        }
    return render_template('index.html', led_states=led_states)

@app.route('/toggle_led/<int:led_num>', methods=['POST'])
def toggle_led(led_num):
    leds[led_num].toggle()
    return jsonify({'success': True, 'is_on': leds[led_num].is_lit})
```

## Flask Web Interface Approach
- **Web interface**: Accessible from any device on the network  
- **Toggle buttons**: Interactive HTML buttons with JavaScript
- **Global LED objects**: Persistent LED state across requests
- **JSON API**: RESTful endpoints for LED control
- **HTML templates**: Responsive design with modern CSS

## Raspberry Pi 5 Specifics
- GPIO pins work the same as previous Pi models
- No special configuration needed for basic LED output
- Default GPIO library (`gpiozero`) handles Pi 5 automatically
- Standard resistors (220Ω-330Ω) typically needed for LED protection

## Development Workflow
```bash
# Test GPIO access (run as regular user, not sudo)
python -c "from gpiozero import LED; led = LED(18); led.on(); led.off(); led.close()"

# Run Flask web interface
python main_flask.py

# Or run command-line interface
python main_cli.py

# Access web GUI at http://localhost:5000 or http://[pi-ip]:5000
```

## Project Structure (Keep Simple)
```
led-project/
├── main_flask.py     # Flask web interface (recommended)
├── main_cli.py       # Command-line interface
├── config.py         # Pin assignments and settings
├── templates/        # HTML templates for web interface
│   ├── index.html   # Main control page
│   └── error.html   # Error handling page
└── README.md         # Documentation
```

## Common Gotchas
- Always call `.close()` on LED objects when done
- Use try/finally blocks to ensure GPIO cleanup
- Test with one LED first before expanding to all 3
- Flask uses global LED objects - initialize once at startup
- Use `atexit.register()` to ensure cleanup when Flask app shuts down
- Handle GPIO errors gracefully with try/except blocks