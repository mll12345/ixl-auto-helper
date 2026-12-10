#!/usr/bin/env python3
"""
IXL Coordinate Calibrator
Helps you find the correct click positions for options and Submit button
"""

import time
import os
from datetime import datetime
from PIL import ImageGrab
import pyautogui

class Calibrator:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()
        print(f"Screen Resolution: {self.screen_width}x{self.screen_height}")
        print()
        
        # Safe mode - fail-safe enabled
        pyautogui.FAILSAFE = True
        
    def show_mouse_position(self):
        """Continuously show mouse position"""
        print("="*60)
        print("MOUSE POSITION TRACKER")
        print("="*60)
        print("Move your mouse to the target positions")
        print("Press Ctrl+C to stop and record position\n")
        
        try:
            while True:
                x, y = pyautogui.position()
                rel_x = x / self.screen_width
                rel_y = y / self.screen_height
                print(f"Position: ({x:4d}, {y:4d}) | Relative: ({rel_x:.4f}, {rel_y:.4f})", end="\r")
                time.sleep(0.05)
        except KeyboardInterrupt:
            x, y = pyautogui.position()
            rel_x = x / self.screen_width
            rel_y = y / self.screen_height
            print(f"\n\nLast Position: ({x}, {y})")
            print(f"Relative: ({rel_x:.4f}, {rel_y:.4f})")
            return x, y, rel_x, rel_y
    
    def calibrate_all_positions(self):
        """Guide user to calibrate all positions"""
        print("="*60)
        print("IXL POSITION CALIBRATION")
        print("="*60)
        print("\nWe will calibrate 5 positions:")
        print("1. Option 1 (first answer choice)")
        print("2. Option 2 (second answer choice)")
        print("3. Option 3 (third answer choice)")
        print("4. Option 4 (fourth answer choice)")
        print("5. Submit button")
        print()
        
        positions = {}
        
        for i in range(1, 5):
            input(f"\nMove mouse to OPTION {i} and press Enter...")
            x, y, rel_x, rel_y = self.show_mouse_position()
            positions[f'option_{i}'] = {
                'x': x, 'y': y,
                'rel_x': rel_x, 'rel_y': rel_y
            }
            print(f"✓ Option {i} recorded: ({x}, {y})")
        
        input(f"\nMove mouse to SUBMIT button and press Enter...")
        x, y, rel_x, rel_y = self.show_mouse_position()
        positions['submit'] = {
            'x': x, 'y': y,
            'rel_x': rel_x, 'rel_y': rel_y
        }
        print(f"✓ Submit recorded: ({x}, {y})")
        
        return positions
    
    def test_clicks(self, positions):
        """Test the calibrated positions"""
        print("\n" + "="*60)
        print("TEST CLICKS")
        print("="*60)
        print("The program will click on each position to verify")
        print("Make sure your IXL window is visible!")
        print("Press Ctrl+C to cancel\n")
        
        input("Press Enter to start testing (you have 3 seconds to position mouse)...")
        time.sleep(3)
        
        try:
            for i in range(1, 5):
                key = f'option_{i}'
                if key in positions:
                    x, y = positions[key]['x'], positions[key]['y']
                    print(f"Clicking Option {i} at ({x}, {y})...")
                    pyautogui.click(x, y)
                    time.sleep(1)
            
            if 'submit' in positions:
                x, y = positions['submit']['x'], positions['submit']['y']
                print(f"Clicking Submit at ({x}, {y})...")
                pyautogui.click(x, y)
                
        except KeyboardInterrupt:
            print("\nTest cancelled")
    
    def generate_config(self, positions):
        """Generate Python config code"""
        print("\n" + "="*60)
        print("GENERATED CONFIGURATION")
        print("="*60)
        print("\nCopy this code into ixl_simple_helper.py:")
        print("-"*60)
        
        print("\n# Option positions (calibrated)")
        print("self.option_positions = {")
        for i in range(1, 5):
            key = f'option_{i}'
            if key in positions:
                p = positions[key]
                print(f"    {i}: (int(self.screen_width * {p['rel_x']:.4f}), int(self.screen_height * {p['rel_y']:.4f})),  # Option {i}")
        print("}")
        
        print("\n# Submit button position (calibrated)")
        if 'submit' in positions:
            p = positions['submit']
            print(f"self.submit_pos = (int(self.screen_width * {p['rel_x']:.4f}), int(self.screen_height * {p['rel_y']:.4f}))")
        
        print("-"*60)
        
        # Also save to file
        config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ixl_config.txt")
        with open(config_file, 'w') as f:
            f.write("# IXL Calibrated Positions\n")
            f.write(f"# Screen: {self.screen_width}x{self.screen_height}\n")
            f.write(f"# Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            for name, pos in positions.items():
                f.write(f"{name}: ({pos['x']}, {pos['y']}) | rel=({pos['rel_x']:.4f}, {pos['rel_y']:.4f})\n")
        
        print(f"\n✓ Config also saved to: {config_file}")

def main():
    print("="*60)
    print("IXL Coordinate Calibrator")
    print("="*60)
    print("\nThis tool helps you find the correct click positions")
    print("for the IXL auto-helper to work properly.\n")
    
    calibrator = Calibrator()
    
    print("\nSelect mode:")
    print("1. Full Calibration - Record all 5 positions")
    print("2. Quick Track - Just show mouse position")
    print("3. Test Current Config - Test existing positions")
    
    choice = input("\nChoice (1/2/3): ").strip()
    
    if choice == "1":
        positions = calibrator.calibrate_all_positions()
        calibrator.generate_config(positions)
        
        test = input("\nTest these positions now? (y/n): ").strip().lower()
        if test == 'y':
            calibrator.test_clicks(positions)
            
    elif choice == "2":
        print("\nShowing mouse position (Ctrl+C to stop)...")
        try:
            while True:
                x, y = pyautogui.position()
                rel_x = x / calibrator.screen_width
                rel_y = y / calibrator.screen_height
                print(f"Position: ({x:4d}, {y:4d}) | Relative: ({rel_x:.4f}, {rel_y:.4f})", end="\r")
                time.sleep(0.05)
        except KeyboardInterrupt:
            print("\nStopped")
            
    elif choice == "3":
        # Load from file if exists
        config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ixl_config.txt")
        if os.path.exists(config_file):
            print(f"\nLoading config from: {config_file}")
            positions = {}
            with open(config_file, 'r') as f:
                for line in f:
                    if ':' in line and not line.startswith('#'):
                        parts = line.split(':')
                        if len(parts) >= 2:
                            name = parts[0].strip()
                            # Parse coordinates
                            coord_part = parts[1].split('|')[0].strip()
                            coords = coord_part.strip('()').split(',')
                            if len(coords) == 2:
                                x = int(coords[0].strip())
                                y = int(coords[1].strip())
                                positions[name] = {'x': x, 'y': y}
            
            calibrator.test_clicks(positions)
        else:
            print("No config file found. Run Full Calibration first.")
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
