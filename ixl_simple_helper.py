#!/usr/bin/env python3
"""
IXL Simple Helper
Auto-detect Submit -> Screenshot -> User sends to AI -> Auto-click answer
"""

import time
import os
from datetime import datetime
from PIL import ImageGrab
import pyautogui

# Configuration
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ixl_screenshots")
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ixl_config.txt")

class IXLHelper:
    def __init__(self):
        # Create screenshot directory
        if not os.path.exists(SCREENSHOT_DIR):
            os.makedirs(SCREENSHOT_DIR)
        
        # Get screen size
        self.screen_width, self.screen_height = pyautogui.size()
        print(f"Screen Resolution: {self.screen_width}x{self.screen_height}")
        
        # Safe mode
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.5
        
        # Default positions (will be overridden if config exists)
        # These are relative positions (0.0 to 1.0)
        self.option_rel_positions = {
            1: (0.1500, 0.6500),  # Option 1 - left side, upper
            2: (0.1500, 0.7200),  # Option 2
            3: (0.1500, 0.7900),  # Option 3
            4: (0.1500, 0.8600),  # Option 4
        }
        self.submit_rel_pos = (0.8500, 0.8800)  # Submit button - bottom right
        
        # Load config if exists
        self.load_config()
    
    def load_config(self):
        """Load calibrated positions from config file"""
        if os.path.exists(CONFIG_FILE):
            print(f"Loading config from: {CONFIG_FILE}")
            try:
                with open(CONFIG_FILE, 'r') as f:
                    for line in f:
                        if ':' in line and not line.startswith('#'):
                            parts = line.split(':')
                            name = parts[0].strip()
                            
                            # Parse relative coordinates
                            if '|' in line and 'rel=' in line:
                                rel_part = line.split('rel=')[1].strip()
                                rel_coords = rel_part.strip('()').split(',')
                                if len(rel_coords) == 2:
                                    rel_x = float(rel_coords[0].strip())
                                    rel_y = float(rel_coords[1].strip())
                                    
                                    if name.startswith('option_'):
                                        opt_num = int(name.split('_')[1])
                                        self.option_rel_positions[opt_num] = (rel_x, rel_y)
                                    elif name == 'submit':
                                        self.submit_rel_pos = (rel_x, rel_y)
                print("Config loaded successfully!")
            except Exception as e:
                print(f"Error loading config: {e}")
                print("Using default positions")
        else:
            print("No config file found. Using default positions.")
            print("Run 'python ixl_calibrate.py' to calibrate for your screen.")
    
    def get_absolute_pos(self, rel_pos):
        """Convert relative position to absolute pixels"""
        return (int(self.screen_width * rel_pos[0]), 
                int(self.screen_height * rel_pos[1]))
    
    def screenshot(self, name="question"):
        """Capture screen and save"""
        timestamp = datetime.now().strftime("%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)
        
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        
        return filepath
    
    def click_option(self, option_num):
        """Click on an option"""
        if option_num not in self.option_rel_positions:
            print(f"Invalid option: {option_num}")
            return False
        
        rel_x, rel_y = self.option_rel_positions[option_num]
        x, y = self.get_absolute_pos((rel_x, rel_y))
        
        pyautogui.click(x, y)
        print(f"Clicked Option {option_num} at ({x}, {y})")
        time.sleep(0.3)
        return True
    
    def click_submit(self):
        """Click Submit button"""
        x, y = self.get_absolute_pos(self.submit_rel_pos)
        pyautogui.click(x, y)
        print(f"Clicked Submit at ({x}, {y})")
        time.sleep(2)  # Wait for page response
    
    def show_current_config(self):
        """Display current configuration"""
        print("\n" + "="*50)
        print("CURRENT CONFIGURATION")
        print("="*50)
        print(f"Screen: {self.screen_width}x{self.screen_height}")
        print("\nOption Positions:")
        for num, (rel_x, rel_y) in self.option_rel_positions.items():
            abs_x, abs_y = self.get_absolute_pos((rel_x, rel_y))
            print(f"  Option {num}: ({abs_x}, {abs_y}) [rel: {rel_x:.4f}, {rel_y:.4f}]")
        
        submit_x, submit_y = self.get_absolute_pos(self.submit_rel_pos)
        print(f"\nSubmit: ({submit_x}, {submit_y}) [rel: {self.submit_rel_pos[0]:.4f}, {self.submit_rel_pos[1]:.4f}]")
        print("="*50)
    
    def manual_mode(self):
        """Manual mode: Press Enter to screenshot"""
        print("\n" + "="*50)
        print("MANUAL MODE")
        print("="*50)
        print("Commands:")
        print("  Enter  - Take screenshot")
        print("  1/2/3/4 - Click option 1/2/3/4")
        print("  s      - Click Submit button")
        print("  c      - Show current config")
        print("  q      - Quit\n")
        
        self.show_current_config()
        
        count = 0
        while True:
            cmd = input("> ").strip().lower()
            
            if cmd == 'q':
                break
            elif cmd == '':
                # Screenshot
                filepath = self.screenshot(f"manual_{count}")
                print(f"Screenshot saved: {filepath}")
                print("Send this image to AI for analysis")
                count += 1
            elif cmd in ['1', '2', '3', '4']:
                self.click_option(int(cmd))
            elif cmd == 's':
                self.click_submit()
            elif cmd == 'c':
                self.show_current_config()
            else:
                print("Unknown command")
        
        print(f"\nTotal screenshots: {count}")
    
    def auto_mode(self):
        """Auto mode: Periodic screenshots"""
        print("\n" + "="*50)
        print("AUTO SCREENSHOT MODE")
        print("="*50)
        print("Takes screenshots automatically every N seconds")
        print("Press Ctrl+C to stop\n")
        
        interval = input("Interval in seconds (default 3): ").strip()
        interval = int(interval) if interval.isdigit() else 3
        
        print(f"Starting... Press Ctrl+C to stop\n")
        
        try:
            count = 0
            while True:
                filepath = self.screenshot(f"auto_{count}")
                print(f"[{count}] {filepath}")
                count += 1
                time.sleep(interval)
        except KeyboardInterrupt:
            print(f"\n\nStopped. Total: {count} screenshots")

def main():
    print("="*60)
    print("IXL Helper")
    print("="*60)
    
    helper = IXLHelper()
    
    print("\nSelect mode:")
    print("1. Manual Mode - Press Enter to screenshot, type number to click")
    print("2. Auto Mode - Take screenshots automatically")
    print("3. Calibrate - Run calibration tool first")
    
    choice = input("\nChoice (1/2/3): ").strip()
    
    if choice == "1":
        helper.manual_mode()
    elif choice == "2":
        helper.auto_mode()
    elif choice == "3":
        print("\nRun: python ixl_calibrate.py")
    else:
        print("Invalid choice, using Manual Mode")
        helper.manual_mode()

if __name__ == "__main__":
    main()
