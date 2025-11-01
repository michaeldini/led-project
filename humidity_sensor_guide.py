#!/usr/bin/env python3
"""
Humidity Sensor Guide for Raspberry Pi 5
Common 3-pin sensors: DHT11, DHT22 (AM2302), SHT30, etc.
"""

# =====================================================
# OPTION 1: DHT11/DHT22 using Adafruit CircuitPython
# =====================================================
# Most reliable method for DHT sensors
# Install: pip install adafruit-circuitpython-dht
# Also need: sudo apt-get install libgpiod2

def dht_example():
    """Example using DHT22 with Adafruit library"""
    try:
        import board
        import adafruit_dht
        
        # Pin setup (using board.D18 for GPIO 18)
        dht = adafruit_dht.DHT22(board.D18)
        
        temperature = dht.temperature
        humidity = dht.humidity
        
        print(f"Temperature: {temperature:.1f}°C")
        print(f"Humidity: {humidity:.1f}%")
        
        dht.exit()
        
    except ImportError:
        print("Need to install: pip install adafruit-circuitpython-dht")
    except Exception as e:
        print(f"Sensor error: {e}")

# =====================================================
# OPTION 2: Using w1thermsensor (for DS18B20-like)
# =====================================================
# If it's a temperature sensor with 1-wire protocol

def w1_example():
    """Example for 1-wire temperature sensors"""
    try:
        from w1thermsensor import W1ThermSensor
        
        sensor = W1ThermSensor()
        temperature = sensor.get_temperature()
        print(f"Temperature: {temperature:.1f}°C")
        
    except ImportError:
        print("Need to install: pip install w1thermsensor")

# =====================================================
# OPTION 3: Raw GPIO with gpiozero (for simple sensors)
# =====================================================

from gpiozero import MCP3008, InputDevice
import time

def analog_humidity_example():
    """Example for analog humidity sensors using ADC"""
    try:
        # If using an analog sensor with MCP3008 ADC
        humidity_sensor = MCP3008(channel=0)  # Channel 0 of MCP3008
        
        raw_value = humidity_sensor.value
        humidity = raw_value * 100  # Convert to percentage
        
        print(f"Humidity: {humidity:.1f}%")
        
    except Exception as e:
        print(f"ADC error: {e}")

# =====================================================
# OPTION 4: I2C sensors (SHT30, BME280, etc.)
# =====================================================

def i2c_sensor_example():
    """Example for I2C humidity sensors"""
    try:
        # For BME280 (temperature, humidity, pressure)
        # pip install adafruit-circuitpython-bme280
        import board
        import adafruit_bme280
        
        i2c = board.I2C()
        bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c)
        
        print(f"Temperature: {bme280.temperature:.1f}°C")
        print(f"Humidity: {bme280.relative_humidity:.1f}%")
        print(f"Pressure: {bme280.pressure:.1f} hPa")
        
    except ImportError:
        print("Need I2C libraries")
    except Exception as e:
        print(f"I2C sensor error: {e}")

if __name__ == '__main__':
    print("🌡️ Humidity Sensor Examples")
    print("=" * 40)
    print("1. DHT22 (most common)")
    dht_example()
    print()
    
    print("2. Analog sensor with ADC")
    analog_humidity_example()
    print()
    
    print("3. I2C sensor (BME280)")
    i2c_sensor_example()