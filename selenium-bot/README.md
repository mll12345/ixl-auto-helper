# selenium-bot —— Selenium 路线（可选）

本目录是另一条技术路线的归档：**浏览器自动化**（Selenium + ChromeDriver），通过真实 DOM 操作 IXL 页面，而不是桌面截图 + 鼠标点击。

来源与改造说明：源自 [debaet/IXLMultiBot](https://github.com/debaet/IXLMultiBot)（MIT 之外未声明许可证，原作者 debaet，2021），本地版本做过一轮现代化改造：

- `webdriver.Chrome(PATH)` → `webdriver.Chrome(service=Service(ChromeDriverManager().install()))`，不再手写 chromedriver 路径
- `find_element_by_*` / `find_elements_by_*` → `find_element(By.*)`，适配 Selenium 4
- 新增 `WebDriverWait` + `expected_conditions`，登录框等元素不再裸等
- 菜单文案与 emoji 整理

## 能力（按原作者 README）

| 菜单项 | 功能 | 状态 |
| --- | --- | --- |
| 1 | 刷时长：开一个 meta-calculator 窗口，每轮停 150s 再提交，把「停留时间」做上去 | 可用 |
| 2 | 抓答案：按年级（6/7/8/Algebra）选 `main3/main2/main1/main4`，逐题 dump 答案区文本 | 部分可用，XPath 依赖页面结构 |
| 3 | 生成教师账号 | 未实现（占位） |
| 4 | 自动答题 | 未实现（占位） |
| 5 | Credits | — |

## 用法

```bash
pip install selenium webdriver-manager colorama Faker
python main.py
```

菜单 1 需要你在弹出的 Chrome 里登录 IXL 账号（脚本会先尝试自动填 `name=username` / `name=password`，失败就等你手动登录后回车）。

## 与主目录方案的区别

| | 本目录（Selenium） | 仓库根目录（桌面截图） |
| --- | --- | --- |
| 原理 | 真实浏览器 DOM 操作 | 屏幕截图 + pyautogui 点击 |
| 抗改版 | 差（XPath 一改就崩） | 好（只依赖屏幕坐标） |
| 可批量 | 好（按 lesson URL 循环） | 一般（依赖前台窗口） |
| 判题 | 无，只抓答案 | 可接任意 AI |

## 注意

- `main1..main4` 里的 XPath 是 2021 年 IXL 页面结构的硬编码（`/html/body/div[9]/...`），现在大概率已失效，需要按当前 DOM 重抓。
- 脚本会 `delete_all_cookies()` 循环刷新，属于高强度访问，注意频率。
- 原作者 2021 年的代码 + 本地 Selenium 4 适配，两者都未经完整回归测试。

## License

上游代码版权归 debaet；本地改造部分随本仓库 MIT。
