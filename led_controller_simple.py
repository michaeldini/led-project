#!/usr/bin/env python3
"""
Simple console-based LED controller
Clean, no flashing, immediate response
"""

import time
import threading
from gpiozero import LED

class LEDController:
    def __init__(self, pin=17):
        self.led = LED(pin)
        self.blinking = False
        self.blink_thread = None
        
    def on(self):
        """Turn LED on"""
        self.stop_blinking()
        self.led.on()
        print("🔴 LED ON")
        
    def off(self):
        """Turn LED off"""
        self.stop_blinking()
        self.led.off()
        print("⚫ LED OFF")
        
    def blink(self):
        """Start blinking LED"""
        self.stop_blinking()
        self.blinking = True
        self.blink_thread = threading.Thread(target=self._blink_loop, daemon=True)
        self.blink_thread.start()
        print("⚡ LED BLINKING")
        
    def stop_blinking(self):
        """Stop blinking"""
        self.blinking = False
        if self.blink_thread:
            self.blink_thread.join(timeout=0.1)
            
    def _blink_loop(self):
        """Background blinking loop"""
        while self.blinking:
            self.led.on()
            time.sleep(0.5)
            if self.blinking:
                self.led.off()
                time.sleep(0.5)
                
    def status(self):
        """Show current status"""
        if self.blinking:
            print("📊 Status: BLINKING")
        elif self.led.is_lit:
            print("📊 Status: ON")
        else:
            print("📊 Status: OFF")
            
    def cleanup(self):
        """Clean shutdown"""
        self.stop_blinking()
        self.led.close()
        print("🧹 Cleanup completed")

def main():
    """Main interactive loop"""
    controller = LEDController()
    
    print("\n🔴 LED Controller")
    print("Commands: on, off, blink, status, quit")
    print("=" * 40)
    
    try:
        while True:
            cmd = input("\n> ").strip().lower()
            
            if cmd == 'on':
                controller.on()
            elif cmd == 'off':
                controller.off()
            elif cmd == 'blink':
                controller.blink()
            elif cmd == 'status':
                controller.status()
            elif cmd in ['quit', 'exit', 'q']:
                break
            elif cmd == 'help':
                print("Commands: on, off, blink, status, quit")
            else:
                print("❓ Unknown command. Type 'help' for commands.")
                
    except KeyboardInterrupt:
        print("\n🛑 Interrupted by user")
    finally:
        controller.cleanup()

if __name__ == '__main__':
    main()