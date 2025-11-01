#!/usr/bin/env python3
"""
DHT11 Humidity & Temperature Sensor Controller
3-pin sensor: VCC, Data, GND
"""

import time
from typing import Optional, Tuple

class DHT11Controller:
    """Controller for DHT11 (and compatible) sensors.

    This wrapper defers hardware imports so the module can be imported
    on systems without the sensor libraries. It supports DHT11 and DHT22
    via the `sensor_type` parameter.
    """

    def __init__(self, pin: int = 18, sensor_type: str = "DHT11"):
        self.pin = pin
        self.sensor_type = sensor_type.upper()
        self.dht = None
        self.last_reading: Optional[Tuple[float, float]] = None
        self.last_read_time: float = 0.0
        self._libs_available = False
        self.setup_sensor()
        
    def setup_sensor(self):
        """Initialize DHT11 sensor"""
        try:
            # Lazy-import hardware libraries
            import board
            import adafruit_dht

            # Dynamic board pin lookup, e.g. board.D18
            board_pin = getattr(board, f"D{self.pin}", None)
            if board_pin is None:
                raise ValueError(f"GPIO {self.pin} is not present in the board module")

            # Select sensor class
            if self.sensor_type == "DHT11":
                sensor_cls = adafruit_dht.DHT11
            elif self.sensor_type in ("DHT22", "AM2302"):
                sensor_cls = adafruit_dht.DHT22
            else:
                raise ValueError(f"Unsupported sensor type: {self.sensor_type}")

            self.dht = sensor_cls(board_pin)
            self._libs_available = True
            print(f"✅ {self.sensor_type} initialized on GPIO {self.pin}")

        except ImportError:
            print("❌ Adafruit CircuitPython DHT library not installed.")
            print("   Install: pip install adafruit-circuitpython-dht")
            print("   Also: sudo apt-get install libgpiod2")
            self.dht = None
            self._libs_available = False
        except Exception as e:
            print(f"❌ Sensor setup error: {e}")
            self.dht = None
            self._libs_available = False
    
    def read_sensor(self):
        """Read temperature and humidity from DHT11"""
        if not self.dht:
            return None, None
            
        # DHT11 can only be read every 2 seconds
        current_time = time.time()
        if current_time - self.last_read_time < 2:
            if self.last_reading:
                return self.last_reading
            else:
                return None, None
        
        try:
            temperature = self.dht.temperature
            humidity = self.dht.humidity

            if temperature is not None and humidity is not None:
                self.last_reading = (temperature, humidity)
                self.last_read_time = current_time
                return temperature, humidity

            # None values are common on transient failures
            return None, None

        except RuntimeError as e:
            # DHT libraries often raise RuntimeError for failed reads
            print(f"⚠️  Read error: {str(e)}")
            return None, None
        except Exception as e:
            print(f"❌ Unexpected sensor error: {e}")
            return None, None
    
    def get_reading(self):
        """Get formatted sensor reading"""
        temp, humidity = self.read_sensor()
        
        if temp is not None and humidity is not None:
            return {
                'temperature': temp,
                'humidity': humidity,
                'temperature_f': temp * 9/5 + 32,
                'status': 'ok'
            }
        else:
            return {
                'temperature': None,
                'humidity': None,
                'temperature_f': None,
                'status': 'error'
            }
    
    def print_reading(self):
        """Print current sensor reading"""
        reading = self.get_reading()
        
        if reading['status'] == 'ok':
            print(f"🌡️  Temperature: {reading['temperature']:.1f}°C ({reading['temperature_f']:.1f}°F)")
            print(f"💧 Humidity: {reading['humidity']:.1f}%")
        else:
            print("❌ Failed to read sensor (transient read errors are common)")
    
    def monitor(self, interval=5):
        """Continuously monitor sensor"""
        print(f"🔄 Monitoring DHT11 every {interval} seconds...")
        print("Press Ctrl+C to stop")
        
        try:
            while True:
                self.print_reading()
                print("-" * 40)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n🛑 Monitoring stopped")
    
    def cleanup(self):
        """Clean up sensor"""
        if self.dht:
            try:
                exit_fn = getattr(self.dht, "exit", None)
                if callable(exit_fn):
                    exit_fn()
                print("🧹 Sensor cleanup completed")
            except Exception:
                pass

def main():
    """Interactive DHT11 controller"""
    print("\n🌡️💧 DHT11 Humidity & Temperature Sensor")
    print("Commands: read, monitor, continuous, quit")
    print("=" * 50)
    
    import argparse

    parser = argparse.ArgumentParser(description="DHT11 interactive controller")
    parser.add_argument("--pin", type=int, default=18, help="GPIO pin number (eg 18)")
    parser.add_argument("--type", default="DHT11", help="Sensor type: DHT11 or DHT22")
    parser.add_argument("--read", action="store_true", help="Perform single read and exit")
    args = parser.parse_args()

    sensor = DHT11Controller(pin=args.pin, sensor_type=args.type)

    if not sensor._libs_available or not sensor.dht:
        print("❌ Sensor not available or libraries missing.")
        print("   Ensure you are running inside the project's virtualenv and that the libs are installed:")
        print("     pip install adafruit-circuitpython-dht")
        print("     sudo apt-get install libgpiod2")
        return

    if args.read:
        sensor.print_reading()
        sensor.cleanup()
        return

    try:
        while True:
            cmd = input("\n> ").strip().lower()

            if cmd == 'read':
                sensor.print_reading()

            elif cmd == 'monitor':
                try:
                    interval = int(input("Interval in seconds (default 5): ") or "5")
                except ValueError:
                    interval = 5
                sensor.monitor(interval)

            elif cmd == 'continuous':
                sensor.monitor(2)  # Every 2 seconds (DHT11 minimum)

            elif cmd in ['quit', 'exit', 'q']:
                break

            elif cmd == 'help':
                print("Commands:")
                print("  read      - Single reading")
                print("  monitor   - Continuous monitoring (custom interval)")
                print("  continuous- Continuous monitoring (2s interval)")
                print("  quit      - Exit")

            else:
                print("❓ Unknown command. Type 'help' for commands.")

    except KeyboardInterrupt:
        print("\n🛑 Interrupted by user")
    finally:
        sensor.cleanup()

if __name__ == '__main__':
    main()