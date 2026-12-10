# IXL 答题助手

自动截图并发送给 AI 分析的辅助工具。

## 功能

- **手动模式**: 按 Enter 截图，输入数字自动点击选项
- **自动模式**: 定时自动截图保存
- **校准模式**: 显示鼠标位置，调整点击坐标

## 安装

### 方法1：双击安装（推荐）
```
双击 install_ixl_helper.bat
```

### 方法2：手动安装
```bash
pip install pillow pyautogui opencv-python pytesseract
```

## 使用

```bash
python ixl_simple_helper.py
```

### 手动模式操作

| 命令 | 功能 |
|-----|------|
| Enter | 截图并保存 |
| 1/2/3/4 | 点击对应选项 |
| s | 点击 Submit 按钮 |
| q | 退出 |

### 工作流程

1. **打开 IXL** 网站并进入练习题
2. **运行程序**，选择手动模式
3. **按 Enter 截图**，将图片发送给我（AI）
4. **我分析后告诉你答案**（如"选选项2"）
5. **你输入 2**，程序自动点击选项2
6. **输入 s**，程序自动点击 Submit
7. 重复步骤 3-6 继续下一题

## 文件说明

- `ixl_simple_helper.py` - 主程序（简化版）
- `ixl_auto_helper.py` - 完整版（带 AI 自动分析）
- `install_ixl_helper.bat` - 安装脚本
- `ixl_screenshots/` - 截图保存目录

## 注意事项

1. **屏幕分辨率**: 默认适配 1920x1080，其他分辨率请先用校准模式调整
2. **窗口位置**: IXL 窗口需要在前台，不能被其他窗口遮挡
3. **坐标校准**: 如果点击位置不对，运行校准模式查看正确坐标

## 校准方法

1. 选择校准模式
2. 移动鼠标到选项1、选项2、选项3、选项4、Submit 按钮的位置
3. 记录显示的坐标
4. 修改 `ixl_simple_helper.py` 中的 `option_positions` 和 `submit_pos`
