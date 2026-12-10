#!/usr/bin/env python3
"""
IXL 自动答题助手
功能：监控屏幕 -> 截图 -> AI分析 -> 自动填写答案
"""

import time
import json
import base64
import requests
import pyautogui
import cv2
import numpy as np
from PIL import Image, ImageGrab
import pytesseract
import os
import sys
from datetime import datetime

# 配置
class Config:
    # 截图保存路径
    SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
    # 检查间隔（秒）
    CHECK_INTERVAL = 2
    # Submit 按钮检测区域（可根据屏幕分辨率调整）
    SUBMIT_REGION = None  # None 表示全屏检测，或设置为 (left, top, right, bottom)
    # AI API 配置（全部从环境变量注入，仓库内不含任何真实地址或密钥）
    #   IXL_AI_API_URL   —— 接口地址，缺省 http://localhost:3000/api/chat
    #   IXL_AI_API_KEY   —— 接口密钥，缺省为空（本地服务通常不需要）
    AI_API_URL = os.environ.get("IXL_AI_API_URL", "http://localhost:3000/api/chat")
    AI_API_KEY = os.environ.get("IXL_AI_API_KEY", "")
    # 置信度阈值
    CONFIDENCE_THRESHOLD = 0.7

class IXLAutoHelper:
    def __init__(self):
        self.ensure_directories()
        self.last_screenshot = None
        self.is_running = False
        
    def ensure_directories(self):
        """确保必要的目录存在"""
        if not os.path.exists(Config.SCREENSHOT_DIR):
            os.makedirs(Config.SCREENSHOT_DIR)
            
    def capture_screen(self, region=None):
        """截取屏幕"""
        screenshot = ImageGrab.grab(bbox=region)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(Config.SCREENSHOT_DIR, f"screenshot_{timestamp}.png")
        screenshot.save(filepath)
        return screenshot, filepath
    
    def detect_submit_button(self, image):
        """检测 Submit 按钮是否存在"""
        # 转换为 OpenCV 格式
        cv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # 使用 OCR 检测 "Submit" 文字
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        
        # 检查是否包含 Submit 相关文字
        submit_keywords = ['Submit', 'submit', 'SUBMIT', '提交']
        for keyword in submit_keywords:
            if keyword in text:
                return True, text
        
        return False, text
    
    def encode_image_to_base64(self, image_path):
        """将图片转换为 base64"""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def analyze_with_ai(self, image_path, extracted_text):
        """发送给 AI 分析"""
        base64_image = self.encode_image_to_base64(image_path)
        
        prompt = f"""你是一个 IXL 英语练习助手。请分析这张 IXL 阅读理解题的截图。

从截图中提取的文字：
{extracted_text}

请分析：
1. 文章的主要内容是什么？
2. 问题的正确答案应该是哪个选项？（选项1、选项2、选项3或选项4）
3. 为什么这个答案是正确的？

请以 JSON 格式回复：
{{
    "article_summary": "文章摘要",
    "correct_option": "选项X",
    "reasoning": "选择理由"
}}
"""

        try:
            # 这里调用 AI API（地址与密钥由环境变量注入，见 Config）
            headers = {}
            if Config.AI_API_KEY:
                headers["Authorization"] = f"Bearer {Config.AI_API_KEY}"
            response = requests.post(
                Config.AI_API_URL,
                json={
                    "message": prompt,
                    "image": base64_image
                },
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"AI API 错误: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"AI 分析出错: {e}")
            return None
    
    def click_option(self, option_number):
        """点击对应选项"""
        # 这里需要根据实际屏幕坐标调整
        # 暂时使用相对位置（假设选项在屏幕中央偏下位置）
        screen_width, screen_height = pyautogui.size()
        
        # 选项通常垂直排列，估算位置
        option_y_positions = {
            1: screen_height * 0.6,
            2: screen_height * 0.7,
            3: screen_height * 0.8,
            4: screen_height * 0.9
        }
        
        x = screen_width * 0.3  # 选项通常在左侧
        y = option_y_positions.get(option_number, screen_height * 0.6)
        
        pyautogui.click(x, y)
        print(f"已点击选项 {option_number}")
        time.sleep(0.5)
    
    def click_submit(self):
        """点击 Submit 按钮"""
        screen_width, screen_height = pyautogui.size()
        
        # Submit 按钮通常在右下角或底部中央
        x = screen_width * 0.8
        y = screen_height * 0.85
        
        pyautogui.click(x, y)
        print("已点击 Submit 按钮")
        time.sleep(2)  # 等待页面加载
    
    def process_question(self):
        """处理一道题目"""
        print("\n" + "="*50)
        print("检测到新题目！")
        print("="*50)
        
        # 1. 截图
        screenshot, filepath = self.capture_screen()
        print(f"截图已保存: {filepath}")
        
        # 2. OCR 检测
        has_submit, extracted_text = self.detect_submit_button(screenshot)
        print(f"提取文字: {extracted_text[:200]}...")
        
        # 3. AI 分析
        print("正在发送给 AI 分析...")
        ai_result = self.analyze_with_ai(filepath, extracted_text)
        
        if ai_result:
            print(f"\nAI 分析结果:")
            print(f"文章摘要: {ai_result.get('article_summary', 'N/A')}")
            print(f"正确答案: {ai_result.get('correct_option', 'N/A')}")
            print(f"理由: {ai_result.get('reasoning', 'N/A')}")
            
            # 4. 自动点击选项
            correct_option = ai_result.get('correct_option', '')
            if '选项1' in correct_option or 'option 1' in correct_option.lower():
                self.click_option(1)
            elif '选项2' in correct_option or 'option 2' in correct_option.lower():
                self.click_option(2)
            elif '选项3' in correct_option or 'option 3' in correct_option.lower():
                self.click_option(3)
            elif '选项4' in correct_option or 'option 4' in correct_option.lower():
                self.click_option(4)
            
            # 5. 点击 Submit
            self.click_submit()
            
            return True
        else:
            print("AI 分析失败，跳过此题")
            return False
    
    def run(self):
        """主循环"""
        print("="*50)
        print("IXL 自动答题助手已启动")
        print("="*50)
        print(f"截图保存目录: {Config.SCREENSHOT_DIR}")
        print(f"检查间隔: {Config.CHECK_INTERVAL} 秒")
        print("\n请确保:")
        print("1. IXL 页面已打开")
        print("2. 屏幕没有被其他窗口遮挡")
        print("3. 按 Ctrl+C 停止程序")
        print("\n开始监控...")
        
        self.is_running = True
        question_count = 0
        
        try:
            while self.is_running:
                # 截图并检测
                screenshot, _ = self.capture_screen()
                has_submit, _ = self.detect_submit_button(screenshot)
                
                if has_submit:
                    # 检测到 Submit 按钮，处理题目
                    success = self.process_question()
                    if success:
                        question_count += 1
                        print(f"\n已完成 {question_count} 道题")
                    
                    # 等待一段时间再检查下一题
                    time.sleep(5)
                else:
                    # 没有检测到 Submit，继续监控
                    print(".", end="", flush=True)
                    time.sleep(Config.CHECK_INTERVAL)
                    
        except KeyboardInterrupt:
            print("\n\n程序已停止")
            print(f"总共完成了 {question_count} 道题")

class SimpleIXLHelper:
    """简化版：手动触发截图分析"""
    
    def __init__(self):
        self.screenshot_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
    
    def capture_and_analyze(self):
        """截图并保存，等待用户手动发送给 AI"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(self.screenshot_dir, f"ixl_question_{timestamp}.png")
        
        # 截图
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        
        print(f"\n截图已保存: {filepath}")
        print("请将此截图发送给 AI 分析")
        
        return filepath
    
    def auto_click(self, option_number):
        """根据 AI 答复自动点击选项"""
        print(f"\n准备点击选项 {option_number}")
        print("请将鼠标移到 IXL 窗口上，3秒后开始点击...")
        time.sleep(3)
        
        screen_width, screen_height = pyautogui.size()
        
        # 选项位置（需要根据实际屏幕调整）
        option_positions = {
            1: (screen_width * 0.2, screen_height * 0.55),
            2: (screen_width * 0.2, screen_height * 0.65),
            3: (screen_width * 0.2, screen_height * 0.75),
            4: (screen_width * 0.2, screen_height * 0.85)
        }
        
        if option_number in option_positions:
            x, y = option_positions[option_number]
            pyautogui.click(x, y)
            print(f"已点击选项 {option_number}")
            
            # 等待一下再点击 Submit
            time.sleep(1)
            submit_x = screen_width * 0.85
            submit_y = screen_height * 0.85
            pyautogui.click(submit_x, submit_y)
            print("已点击 Submit")

def main():
    """主函数"""
    print("="*60)
    print("IXL 自动答题助手")
    print("="*60)
    print("\n选择模式:")
    print("1. 全自动模式 - 自动检测、截图、分析、答题")
    print("2. 半自动模式 - 按 Enter 截图，AI分析后自动点击")
    print("3. 手动模式 - 仅截图保存，你自己发送给 AI")
    print("\n提示: 推荐先用模式3测试，确认坐标正确后再用模式2")
    
    choice = input("\n请选择 (1/2/3): ").strip()
    
    if choice == "1":
        helper = IXLAutoHelper()
        helper.run()
    elif choice == "2":
        helper = SimpleIXLHelper()
        print("\n半自动模式已启动")
        print("按 Enter 截图分析，输入 q 退出")
        
        while True:
            user_input = input("\n按 Enter 截图 (或输入选项编号 1/2/3/4 自动点击): ").strip()
            
            if user_input.lower() == 'q':
                break
            elif user_input in ['1', '2', '3', '4']:
                helper.auto_click(int(user_input))
            else:
                helper.capture_and_analyze()
                
    elif choice == "3":
        helper = SimpleIXLHelper()
        print("\n手动模式已启动")
        print("按 Enter 截图，输入 q 退出")
        
        while True:
            user_input = input("\n按 Enter 截图: ").strip()
            if user_input.lower() == 'q':
                break
            helper.capture_and_analyze()
    else:
        print("无效选择")

if __name__ == "__main__":
    main()
