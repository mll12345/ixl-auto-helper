#!/usr/bin/env python3
"""
IXL Smart Helper
Uses image recognition to find Submit button and options automatically
"""

import time
import os
from datetime import datetime
from PIL import ImageGrab, Image
import pyautogui
import cv2
import numpy as np

# Configuration
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ixl_screenshots")

class SmartIXLHelper:
    def __init__(self):
        if not os.path.exists(SCREENSHOT_DIR):
            os.makedirs(SCREENSHOT_DIR)
        
        self.screen_width, self.screen_height = pyautogui.size()
        print(f"Screen: {self.screen_width}x{self.screen_height}")
        
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.3
        
        # Detection regions (relative coordinates)
        # These define WHERE to look for elements, not exact positions
        self.option_region = (0.05, 0.50, 0.50, 0.90)  # Left side, middle to bottom
        self.submit_region = (0.70, 0.80, 0.95, 0.95)  # Bottom right corner
    
    def screenshot(self, name="question"):
        """Capture screen"""
        timestamp = datetime.now().strftime("%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)
        
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        return filepath, screenshot
    
    def find_colored_options(self, screenshot):
        """Find option radio buttons by their blue/green color"""
        # Convert to OpenCV format
        img = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
        # Define color ranges for IXL option buttons (blue/green circles)
        # These are approximate - may need adjustment
        lower_blue = np.array([80, 100, 150])
        upper_blue = np.array([140, 200, 255])
        
        # Create mask for blue colors
        mask = cv2.inRange(img, lower_blue, upper_blue)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        options = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            # Filter by size (radio buttons are small)
            if 50 < area < 500:
                M = cv2.moments(cnt)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    options.append((cx, cy))
        
        # Sort by Y position (top to bottom)
        options.sort(key=lambda p: p[1])
        
        return options[:4]  # Return max 4 options
    
    def find_submit_button(self, screenshot):
        """Find Submit button by color and position"""
        img = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
        # Look for green button (IXL Submit is usually green)
        lower_green = np.array([0, 150, 0])
        upper_green = np.array([100, 255, 100])
        
        mask = cv2.inRange(img, lower_green, upper_green)
        
        # Find contours in bottom right region only
        h, w = img.shape[:2]
        x1, y1 = int(w * 0.70), int(h * 0.80)
        x2, y2 = int(w * 0.95), int(h * 0.95)
        
        region_mask = np.zeros_like(mask)
        region_mask[y1:y2, x1:x2] = mask[y1:y2, x1:x2]
        
        contours, _ = cv2.findContours(region_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Find largest contour (the button)
            largest = max(contours, key=cv2.contourArea)
            M = cv2.moments(largest)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                return (cx, cy)
        
        return None
    
    def scan_screen(self):
        """Scan screen and find all interactive elements"""
        filepath, screenshot = self.screenshot("scan")
        
        print("Scanning screen...")
        options = self.find_colored_options(screenshot)
        submit = self.find_submit_button(screenshot)
        
        print(f"\nFound {len(options)} options:")
        for i, (x, y) in enumerate(options, 1):
            print(f"  Option {i}: ({x}, {y})")
        
        if submit:
            print(f"  Submit: {submit}")
        else:
            print("  Submit: Not found (using default position)")
            submit = (int(self.screen_width * 0.85), int(self.screen_height * 0.88))
        
        return options, submit, filepath
    
    def click_at(self, x, y, description=""):
        """Click at specific coordinates"""
        pyautogui.click(x, y)
        if description:
            print(f"Clicked {description} at ({x}, {y})")
        time.sleep(0.5)
    
    def interactive_mode(self):
        """Interactive mode with auto-detection"""
        print("\n" + "="*60)
        print("SMART INTERACTIVE MODE")
        print("="*60)
        print("Commands:")
        print("  scan   - Scan screen and detect elements")
        print("  1/2/3/4 - Click detected option")
        print("  s      - Click Submit")
        print("  ss     - Screenshot only")
        print("  q      - Quit\n")
        
        detected_options = []
        submit_pos = None
        
        while True:
            cmd = input("> ").strip().lower()
            
            if cmd == 'q':
                break
            elif cmd == 'scan':
                detected_options, submit_pos, filepath = self.scan_screen()
                print(f"\nScreenshot: {filepath}")
            elif cmd == 'ss':
                filepath, _ = self.screenshot("manual")
                print(f"Screenshot: {filepath}")
            elif cmd in ['1', '2', '3', '4']:
                opt_num = int(cmd)
                if opt_num <= len(detected_options):
                    x, y = detected_options[opt_num - 1]
                    self.click_at(x, y, f"Option {opt_num}")
                else:
                    print(f"Option {opt_num} not detected. Run 'scan' first.")
            elif cmd == 's':
                if submit_pos:
                    self.click_at(submit_pos[0], submit_pos[1], "Submit")
                else:
                    print("Submit position not detected. Run 'scan' first.")
            else:
                print("Unknown command")

def main():
    print("="*60)
    print("IXL Smart Helper")
    print("="*60)
    print("Uses image recognition to find elements\n")
    
    helper = SmartIXLHelper()
    helper.interactive_mode()

if __name__ == "__main__":
    main()
