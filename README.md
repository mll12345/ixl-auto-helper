# IXL Auto Helper

一套跑在 Windows 上的 **IXL 练习题辅助工具**：屏幕截图 → 交给你手上的大模型（或本地 API）判题 → 按键/自动点击选项与 Submit。纯 Python + 屏幕坐标操作，不注入浏览器、不碰 IXL 账号体系，只在桌面层做「截图 + 点击」。

> 适合自用练习作业辅助。有四个脚本，从「纯手动」到「带 OCR + AI 全自动」逐级递进，先用手动档确认坐标，再往上开自动。

---

## 功能一览

| 脚本 | 模式 | 依赖 | 说明 |
| --- | --- | --- | --- |
| `ixl_simple_helper.py` | 手动 / 定时截图 | pillow, pyautogui | 主入口。Enter 截图、`1/2/3/4` 点选项、`s` 点 Submit、`c` 看当前坐标配置 |
| `ixl_calibrate.py` | 校准 | pillow, pyautogui | 引导你把鼠标移到 4 个选项 + Submit 上，生成相对坐标配置 `ixl_config.txt` |
| `ixl_smart_helper.py` | 图像识别 | pillow, pyautogui, opencv-python, numpy | 用颜色/轮廓找选项与绿色 Submit 按钮，`scan` 后直接按键点击 |
| `ixl_auto_helper.py` | 全自动（实验） | 上述 + pytesseract, requests | 定时截图 + OCR 找 Submit + 调 AI API 判题 + 自动点击 |

## 安装

```bash
pip install -r requirements.txt
```

或双击 `install_ixl_helper.bat`（会检查 Python 并 pip 装依赖）。

OCR 档额外需要 Tesseract 本体并加入 PATH：<https://github.com/UB-Mannheim/tesseract/wiki>

## 快速开始

```bash
# 1) 先校准：把 4 个选项和 Submit 的位置录下来
python ixl_calibrate.py
#   选择 1 = 全量校准，按提示把鼠标移到 Option1..4 和 Submit 上回车
#   会自动写出 ixl_config.txt（相对坐标，换分辨率也不至于全废）

# 2) 手动档：最稳，先跑这个
python ixl_simple_helper.py
```

手动档按键：

| 按键 | 作用 |
| --- | --- |
| `Enter` | 截屏存到 `ixl_screenshots/`，把图发给 AI 判题 |
| `1` `2` `3` `4` | 点击对应选项 |
| `s` | 点击 Submit |
| `c` | 打印当前坐标配置 |
| `q` | 退出 |

工作流：IXL 打开题目 → 回车截图 → AI 告诉你是第几个选项 → 按数字 → 按 `s` → 下一题。

## 校准与坐标

所有点击位置都以**相对坐标**（0.0–1.0，相对屏幕宽高）保存，换分辨率只需重新校准，不用改代码。

默认值（1920×1080 附近调出来的）：

```
option_1: (0.1500, 0.6500)
option_2: (0.1500, 0.7200)
option_3: (0.1500, 0.7900)
option_4: (0.1500, 0.8600)
submit  : (0.8500, 0.8800)
```

校准结果落在 `ixl_config.txt`，`ixl_simple_helper.py` 启动时自动读取覆盖默认值。

## 智能档（图像识别）

```bash
python ixl_smart_helper.py
> scan      # 截图并自动找选项/Submit
> 1         # 点第 1 个识别到的选项
> s         # 点 Submit
```

`ixl_smart_helper.py` 里 `lower_blue/upper_blue`（选项圆点）与 `lower_green/upper_green`（Submit 绿色按钮）是颜色阈值，IXL 改版换色时调这两组。

颜色阈值速查（均为 OpenCV BGR 三通道上下界）：

- 选项圆点：`lower=[80,100,150]` / `upper=[140,200,255]`，轮廓面积过滤 `50 < area < 500`，按 y 轴排序取前 4 个
- Submit 按钮：`lower=[0,150,0]` / `upper=[100,255,100]`，仅在屏幕右下 `x∈[0.70,0.95]w, y∈[0.80,0.95]h` 内搜索，取最大轮廓质心

## 全自动档（实验）

```bash
python ixl_auto_helper.py
# 1 = 全自动（定时截图 → OCR 找 Submit → POST 到 AI API → 自动点）
# 2 = 半自动（Enter 截图，输入 1-4 自动点选项 + Submit）
# 3 = 只截图
```

接口地址与密钥全部走环境变量注入，仓库内不含任何真实地址或密钥：

```bash
# Windows CMD
set IXL_AI_API_URL=[API_BASE]/api/chat
set IXL_AI_API_KEY=[API_KEY]

# PowerShell
$env:IXL_AI_API_URL="[API_BASE]/api/chat"
$env:IXL_AI_API_KEY="[API_KEY]"

# bash / Git Bash
export IXL_AI_API_URL="[API_BASE]/api/chat"
export IXL_AI_API_KEY="[API_KEY]"
```

未设置时 `IXL_AI_API_URL` 缺省为 `http://localhost:3000/api/chat`（本地自建服务），`IXL_AI_API_KEY` 缺省为空（不带 `Authorization` 头）。返回体期望字段：

```json
{"article_summary": "...", "correct_option": "选项2", "reasoning": "..."}
```

`Config.CHECK_INTERVAL`（默认 2s）控制轮询间隔，`Config.CONFIDENCE_THRESHOLD`（0.7）是判题置信度门槛。

## 文件结构

```
ixl_simple_helper.py   主入口（手动 / 定时截图）
ixl_calibrate.py       坐标校准器，产出 ixl_config.txt
ixl_smart_helper.py    OpenCV 颜色识别定位选项与 Submit
ixl_auto_helper.py     OCR + AI API 全自动流水线
install_ixl_helper.bat 一键装依赖
docs/README_IXL.md     早期中文速查说明
selenium-bot/          另一条路线：Selenium + ChromeDriver 浏览器自动化（源自 debaet/IXLMultiBot 的现代化改造）
ixl_screenshots/       截屏输出（运行时生成，已 gitignore）
```

## 注意

1. **窗口必须在前台**，被遮挡时截到的是遮挡物。
2. `pyautogui.FAILSAFE = True`：鼠标猛推到屏幕左上角可急停。
3. 分辨率/缩放变化（125%、150%）会整体偏移，换环境就重跑一次校准。
4. 全自动档的 OCR 与颜色识别都对主题、字体敏感，实际以手动档为主、自动档为辅。

## 相关项目

- [debaet/IXLMultiBot](https://github.com/debaet/IXLMultiBot) —— Selenium 驱动、抓题/自动答/刷时长路线，另一条思路；本仓库走的是纯桌面截图，不依赖浏览器自动化。
- 如果你有 Selenium + ChromeDriver 环境、想按 lesson URL 批量刷，那条路线更省鼠标操作；`selenium-bot/` 目录已归档一份适配 Selenium 4 的改造版。

## 发布版本

当前版本 **v1.0.0**，发布说明见 [`RELEASE_NOTES.md`](RELEASE_NOTES.md)。

打包产物：`release/ixl-auto-helper-v1.0.0.zip`（仅含程序文件与文档，不含运行期产物与任何凭据）。解压后双击 `install_ixl_helper.bat` 即可。

## 贡献与署名

本仓库以中性署名发布，版权与贡献者记为 `ixl-auto-helper contributors`，联系方式统一使用 `ixl-auto-helper@users.noreply.github.com`。

## License

MIT

Copyright (c) 2025 ixl-auto-helper contributors
