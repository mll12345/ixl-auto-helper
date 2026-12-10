# Release notes — v1.0.0

发布日期：2025-01-01
版本：v1.0.0
适用范围：Windows 桌面环境（Python 3.8+）

本版本为 `ixl-auto-helper` 的首个公开发布版本，包含四个逐级递进的脚本档位、一套安装脚本、以及一份归档的 Selenium 路线实现。全部代码与文档均以中性署名发布，不含任何个人身份信息、本机绝对路径或第三方凭据。

---

## 一、四个脚本档位

| 档位 | 脚本 | 依赖 | 适用场景 |
| --- | --- | --- | --- |
| 校准 | `ixl_calibrate.py` | pillow, pyautogui | 首次使用或更换分辨率后，采集 4 个选项与 Submit 的相对坐标，写出 `ixl_config.txt` |
| 手动 | `ixl_simple_helper.py` | pillow, pyautogui | 主入口。`Enter` 截图、`1/2/3/4` 点选项、`s` 点 Submit、`c` 查看坐标、`q` 退出 |
| 图像识别 | `ixl_smart_helper.py` | pillow, pyautogui, opencv-python, numpy | 用 OpenCV 颜色/轮廓自动定位选项圆点与绿色 Submit，`scan` 后直接按键点击 |
| 全自动（实验） | `ixl_auto_helper.py` | 上述 + pytesseract, requests | 定时截图 + OCR 找 Submit + 调本地或自建 AI API 判题 + 自动点击 |

建议顺序：先 `ixl_calibrate.py` 校准 → 再用 `ixl_simple_helper.py` 确认坐标正确 → 需要提速再上 `ixl_smart_helper.py` / `ixl_auto_helper.py`。

## 二、依赖

全部依赖列在 `requirements.txt`：

```
pillow>=9.0.0
pyautogui>=0.9.53
opencv-python>=4.5.0
numpy>=1.21.0
pytesseract>=0.3.8
requests>=2.26.0
```

OCR 档除 Python 包外，还需安装 Tesseract 本体并加入 `PATH`。

Selenium 路线（`selenium-bot/`）为可选，额外需要 `selenium`、`webdriver-manager`、`colorama`、`Faker`。

## 三、Windows 安装方式

方式一（推荐）：双击 `install_ixl_helper.bat`，脚本会检查 Python 并安装依赖。

方式二（手动）：

```bat
pip install -r requirements.txt
```

运行前置条件：

1. 已安装 Python 3.8 或更高版本，且 `python` 在 `PATH` 中。
2. 屏幕缩放建议 100%；使用 125%/150% 缩放时需重新校准。
3. 目标窗口需保持在前台，被遮挡时截图会采到遮挡内容。

## 四、已知限制

1. 坐标以相对比例（0.0–1.0）保存，分辨率或缩放变化后需重跑校准。
2. 图像识别依赖颜色阈值，页面改版换色后需调整 `lower_*` / `upper_*` 参数。
3. OCR 与颜色识别对页面主题、字体敏感，稳定性以手动档为基准。
4. `selenium-bot/` 内的 XPath 基于 2021 年的页面结构，现版本大概率失效，需按当前 DOM 重抓。
5. 全自动档的判题质量取决于所接入的 AI 接口，本仓库不附带任何模型或凭据。

## 四之二、接口配置方式（环境变量注入）

仓库内不保存任何真实接口地址或密钥。`ixl_auto_helper.py` 从环境变量读取：

| 变量 | 作用 | 缺省值 |
| --- | --- | --- |
| `IXL_AI_API_URL` | 判题接口地址 | `http://localhost:3000/api/chat` |
| `IXL_AI_API_KEY` | 接口密钥，设置后以 `Authorization: Bearer` 头发送 | 空（不带该头） |

```bat
set IXL_AI_API_URL=[API_BASE]/api/chat
set IXL_AI_API_KEY=[API_KEY]
```

PowerShell 用 `$env:IXL_AI_API_URL="[API_BASE]/api/chat"`，bash 用 `export`。密钥不要写进脚本、不要提交到仓库。

## 五、使用范围与免责

本工具为桌面自动化脚本，仅通过屏幕截图与鼠标点击与前台窗口交互，不注入浏览器进程、不读写任何站点的账号体系、不包含任何自动注册或批量登录逻辑。

使用者应自行确认其使用场景符合所在地区法律法规、所在机构的学术规范以及目标服务的使用条款。作者与贡献者不对使用本软件产生的任何直接或间接后果承担责任；软件按 MIT 许可证「按原样」提供，不附带任何明示或暗示的担保。

## 六、许可证

MIT。完整文本见仓库根目录 `LICENSE`。

Copyright (c) 2025 ixl-auto-helper contributors

`selenium-bot/` 目录源自第三方项目 debaet/IXLMultiBot（2021），上游代码版权归其原作者；本仓库内的改造部分随本仓库 MIT 发布。
