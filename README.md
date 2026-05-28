<!-- SeleniumBase 文档 -->
<meta property="og:site_name" content="SeleniumBase">
<meta property="og:title" content="SeleniumBase: Python Web 自动化与端到端测试" />
<meta property="og:description" content="使用 Python 进行快速、简单、可靠的 Web/UI 测试。" />
<meta property="og:keywords" content="Python, pytest, selenium, webdriver, testing, automation, seleniumbase, framework, dashboard, recorder, reports, screenshots">
<meta property="og:image" content="https://seleniumbase.github.io/cdn/img/mac_sb_logo_5b.png" />
<link rel="icon" href="https://seleniumbase.github.io/img/logo7.png" />
<h1>SeleniumBase</h1>
<p align="center"><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/nice_logo_8t.png" alt="SeleniumBase" width="424" /></a></p>
<p align="center" class="hero__title"><b>一站式浏览器自动化框架：<br />网页爬取 / 测试 / 抓取 / 反检测</b></p>
<p align="center"><a href="https://pypi.python.org/pypi/seleniumbase" target="_blank"><img src="https://img.shields.io/pypi/v/seleniumbase.svg?color=3399EE" alt="PyPI version" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/actions" target="_blank"><img src="https://github.com/seleniumbase/SeleniumBase/workflows/CI%20build/badge.svg" alt="SeleniumBase GitHub Actions" /></a> <a href="https://seleniumbase.io"><img src="https://img.shields.io/badge/docs-seleniumbase.io-11BBAA.svg" alt="SeleniumBase Docs" /></a> <a href="https://pepy.tech/projects/seleniumbase?timeRange=threeMonths&category=version&includeCIDownloads=true&granularity=daily&viewType=line&versions=*" target="_blank"><img src="https://static.pepy.tech/badge/seleniumbase" alt="SeleniumBase PyPI downloads" /></a> <a href="https://discord.gg/EdhQTn3EyE" target="_blank"><img src="https://img.shields.io/discord/727927627830001734?color=7289DA&label=Discord&logo=discord&logoColor=white"/></a></p>
<p align="center"></p>

<p align="center">
<a href="#python_installation">🚀 开始</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/features_list.md">🏰 功能特性</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/customizing_test_runs.md">🎛️ 选项</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/ReadMe.md">📚 示例</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/console_scripts/ReadMe.md">🪄 脚本</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/mobile_testing.md">📱 移动端</a>
<br />
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/method_summary.md">📘 API</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md"> 🔠 语法格式</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/recorder_mode.md">🔴 录制器</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/example_logs/ReadMe.md">📊 仪表盘</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/locale_codes.md">🗾 语言区域</a>
<br />
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/commander.md">🎖️ 图形界面</a> |
<a href="https://seleniumbase.io/demo_page">📰 测试页面</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/uc_mode.md">👤 UC 模式</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md">🐙 CDP 模式</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/chart_maker/ReadMe.md">📶 图表</a>  |
<a href="https://seleniumbase.io/devices/?url=seleniumbase.com">🖥️ 设备农场</a>
<br />
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/how_it_works.md">👁️ 工作原理</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples/migration/raw_selenium">🚝 迁移</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/playwright/ReadMe.md">🎭 隐身 Playwright</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/master_qa/ReadMe.md">🛂 MasterQA</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/tour_examples/ReadMe.md">🚎 引导教程</a>
<br />
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/github/workflows/ReadMe.md">🤖 CI/CD</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/js_package_manager.md">❇️ JS 管理器</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/translations.md">🌏 翻译器</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/presenter/ReadMe.md">🎞️ 演示器</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/visual_testing/ReadMe.md">🖼️ 视觉测试</a> |
<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/case_plans.md">🗂️ 用例计划</a>
<br />
</p>

📊 <a href="https://github.com/seleniumbase/SeleniumBase/"><b translate="no">SeleniumBase</b></a> 是基于 Python 与 <a href="https://docs.pytest.org/en/latest/how-to/usage.html">pytest</a> 的完整浏览器自动化与测试框架，包含反检测（Stealth）选项与其它高级特性。

> 🏷️ **本仓库定制**：在上游 SeleniumBase 基础上，为 Kiti 运营/审计后台沉淀了一套带 Allure 报告增强的自动化用例（登录、货币发放、push、白名单、举报审核等）。直接跳转 → [**Kiti 后台自动化（本仓库定制）**](#kiti-后台自动化本仓库定制)。

🐙 反检测模式：<a translate="no" href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/uc_mode.md">UC 模式</a> 与 <a translate="no" href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md"><b>CDP 模式</b></a> 可绕过机器人检测、处理验证码（CAPTCHA），并调用 <a href="https://chromedevtools.github.io/devtools-protocol/" translate="no">Chrome Devtools Protocol</a> 中的方法。CDP 模式包含 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/playwright/ReadMe.md"><b><span translate="no">Stealthy Playwright Mode</span></b></a>，可让 Playwright 具备隐身能力。

🥷 反检测相关的示例位于 [SeleniumBase/examples/cdp_mode/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples/cdp_mode)。

--------

<h3 align="left">⚙️ 反检测架构流程图：</h3>

<img src="https://seleniumbase.github.io/other/sb_stealth.png" width="596" alt="反检测架构流程图" />

（如需获得最强反检测能力，请使用 <a translate="no" href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md">CDP 模式</a>，其中包含 <a translate="no" href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/playwright/ReadMe.md">Stealthy Playwright 模式</a>）

--------

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_cdp_yc_news.py" target="_blank">这个示例</a> 使用 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md#-pure-cdp-mode-sb_cdp">纯 CDP 模式</a> 抓取 Hacker News 的列表：

```python
from seleniumbase import sb_cdp

url = "https://news.ycombinator.com/submitted?id=seleniumbase"
sb = sb_cdp.Chrome(url)
elements = sb.find_elements("span.titleline > a")
for element in elements:
    print("* " + element.text)
sb.driver.stop()
```

--------

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_google.py" target="_blank">这个示例</a> 使用 UC + CDP 模式保存 Google 搜索结果：<br />（结果以 PDF、HTML 与 PNG 文件形式保存）</p>

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    url = "https://google.com/ncr"
    sb.activate_cdp_mode(url)
    sb.click_if_visible('button:contains("Accept all")')
    sb.type('[name="q"]', "SeleniumBase GitHub page")
    sb.click('[value="Google Search"]')
    sb.sleep(4)  # AI 摘要有时会加载
    print(sb.get_page_title())
    sb.save_as_pdf_to_logs()
    sb.save_page_source_to_logs()
    sb.save_screenshot_to_logs()
    print("日志已保存到: ./latest_logs/")
```

--------

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_gitlab.py" target="_blank">这个示例</a> 使用 UC + CDP 模式绕过 Cloudflare 的人机验证页：

```python
from seleniumbase import SB

with SB(uc=True, test=True, locale="en") as sb:
    url = "https://gitlab.com/users/sign_in"
    sb.activate_cdp_mode(url)
    sb.sleep(2)
    sb.solve_captcha()
    # （以下为测试与演示用途）
    sb.assert_text("Username", '[for="user_login"]', timeout=3)
    sb.assert_element('label[for="user_login"]')
    sb.highlight('button:contains("Sign in")')
    sb.highlight('h1:contains("GitLab")')
    sb.post_message("SeleniumBase 未被检测到", duration=4)
```

<img src="https://seleniumbase.github.io/other/cf_sec.jpg" alt="SeleniumBase" width="344"> <img src="https://seleniumbase.github.io/other/gitlab_bypass.png" alt="SeleniumBase" width="298">

----

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_cdp_gitlab.py" target="_blank">这个示例</a> 使用纯 CDP 模式处理验证码页面：

```python
from seleniumbase import sb_cdp

url = "https://gitlab.com/users/sign_in"
sb = sb_cdp.Chrome(url, incognito=True)
sb.sleep(2)
sb.solve_captcha()
sb.highlight('h1:contains("GitLab")')
sb.highlight('button:contains("Sign in")')
sb.driver.stop()
```

--------

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_get_swag.py" target="_blank">这个示例</a> 使用 <code>pytest</code> 测试一个电商网站：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)  # 调用 pytest

class MyTestClass(BaseCase):
    def test_swag_labs(self):
        self.open("https://www.saucedemo.com")
        self.type("#user-name", "standard_user")
        self.type("#password", "secret_sauce\n")
        self.assert_element("div.inventory_list")
        self.click('button[name*="backpack"]')
        self.click("#shopping_cart_container a")
        self.assert_text("Backpack", "div.cart_item")
        self.click("button#checkout")
        self.type("input#first-name", "SeleniumBase")
        self.type("input#last-name", "Automation")
        self.type("input#postal-code", "77123")
        self.click("input#continue")
        self.click("button#finish")
        self.assert_text("Thank you for your order!")
```

> `pytest test_get_swag.py`

<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_get_swag.py"><img src="https://seleniumbase.github.io/cdn/gif/fast_swag_2.gif" alt="SeleniumBase Test" width="480" /></a>

--------

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_coffee_cart.py" target="_blank">这个示例</a> 使用 <code>pytest</code> 测试另一个电商网站：

```zsh
pytest test_coffee_cart.py --demo
```

<p align="left"><a href="https://seleniumbase.io/coffee/" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/coffee_cart.gif" width="480" alt="SeleniumBase Coffee Cart Test" /></a></p>

> <p>（<code translate="no">--demo</code> 模式会减慢测试速度并高亮当前操作）</p>

--------

<a id="multiple_examples"></a>

<p align="left">📗 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_demo_site.py" target="_blank">这个示例</a> 使用 <code>pytest</code> 演示多种操作：

```zsh
pytest test_demo_site.py
```

<p align="left"><a href="https://seleniumbase.io/demo_page" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/demo_page_5.gif" width="480" alt="SeleniumBase Example" /></a></p>

> 可以轻松完成输入、点击、选择、切换、拖放等操作。

（更多示例请查看 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/ReadMe.md">SeleniumBase/examples/</a> 目录。）

--------

<p align="left"><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/super_logo_sb3.png" alt="SeleniumBase" title="SeleniumBase" width="232" /></a></p>

<blockquote>
<p dir="auto"><strong>README 导览：</strong></p>
<ul dir="auto">
<li><a href="#install_seleniumbase"   ><strong>开始使用 / 安装</strong></a></li>
<li><a href="#basic_example_and_usage"><strong>基础示例 / 用法</strong></a></li>
<li><a href="#common_methods"         ><strong>常用测试方法</strong></a></li>
<li><a href="#fun_facts"              ><strong>趣味知识 / 深入了解</strong></a></li>
<li><a href="#demo_mode_and_debugging"><strong>演示模式 / 调试</strong></a></li>
<li><a href="#command_line_options"   ><strong>命令行选项</strong></a></li>
<li><a href="#directory_configuration"><strong>目录配置</strong></a></li>
<li><a href="#seleniumbase_dashboard" ><strong>SeleniumBase 仪表盘</strong></a></li>
<li><a href="#creating_visual_reports"><strong>生成测试报告</strong></a></li>
</ul>
</blockquote>

--------

<details>
<summary> ▶️ <b>SeleniumBase</b> 与原生 Selenium 有什么区别？（<b>点击展开</b>）</summary>
<div>

<p>💡 SeleniumBase 是用于浏览器自动化与测试的 Python 框架。它使用 <a href="https://www.w3.org/TR/webdriver2/#endpoints" target="_blank">Selenium/WebDriver</a> API，并集成了 <code translate="no">pytest</code>、<code translate="no">pynose</code>、<code translate="no">behave</code> 等测试运行器，提供有组织的结构、用例发现、用例执行、用例状态（<i>例如通过、失败或跳过</i>）以及修改默认设置（<i>例如选择浏览器</i>）的命令行选项。如果使用原生 Selenium，你需要自己实现命令行参数解析。</p>

<p>💡 SeleniumBase 的驱动管理器让你可以更好地控制驱动的自动下载。（在 <code translate="no">pytest</code> 运行命令中使用 <code translate="no">--driver-version=VER</code> 来指定版本。）默认情况下，如果未设置版本，SeleniumBase 会下载与浏览器主版本匹配的驱动版本。</p>

<p>💡 SeleniumBase 会自动识别 CSS 选择器与 XPath，因此你无需在命令中指定选择器类型（<i>当然你也可以显式指定</i>）。</p>

<p>💡 SeleniumBase 的方法通常一次调用就能完成多个动作。例如，<code translate="no">self.type(selector, text)</code> 会执行以下操作：<br />1. 等待元素可见。<br />2. 等待元素可交互。<br />3. 清空文本框。<br />4. 输入新文本。<br />5. 如果文本以 <code translate="no">"\n"</code> 结尾，则按下 Enter / 提交。<br />使用原生 Selenium 完成这些操作需要多次方法调用。</p>

<p>💡 SeleniumBase 在未显式设置时使用默认超时值：<br />
✅ <code translate="no">self.click("button")</code><br />
原生 Selenium 在元素需要更多时间加载时（<i>默认情况下</i>）会立即失败：<br />
❌ <code translate="no">self.driver.find_element(by="css selector", value="button").click()</code><br />
（可靠的代码胜过不可靠的代码。）</p>

<p>💡 SeleniumBase 允许你修改方法的显式超时时间：<br />
✅ <code translate="no">self.click("button", timeout=10)</code><br />
原生 Selenium 则需要更多代码：<br />
❌ <code translate="no">WebDriverWait(driver, 10).until(EC.element_to_be_clickable("css selector", "button")).click()</code><br />
（简洁的代码胜过复杂的代码。）</p>

<p>💡 测试失败时，SeleniumBase 会输出干净的错误信息。原生 Selenium 的错误信息可能非常杂乱。</p>

<p>💡 SeleniumBase 提供生成仪表盘与测试报告的功能，并自动将失败用例的截图保存到 <code translate="no">./latest_logs/</code> 目录。原生 <a href="https://www.selenium.dev/documentation/webdriver/" translate="no" target="_blank">Selenium</a> 不具备这些开箱即用的能力。</p>

<p>💡 SeleniumBase 提供桌面 GUI 应用来运行测试，例如适用于 <code translate="no">pytest</code> 的 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/commander.md" translate="no">SeleniumBase Commander</a> 和适用于 <code translate="no">behave</code> 的 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/behave_bdd/ReadMe.md" translate="no">SeleniumBase Behave GUI</a>。</p>

<p>💡 SeleniumBase 自带 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/recorder_mode.md">录制器 / 用例生成器</a>，可将手动浏览器操作转化为代码。</p>

<p>💡 SeleniumBase 提供 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/case_plans.md">用例管理软件 ("CasePlans")</a>，用于组织测试用例与步骤说明。</p>

<p>💡 SeleniumBase 提供 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/chart_maker/ReadMe.md">数据应用构建工具 ("ChartMaker")</a>，可从 Python 生成 JavaScript。</p>

</div>
</details>

--------

<p>📚 <b>了解不同的测试编写方式：</b></p>

<p align="left">📗📝 这是 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_simple_login.py">test_simple_login.py</a>，使用 <code translate="no"><a href="https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/fixtures/base_case.py">BaseCase</a></code> 类继承的方式编写，可使用 <a href="https://docs.pytest.org/en/latest/how-to/usage.html">pytest</a> 或 <a href="https://github.com/mdmintz/pynose">pynose</a> 运行。（使用 <code translate="no">self.driver</code> 访问 Selenium 的原生 <code translate="no">driver</code>。）</p>

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class TestSimpleLogin(BaseCase):
    def test_simple_login(self):
        self.open("seleniumbase.io/simple/login")
        self.type("#username", "demo_user")
        self.type("#password", "secret_pass")
        self.click('a:contains("Sign in")')
        self.assert_exact_text("Welcome!", "h1")
        self.assert_element("img#image1")
        self.highlight("#image1")
        self.click_link("Sign out")
        self.assert_text("signed out", "#top_message")
```

<p align="left">📘📝 这是 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_login_sb.py">raw_login_sb.py</a>，使用 <b><code translate="no">SB</code></b> 上下文管理器编写，可直接通过 <code translate="no">python</code> 运行。（使用 <code translate="no">sb.driver</code> 访问 Selenium 的原生 <code translate="no">driver</code>。）</p>

```python
from seleniumbase import SB

with SB() as sb:
    sb.open("seleniumbase.io/simple/login")
    sb.type("#username", "demo_user")
    sb.type("#password", "secret_pass")
    sb.click('a:contains("Sign in")')
    sb.assert_exact_text("Welcome!", "h1")
    sb.assert_element("img#image1")
    sb.highlight("#image1")
    sb.click_link("Sign out")
    sb.assert_text("signed out", "#top_message")
```

<p align="left">📙📝 这是 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_login_driver.py">raw_login_driver.py</a>，使用 <b><code translate="no">Driver</code></b> 管理器编写，可直接通过 <code translate="no">python</code> 运行。（这里的 <code>driver</code> 是 Selenium 原生 <code translate="no">driver</code> 的增强版本，提供了更多方法。）</p>

```python
from seleniumbase import Driver

driver = Driver()
try:
    driver.open("seleniumbase.io/simple/login")
    driver.type("#username", "demo_user")
    driver.type("#password", "secret_pass")
    driver.click('a:contains("Sign in")')
    driver.assert_exact_text("Welcome!", "h1")
    driver.assert_element("img#image1")
    driver.highlight("#image1")
    driver.click_link("Sign out")
    driver.assert_text("signed out", "#top_message")
finally:
    driver.quit()
```

--------

<a id="python_installation"></a>
<h2><img src="https://seleniumbase.github.io/cdn/img/python_logo.png" title="SeleniumBase" width="42" /> 配置 Python 与 Git：</h2>

<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/pypi/pyversions/seleniumbase.svg?color=FACE42" title="支持的 Python 版本" /></a>

🔵 将 <b><a href="https://www.python.org/downloads/">Python</a></b> 和 <b><a href="https://git-scm.com/">Git</a></b> 添加到系统的 PATH 环境变量中。

🔵 推荐使用 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/virtualenv_instructions.md">Python 虚拟环境</a>。

<a id="install_seleniumbase"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 安装 SeleniumBase：</h2>

**你可以从 [PyPI](https://pypi.org/project/seleniumbase/) 或 [GitHub](https://github.com/seleniumbase/SeleniumBase) 安装 `seleniumbase`：**

🔵 **从 PyPI 安装 `seleniumbase`：**

```zsh
pip install seleniumbase
```

* （添加 `--upgrade` 或 `-U` 可升级 SeleniumBase。）
* （添加 `--force-reinstall` 可升级间接依赖包。）

🔵 **从 GitHub 克隆并安装 `seleniumbase`：**

```zsh
git clone https://github.com/seleniumbase/SeleniumBase.git
cd SeleniumBase/
pip install -e .
```

🔵 **从 GitHub 克隆升级现有安装：**

```zsh
git pull
pip install -e .
```

🔵 **输入 `seleniumbase` 或 `sbase` 验证 SeleniumBase 是否安装成功：**

```zsh
 ___      _          _             ___              
/ __| ___| |___ _ _ (_)_  _ _ __  | _ ) __ _ ______ 
\__ \/ -_) / -_) ' \| | \| | '  \ | _ \/ _` (_-< -_)
|___/\___|_\___|_||_|_|\_,_|_|_|_\|___/\__,_/__|___|
----------------------------------------------------

╭──────────────────────────────────────────────────╮
│  * USAGE: "seleniumbase [COMMAND] [PARAMETERS]"  │
│  *    OR:        "sbase [COMMAND] [PARAMETERS]"  │
│                                                  │
│ COMMANDS:        PARAMETERS / DESCRIPTIONS:      │
│    get / install    [DRIVER_NAME] [OPTIONS]      │
│    methods          (List common Python methods) │
│    options          (List common pytest options) │
│    behave-options   (List common behave options) │
│    gui / commander  [OPTIONAL PATH or TEST FILE] │
│    behave-gui       (SBase Commander for Behave) │
│    caseplans        [OPTIONAL PATH or TEST FILE] │
│    mkdir            [DIRECTORY] [OPTIONS]        │
│    mkfile           [FILE.py] [OPTIONS]          │
│    mkrec / codegen  [FILE.py] [OPTIONS]          │
│    recorder         (Open Recorder Desktop App.) │
│    record           (If args: mkrec. Else: App.) │
│    mkpres           [FILE.py] [LANG]             │
│    mkchart          [FILE.py] [LANG]             │
│    print            [FILE] [OPTIONS]             │
│    translate        [SB_FILE.py] [LANG] [ACTION] │
│    convert          [WEBDRIVER_UNITTEST_FILE.py] │
│    extract-objects  [SB_FILE.py]                 │
│    inject-objects   [SB_FILE.py] [OPTIONS]       │
│    objectify        [SB_FILE.py] [OPTIONS]       │
│    revert-objects   [SB_FILE.py] [OPTIONS]       │
│    encrypt / obfuscate                           │
│    decrypt / unobfuscate                         │
│    proxy            (Start a basic proxy server) │
│    download server  (Get Selenium Grid JAR file) │
│    grid-hub         [start|stop] [OPTIONS]       │
│    grid-node        [start|stop] --hub=[HOST/IP] │
│                                                  │
│ *  EXAMPLE => "sbase get chromedriver stable"    │
│ *  For command info => "sbase help [COMMAND]"    │
│ *  For info on all commands => "sbase --help"    │
╰──────────────────────────────────────────────────╯
```

<h3>🔵 下载 webdriver：</h3>

✅ SeleniumBase 会按需自动下载 webdriver（如 `chromedriver`）。

<div></div>
<details>
<summary> ▶️ chromedriver 下载示例输出。（<b>点击展开</b>）</summary>

```zsh
*** chromedriver to download = 141.0.7390.78 (Latest Stable) 

Downloading chromedriver-mac-arm64.zip from:
https://storage.googleapis.com/chrome-for-testing-public/141.0.7390.78/mac-arm64/chromedriver-mac-arm64.zip ...
Download Complete!

Extracting ['chromedriver'] from chromedriver-mac-arm64.zip ...
Unzip Complete!

The file [chromedriver] was saved to:
~/github/SeleniumBase/seleniumbase/drivers/
chromedriver

Making [chromedriver 141.0.7390.78] executable ...
[chromedriver 141.0.7390.78] is now ready for use!
```

</details>


<a id="basic_example_and_usage"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 基础示例 / 用法：</h2>

🔵 如果你已克隆 SeleniumBase，可以从 [examples/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples) 目录运行测试。

<p align="left">这是 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/my_first_test.py">my_first_test.py</a>：</p>

```zsh
cd examples/
pytest my_first_test.py
```

<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/my_first_test.py"><img src="https://seleniumbase.github.io/cdn/gif/fast_swag_2.gif" alt="SeleniumBase Test" width="480" /></a>

<p align="left"><b><a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/my_first_test.py">my_first_test.py</a> 的完整代码：</b></p>

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class MyTestClass(BaseCase):
    def test_swag_labs(self):
        self.open("https://www.saucedemo.com")
        self.type("#user-name", "standard_user")
        self.type("#password", "secret_sauce\n")
        self.assert_element("div.inventory_list")
        self.assert_exact_text("Products", "span.title")
        self.click('button[name*="backpack"]')
        self.click("#shopping_cart_container a")
        self.assert_exact_text("Your Cart", "span.title")
        self.assert_text("Backpack", "div.cart_item")
        self.click("button#checkout")
        self.type("#first-name", "SeleniumBase")
        self.type("#last-name", "Automation")
        self.type("#postal-code", "77123")
        self.click("input#continue")
        self.assert_text("Checkout: Overview")
        self.assert_text("Backpack", "div.cart_item")
        self.assert_text("29.99", "div.inventory_item_price")
        self.click("button#finish")
        self.assert_exact_text("Thank you for your order!", "h2")
        self.assert_element('img[alt="Pony Express"]')
        self.js_click("a#logout_sidebar_link")
        self.assert_element("div#login_button_container")
```

* 默认情况下，使用 **[CSS 选择器](https://www.w3schools.com/cssref/css_selectors.asp)** 来查找页面元素。
* 如果你刚接触 CSS 选择器，可以通过 [CSS Diner](http://flukeout.github.io/) 这样的小游戏学习。
* 进一步阅读：[CSS 属性选择器进阶指南](https://developer.mozilla.org/en-US/docs/Web/CSS/Attribute_selectors)。


<a id="common_methods"></a>
<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 一些常用的 SeleniumBase 方法：</h3>

```python
self.open(url)  # 在浏览器窗口中打开指定的 URL。
self.activate_cdp_mode()  # 从 UC 模式切换到 CDP 模式。
self.type(selector, text)  # 用文本更新指定字段。
self.click(selector)  # 点击匹配选择器的元素。
self.click_link(link_text)  # 点击包含指定文本的链接。
self.go_back()  # 返回上一个页面。
self.select_option_by_text(dropdown_selector, option)
self.hover_and_click(hover_selector, click_selector)
self.drag_and_drop(drag_selector, drop_selector)
self.get_text(selector)  # 获取元素的文本。
self.get_current_url()  # 获取当前页面的 URL。
self.get_page_source()  # 获取当前页面的 HTML 源码。
self.get_attribute(selector, attribute)  # 获取元素属性。
self.get_title()  # 获取当前页面的标题。
self.switch_to_frame(frame)  # 切换进入 iframe 容器。
self.switch_to_default_content()  # 退出 iframe 容器。
self.open_new_window()  # 在同一浏览器中打开新窗口。
self.switch_to_window(window)  # 切换浏览器窗口。
self.switch_to_default_window()  # 切换回最初的窗口。
self.get_new_driver(OPTIONS)  # 使用指定 OPTIONS 打开新的 driver。
self.switch_to_driver(driver)  # 切换浏览器 driver。
self.switch_to_default_driver()  # 切换回最初的 driver。
self.wait_for_element(selector)  # 等待元素可见。
self.is_element_visible(selector)  # 返回元素是否可见。
self.is_text_visible(text, selector)  # 返回文本是否可见。
self.sleep(seconds)  # 等待指定的秒数。
self.save_screenshot(name)  # 保存 .png 格式的截图。
self.assert_element(selector)  # 断言元素可见。
self.assert_text(text, selector)  # 断言元素中的文本。
self.assert_exact_text(text, selector)  # 断言文本完全相等。
self.assert_title(title)  # 断言页面的标题。
self.assert_downloaded_file(file)  # 断言文件已下载。
self.assert_no_404_errors()  # 断言没有失效链接。
self.assert_no_js_errors()  # 断言没有 JS 错误。
```

🔵 完整的 SeleniumBase 方法列表，请见：<b><a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/method_summary.md">方法总览</a></b>


<a id="fun_facts"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 趣味知识 / 深入了解：</h2>

<p>✅ SeleniumBase 自动处理常见的 <a href="https://www.selenium.dev/documentation/webdriver/" target="_blank">WebDriver</a> 操作，例如在测试前启动浏览器、在失败时保存截图、测试结束后关闭浏览器。</p>

<p>✅ SeleniumBase 允许你通过 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/customizing_test_runs.md">命令行选项</a> 自定义测试。</p>

<p>✅ SeleniumBase 使用简洁的命令语法。例如：</p>

```python
self.type("input", "dogs\n")  # ("\n" 表示按下 ENTER)
```

大多数 SeleniumBase 脚本都可以通过 <code translate="no">pytest</code>、<code translate="no">pynose</code> 或原生 <code translate="no">python</code> 运行。但并非所有运行器都支持所有用例格式。例如，使用 `sb` pytest fixture 的用例只能用 `pytest` 运行。（详见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md">语法格式</a>）此外还有 <a href="https://behave.readthedocs.io/en/stable/gherkin.html#features" target="_blank">Gherkin</a> 测试格式，可与 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/behave_bdd/ReadMe.md">behave</a> 配合使用。

```zsh
pytest coffee_cart_tests.py --rs
pytest test_sb_fixture.py --demo
pytest test_suite.py --rs --html=report.html --dashboard

pynose basic_test.py --mobile
pynose test_suite.py --headless --report --show-report

python raw_sb.py
python raw_test_scripts.py

behave realworld.feature
behave calculator.feature -D rs -D dashboard
```

<p>✅ <code translate="no">pytest</code> 包含自动用例发现功能。如果你不指定具体的文件或目录，<code translate="no">pytest</code> 会按以下规则在所有子目录中自动搜索测试：</p>

* 以 `test_` 开头或以 `_test.py` 结尾的 Python 文件。
* 以 `test_` 开头的 Python 方法。

如果存在 SeleniumBase 的 [pytest.ini](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/pytest.ini) 文件，你可以修改默认的发现配置。Python 类名可以是任意名称，因为 `seleniumbase.BaseCase` 继承自 `unittest.TestCase` 来触发自动发现。

<p>✅ 在实际运行之前，你可以预检 <code translate="no">pytest</code> 会发现哪些测试：</p>

```zsh
pytest --co -q
```

<p>✅ 你可以更精确地通过 <code translate="no">pytest</code> 或 <code translate="no">pynose</code> 调用某个文件：</p>

```zsh
pytest [FILE_NAME.py]::[CLASS_NAME]::[METHOD_NAME]

pynose [FILE_NAME.py]:[CLASS_NAME].[METHOD_NAME]
```

<p>✅ 告别脆弱用例！SeleniumBase 方法会自动等待页面元素加载完成后再进行交互（<i>不超过超时上限</i>）。</p>
<img src="https://img.shields.io/badge/Flaky%20Tests%3F-%20NO%21-11BBDD.svg" alt="NO MORE FLAKY TESTS!" />

✅ SeleniumBase 支持所有主流浏览器与操作系统：
<p><b>浏览器：</b> Chrome、Edge、Firefox、Safari。</p>
<p><b>系统：</b> Linux/Ubuntu、macOS、Windows。</p>

✅ SeleniumBase 适用于所有主流 CI/CD 平台：
<p><a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/github/workflows/ReadMe.md"><img alt="GitHub Actions integration" src="https://img.shields.io/badge/GitHub_Actions-12B2C2.svg?logo=GitHubActions&logoColor=CFFFC2" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/azure/jenkins/ReadMe.md"><img alt="Jenkins integration" src="https://img.shields.io/badge/Jenkins-32B242.svg?logo=jenkins&logoColor=white" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/azure/azure_pipelines/ReadMe.md"><img alt="Azure integration" src="https://img.shields.io/badge/Azure-2288EE.svg?logo=AzurePipelines&logoColor=white" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/google_cloud/ReadMe.md"><img alt="Google Cloud integration" src="https://img.shields.io/badge/Google_Cloud-11CAE8.svg?logo=GoogleCloud&logoColor=EE0066" /></a> <a href="#utilizing_advanced_features"><img alt="AWS integration" src="https://img.shields.io/badge/AWS-4488DD.svg?logo=AmazonAWS&logoColor=FFFF44" /></a> <a href="https://en.wikipedia.org/wiki/Personal_computer" target="_blank"><img alt="Your Computer" src="https://img.shields.io/badge/💻_Your_Computer-44E6E6.svg" /></a></p>

<p>✅ SeleniumBase 提供自动化与人工混合的 <b><a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/master_qa/ReadMe.md">MasterQA</a></b> 解决方案，借助自动化加速人工测试，由测试人员负责验证。</p>

<p>✅ SeleniumBase 支持 <a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples/offline_examples">离线运行测试</a>（<i>前提是 webdriver 已经在联网时下载完毕</i>）。</p>

<p>✅ 想查看 SeleniumBase 的完整功能列表，请 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/features_list.md">点击这里</a>。</p>


<a id="demo_mode_and_debugging"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 演示模式 / 调试：</h2>

🔵 <b>演示模式（Demo Mode）</b> 帮助你看清测试在做什么。如果用例运行得太快，难以肉眼跟踪，可以使用 <b>演示模式</b>，它会在每个动作之间稍作停顿、高亮被操作的元素，并显示断言信息：

```zsh
pytest my_first_test.py --demo
```

🔵 `time.sleep(seconds)` 可以让测试在指定位置等待：

```python
import time; time.sleep(3)  # 等待 3 秒。
```

🔵 **调试模式（Debug Mode）** 借助 Python 内置的 **[pdb](https://docs.python.org/3/library/pdb.html)** 库帮助你调试用例：

```python
breakpoint()  # 等价于 "import pdb; pdb.set_trace()"
```

> （**`pdb`** 命令：`n`、`c`、`s`、`u`、`d` => `next`、`continue`、`step`、`up`、`down`）

🔵 如果想让抛出异常或错误的用例暂停（*同时保持浏览器窗口打开，并在控制台进入 **调试模式***），可以加上 **`--pdb`** 作为 `pytest` 选项：

```zsh
pytest test_fail.py --pdb
```

🔵 想让测试一开始就进入调试模式，可加上 **`--trace`** 作为 `pytest` 选项：

```zsh
pytest test_coffee_cart.py --trace
```

<a href="https://github.com/mdmintz/pdbp"><img src="https://seleniumbase.github.io/cdn/gif/coffee_pdbp.gif" alt="使用 pdbp (Pdb+) 调试器的 SeleniumBase 测试" title="使用 pdbp (Pdb+) 调试器的 SeleniumBase 测试" /></a>


<a id="command_line_options"></a>
<h2>🔵 命令行选项：</h2>

<a id="pytest_options"></a>
✅ 一些 <code translate="no">pytest</code> 自带的常用命令行选项：

```zsh
-v  # 详细模式，输出完整的用例名与更多细节。
-q  # 安静模式，运行时输出更少的细节。
-x  # 在第一次失败后停止运行剩余用例。
--html=report.html  # 用例完成后生成 pytest-html 报告。
--co | --collect-only  # 仅显示将运行哪些用例（不实际运行）。
--co -q  # （组合使用！）干跑并显示完整用例名。
-n=NUM  # 使用指定数量的线程并发运行（加速！）。
-s  # 显示 print 输出。（存在 pytest.ini 时通常默认开启。）
--junit-xml=report.xml  # 用例完成后生成 junit-xml 报告。
--pdb  # 用例失败时进入事后调试模式（不要在 CI 中使用！）。
--trace  # 每个用例开始时进入调试模式（不要在 CI 中使用！）。
-m=MARKER  # 仅运行带有指定 pytest marker 的用例。
```

<a id="new_pytest_options"></a>
✅ SeleniumBase 还为 <code translate="no">pytest</code> 提供了额外的命令行选项：

```zsh
--browser=BROWSER  # （要使用的浏览器，默认："chrome"。）
--chrome  # （等价于 "--browser=chrome"，默认开启。）
--edge  # （等价于 "--browser=edge"。）
--firefox  # （等价于 "--browser=firefox"。）
--safari  # （等价于 "--browser=safari"。）
--opera  # （等价于 "--browser=opera"。）
--brave  # （等价于 "--browser=brave"。）
--comet  # （等价于 "--browser=comet"。）
--atlas  # （等价于 "--browser=atlas"。）
--settings-file=FILE  # （覆盖 SeleniumBase 默认设置。）
--env=ENV  # （设置测试环境，用例中通过 "self.env" 访问。）
--account=STR  # （设置账号，用例中通过 "self.account" 访问。）
--data=STRING  # （额外测试数据，用例中通过 "self.data" 访问。）
--var1=STRING  # （额外测试数据，用例中通过 "self.var1" 访问。）
--var2=STRING  # （额外测试数据，用例中通过 "self.var2" 访问。）
--var3=STRING  # （额外测试数据，用例中通过 "self.var3" 访问。）
--variables=DICT  # （额外测试数据，用例中通过 "self.variables" 访问。）
--user-data-dir=DIR  # （指定要使用的 Chrome 用户数据目录。）
--protocol=PROTOCOL  # （Selenium Grid 协议：http|https。）
--server=SERVER  # （用于测试的 Selenium Grid 服务器/IP。）
--port=PORT  # （Selenium Grid 测试服务器使用的端口。）
--cap-file=FILE  # （浏览器要使用的 desired capabilities。）
--cap-string=STRING  # （浏览器要使用的 desired capabilities。）
--proxy=SERVER:PORT  # （运行用例时连接到 server:port 代理服务器）
--proxy=USERNAME:PASSWORD@SERVER:PORT  # （使用带认证的代理）
--proxy-bypass-list=STRING # （以 ";" 分隔的绕过主机列表，例如 "*.foo.com"）
--proxy-pac-url=URL  # （通过 PAC_URL.pac 文件连接代理。）
--proxy-pac-url=USERNAME:PASSWORD@URL  # （带认证的 PAC URL 代理。）
--proxy-driver  # （驱动下载也走 --proxy=PROXY。）
--multi-proxy  # （多线程时允许多个带认证的代理。）
--agent=STRING  # （修改浏览器的 User-Agent 字符串。）
--mobile  # （以移动设备模拟器运行测试。）
--metrics=STRING  # （设置移动端参数："CSSWidth,CSSHeight,PixelRatio"。）
--chromium-arg="ARG=N,ARG2"  # （Chromium 启动参数，逗号分隔，无空格。）
--firefox-arg="ARG=N,ARG2"  # （Firefox 启动参数，逗号分隔，无空格。）
--firefox-pref=SET  # （设置 Firefox preference:value 集合，逗号分隔。）
--extension-zip=ZIP  # （加载 Chrome 扩展 .zip|.crx，逗号分隔。）
--extension-dir=DIR  # （加载 Chrome 扩展目录，逗号分隔。）
--disable-features="F1,F2"  # （禁用特性，逗号分隔，无空格。）
--binary-location=PATH  # （指定要使用的 Chromium 浏览器二进制路径。）
--driver-version=VER  # （指定 chromedriver 或 uc_driver 版本。）
--sjw  # （跳过 JS 等待 readyState 变为 "complete" 或 Angular 加载完成。）
--wfa  # （在特定动作后等待 AngularJS 加载完成。）
--pls=PLS  # （Chrome 的 pageLoadStrategy："normal"、"eager" 或 "none"。）
--headless  # （默认无头模式。Linux 默认使用此模式。）
--headless1  # （使用 Chrome 旧无头模式，速度快但有限制。）
--headless2  # （使用 Chrome 新无头模式，支持扩展。）
--headed  # （在 Linux 上以有头/GUI 模式运行测试。）
--xvfb  # （在 Linux 上使用 Xvfb 虚拟显示服务器运行。）
--xvfb-metrics=STRING  # （设置 Linux Xvfb 显示尺寸："Width,Height"。）
--locale=LOCALE_CODE  # （设置浏览器的语言区域代码。）
--interval=SECONDS  # （演示与引导步骤的自动播放间隔。）
--start-page=URL  # （测试开始时浏览器的起始 URL。）
--archive-logs  # （归档现有日志而非删除。）
--archive-downloads  # （归档旧下载文件而非删除。）
--time-limit=SECONDS  # （超过时间限制的用例安全失败。）
--slow  # （减慢自动化速度，比演示模式更快。）
--demo  # （减慢并可视化展示测试动作。）
--demo-sleep=SECONDS  # （慢速与演示模式动作后的等待时间。）
--highlights=NUM  # （演示模式动作的高亮动画次数。）
--message-duration=SECONDS  # （Messenger 提示的显示时长。）
--check-js  # （页面加载后检查 JavaScript 错误。）
--ad-block  # （拦截部分类型的广告加载。）
--host-resolver-rules=RULES  # （设置 host-resolver-rules，逗号分隔。）
--block-images  # （测试期间禁止图片加载。）
--do-not-track  # （向网站表示不愿被追踪。）
--verify-delay=SECONDS  # （MasterQA 验证检查前的延迟。）
--ee | --esc-end  # （允许用户用 ESC 键结束当前用例。）
--recorder  # （启用录制器，将浏览器操作转为代码。）
--rec-behave  # （与录制器模式相同，并生成 behave-gherkin。）
--rec-sleep  # （录制器开启时同时记录 self.sleep 调用。）
--rec-print  # （录制器开启时在用例结束后打印输出。）
--disable-cookies  # （禁用网站 Cookies，可能导致页面异常！）
--disable-js  # （禁用网站 JavaScript，可能导致页面异常！）
--disable-csp  # （禁用网站的内容安全策略 CSP。）
--disable-ws  # （禁用 Chromium 的 Web Security。）
--enable-ws  # （启用 Chromium 的 Web Security。）
--enable-sync  # （在网站上启用 "Chrome Sync"。）
--uc | --undetected  # （使用 undetected-chromedriver 绕过机器人检测。）
--uc-cdp-events  # （在 "--undetected" 模式下捕获 CDP 事件。）
--log-cdp  # （"goog:loggingPrefs", {"performance": "ALL", "browser": "ALL"}）
--remote-debug  # （同步至 Chrome Remote Debugger chrome://inspect/#devices）
--ftrace | --final-trace  # （每个用例后进入调试模式，不要在 CI 中使用！）
--dashboard  # （启用 SeleniumBase 仪表盘，保存于 dashboard.html）
--dash-title=STRING  # （设置仪表盘显示的标题。）
--enable-3d-apis  # （启用 WebGL 与 3D API。）
--swiftshader  # （Chrome "--use-gl=angle" / "--use-angle=swiftshader-webgl"）
--incognito  # （启用 Chrome 隐身模式。）
--guest  # （启用 Chrome 访客模式。）
--dark  # （启用 Chrome 深色模式。）
--devtools  # （浏览器打开时同时打开 DevTools。）
--rs | --reuse-session  # （在所有用例间复用浏览器会话。）
--rcs | --reuse-class-session  # （在同一测试类内复用会话。）
--crumbs  # （复用会话时在用例间清除所有 Cookies。）
--disable-beforeunload  # （在 Chrome 上禁用 "beforeunload" 事件。）
--window-position=X,Y  # （设置浏览器初始窗口位置。）
--window-size=WIDTH,HEIGHT  # （设置浏览器初始窗口尺寸。）
--maximize  # （以最大化窗口启动浏览器。）
--screenshot  # （每个用例结束时保存截图。）
--no-screenshot  # （除非用例显式请求，否则不保存截图。）
--visual-baseline  # （为视觉/布局测试设定基线。）
--wire  # （使用 selenium-wire 的 webdriver 替代 selenium webdriver。）
--external-pdf  # （Chromium "plugins.always_open_pdf_externally":True。）
--timeout-multiplier=MULTIPLIER  # （为默认超时值乘以倍数。）
--list-fail-page  # （在每个失败用例后列出失败页面 URL。）
```

（命令行选项的完整定义请见 **[这里](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/plugins/pytest_plugin.py)**。详细的命令行选项示例见 **[customizing_test_runs.md](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/customizing_test_runs.md)**）

--------

🔵 测试失败时，最近一次运行的日志和截图会保存到 `latest_logs/` 目录。如果在命令行加上 `--archive_logs` 选项，或在 [settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 中将 `ARCHIVE_EXISTING_LOGS` 设为 True，这些日志将被移动到 `archived_logs/`；否则下次运行开始时旧日志会被清理。`test_suite.py` 集合中包含一些故意失败的用例，便于观察日志机制。

```zsh
cd examples/

pytest test_suite.py --chrome

pytest test_suite.py --firefox
```

覆盖 seleniumbase/config/settings.py 的简便方式是使用自定义设置文件。
对应的命令行选项如下：（参考 [examples/custom_settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/custom_settings.py)）
`--settings_file=custom_settings.py`
（设置项包含默认超时值、双因素认证密钥、数据库凭据、S3 凭据等用例使用的重要配置。）

🔵 如果要在命令行向用例传递额外数据，请使用 `--data="ANY STRING"`。
在用例中通过 `self.data` 访问该值。

<a id="directory_configuration"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 目录配置：</h2>

🔵 使用 **`pytest`** 运行测试时，建议在根目录放一份 **[pytest.ini](https://github.com/seleniumbase/SeleniumBase/blob/master/pytest.ini)**；使用 **`pynose`** 时，建议放一份 **[setup.cfg](https://github.com/seleniumbase/SeleniumBase/blob/master/setup.cfg)**。这些文件指定了用例的默认配置。测试目录还应包含一个空的 **[__init__.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/offline_examples/__init__.py)**，以便测试文件可以从该目录导入其它文件。

🔵 `sbase mkdir DIR` 创建一个包含配置文件与示例用例的目录：

```zsh
sbase mkdir ui_tests
```

> 新目录将包含以下文件：

```zsh
ui_tests/
├── __init__.py
├── my_first_test.py
├── parameterized_test.py
├── pytest.ini
├── requirements.txt
├── setup.cfg
├── test_demo_site.py
└── boilerplates/
    ├── __init__.py
    ├── base_test_case.py
    ├── boilerplate_test.py
    ├── classic_obj_test.py
    ├── page_objects.py
    ├── sb_fixture_test.py
    └── samples/
        ├── __init__.py
        ├── google_objects.py
        ├── google_test.py
        ├── sb_swag_test.py
        └── swag_labs_test.py
```

<b>ProTip™：</b> 你也可以创建一个不含示例用例的最简模板目录，只需在 `sbase mkdir` 命令后加上 `-b` 或 `--basic`：

```zsh
sbase mkdir ui_tests --basic
```

> 新目录将包含以下文件：

```zsh
ui_tests/
├── __init__.py
├── pytest.ini
├── requirements.txt
└── setup.cfg
```

其中最重要的是 `pytest.ini` 配置文件，其次是空的 `__init__.py` 文件。还有一个 `setup.cfg` 文件（用于 pynose）。最后，`requirements.txt` 可以帮助你将 seleniumbase 安装到环境中（如果还未安装）。

<b>ProTip™：</b> 添加 `--gha` 可以同时生成一份带有默认配置的 GitHub Actions `.yml` 文件：

```zsh
ui_tests/
└── .github                    
    └── workflows/             
        └── python-package.yml
```

--------

<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 失败用例的日志文件：</h3>

我们来试一个故意失败的用例：

```python
""" test_fail.py """
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class MyTestClass(BaseCase):

    def test_find_army_of_robots_on_xkcd_desert_island(self):
        self.open("https://xkcd.com/731/")
        self.assert_element("div#ARMY_OF_ROBOTS", timeout=1)  # 这里会失败
```

可以从 `examples/` 目录这样运行：

```zsh
pytest test_fail.py
```

🔵 你会发现新建了一个 `./latest_logs/` 目录，用于保存失败用例的相关信息（与截图）。运行测试时，如果 [settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 中将 `ARCHIVE_EXISTING_LOGS` 设为 True，或在命令行加上 `--archive-logs`，旧日志会被归档到 archived_logs 目录；否则旧日志会被删除并被最新一次运行的日志替代。

--------

<a id="seleniumbase_dashboard"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> SeleniumBase 仪表盘：</h2>

🔵 在 pytest 中使用 `--dashboard` 选项会生成一个保存为 `dashboard.html` 的 SeleniumBase 仪表盘，并在用例运行过程中自动更新结果。例如：

```zsh
pytest --dashboard --rs --headless
```

<img src="https://seleniumbase.github.io/cdn/img/dashboard_1.png" alt="The SeleniumBase Dashboard" title="The SeleniumBase Dashboard" width="380" />

🔵 此外，你还可以将 SeleniumBase 仪表盘部署到自定义端口上。下面是用 Python `http.server` 的示例：

```zsh
python -m http.server 1948
```

🔵 现在可以访问 `http://localhost:1948/dashboard.html`，将仪表盘当作一个 Web 应用查看。需要两个独立的终端窗口：一个运行服务器，另一个在同一目录下运行测试。（按 <kbd>Ctrl+C</kbd> 停止 http 服务器。）

🔵 SeleniumBase 仪表盘的完整示例：

```zsh
pytest test_suite.py test_image_saving.py --dashboard --rs --headless
```

<img src="https://seleniumbase.github.io/cdn/img/dashboard_2.png" alt="The SeleniumBase Dashboard" title="The SeleniumBase Dashboard" width="520" />

--------

<a id="creating_visual_reports"></a>
<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 生成测试报告：</h2>

<h3>🔵 <code>pytest</code> HTML 报告：</h3>

✅ 使用 `--html=report.html` 可在测试套件结束后生成漂亮的 HTML 报告。

```zsh
pytest test_suite.py --html=report.html
```

<img src="https://seleniumbase.github.io/cdn/img/html_report.png" alt="Example Pytest Report" title="Example Pytest Report" width="520" />

✅ 当 pytest 的 html 报告与 SeleniumBase 仪表盘一起使用时，仪表盘的饼图会被加入到 html 报告中。如果在使用仪表盘的同时将 html 报告路径设置为与仪表盘相同（例如 `--dashboard --html=dashboard.html`），所有用例完成后，仪表盘就会变成一份高级 HTML 报告。

✅ 这是增强版 HTML 报告的示例：

```zsh
pytest test_suite.py --dashboard --html=report.html
```

<img src="https://seleniumbase.github.io/cdn/img/dash_report.jpg" alt="Dashboard Pytest HTML Report" title="Dashboard Pytest HTML Report" width="520" />

如果在 [Jenkins](https://www.jenkins.io/) 中查看 pytest html 报告，你可能需要 [配置 Jenkins 设置](https://stackoverflow.com/a/46197356/7058266) 让 html 正确渲染。这是由于 [Jenkins 修改了 CSP](https://www.jenkins.io/doc/book/system-administration/security/configuring-content-security-policy/) 所致。

你也可以使用 `--junit-xml=report.xml` 来生成 xml 报告。Jenkins 可借此提供更好的测试展示。

```zsh
pytest test_suite.py --junit-xml=report.xml
```

<h3>🔵 <code>pynose</code> 报告：</h3>

`--report` 选项会在测试套件完成后生成一份漂亮的报告。

```zsh
pynose test_suite.py --report
```

<img src="https://seleniumbase.github.io/cdn/img/nose_report.png" alt="Example pynose Report" title="Example pynose Report" width="320" />

（注意：你可以加上 `--show-report` 在测试套件完成后立即显示 pynose 报告。仅推荐在本地运行时使用 `--show-report`，因为它会暂停测试运行。）

<h3>🔵 <code>behave</code> 仪表盘与报告：</h3>

（[behave_bdd/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples/behave_bdd) 目录可在 [examples/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples) 中找到。）

```zsh
behave behave_bdd/features/ -D dashboard -D headless
```

<img src="https://seleniumbase.github.io/cdn/img/sb_behave_dashboard.png" title="SeleniumBase" width="520">

你也可以使用 `--junit` 为每个 <code translate="no">behave</code> 特性生成 `.xml` 报告。Jenkins 可借此提供更好的测试展示。

```zsh
behave behave_bdd/features/ --junit -D rs -D headless
```

<h3>🔵 Allure 报告：</h3>

参见：[https://allurereport.org/docs/pytest/](https://allurereport.org/docs/pytest/)

SeleniumBase 不再将 `allure-pytest` 作为内置依赖。如果需要使用，请先单独安装：

```zsh
pip install allure-pytest
```

之后你的用例就可以生成 Allure 结果文件，并通过 Allure Reports 处理。

```zsh
pytest test_suite.py --alluredir=allure_results
```

--------

<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 使用代理服务器：</h3>

如果你想为浏览器测试（Chromium 或 Firefox）使用代理服务器，可在命令行加上 `--proxy=IP_ADDRESS:PORT`。

```zsh
pytest proxy_test.py --proxy=IP_ADDRESS:PORT
```

如果代理服务器需要认证，可以这样使用（仅 Chromium 支持）：

```zsh
pytest proxy_test.py --proxy=USERNAME:PASSWORD@IP_ADDRESS:PORT
```

SeleniumBase 还支持 SOCKS4 与 SOCKS5 代理：

```zsh
pytest proxy_test.py --proxy="socks4://IP_ADDRESS:PORT"

pytest proxy_test.py --proxy="socks5://IP_ADDRESS:PORT"
```

为了便于使用，你可以将常用代理添加到 [proxy_list.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/proxy_list.py) 的 PROXY_LIST 中，然后通过 `--proxy=KEY_FROM_PROXY_LIST` 引用对应键的 IP_ADDRESS:PORT。

```zsh
pytest proxy_test.py --proxy=proxy1
```


<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 修改 User-Agent：</h3>

🔵 如果想为浏览器测试修改 User-Agent（仅 Chromium 与 Firefox），可在命令行加上 `--agent="USER AGENT STRING"`。

```zsh
pytest user_agent_test.py --agent="Mozilla/5.0 (Nintendo 3DS; U; ; en) Version/1.7412.EU"
```


<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 处理弹出框（Alert）：</h3>

🔵 <code translate="no">self.accept_alert()</code> 会自动等待并接受弹出框；<code translate="no">self.dismiss_alert()</code> 会自动等待并取消弹出框。某些情况下，例如 <code translate="no">self.click(SELECTOR)</code> 这类方法可能会自行关闭弹出框，因为它们会调用 JavaScript 确保页面 <code translate="no">readyState</code> 为 <code translate="no">complete</code> 后再继续。如果你需要接受被这种方式关闭的弹出框，可使用以下变通方式：调用 <code translate="no">self.find_element(SELECTOR).click()</code>（保留弹出框），然后用 <code translate="no">self.accept_alert()</code> 接受弹出框（<a href="https://github.com/seleniumbase/SeleniumBase/issues/600#issuecomment-647270426">详见这里</a>）。如果弹出框是间歇性的，可将相关代码包裹在 try/except 块中。


<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 为网站构建引导教程：</h3>

🔵 了解 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/tour_examples/ReadMe.md">SeleniumBase 交互式引导教程</a>（位于 `examples/tour_examples/` 目录），非常适合用来快速搭建网站的新手引导。


<a id="utilizing_advanced_features"></a>

--------

<div></div>
<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 生产环境与集成：</h3>

<div></div>
<details>
<summary> ▶️ 一些可以用于搭建测试生产环境的方法。（<b>点击展开</b>）</summary>

<ul>
<li>你可以搭建 <a href="https://jenkins.io/" target="_blank">Jenkins</a> 构建服务器，按固定周期运行测试。Jenkins 上无头自动化的真实示例可参考 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/azure/jenkins/ReadMe.md">SeleniumBase Jenkins on Azure</a> 或 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/google_cloud/ReadMe.md">SeleniumBase Jenkins on Google Cloud</a>。</li>

<li>你可以使用 <a href="https://selenium.dev/documentation/en/grid/" target="_blank">Selenium Grid</a> 在多台机器上分布式并行运行测试，提升测试规模。请查看 <a href="https://github.com/seleniumbase/SeleniumBase/tree/master/seleniumbase/utilities/selenium_grid">SeleniumBase 的 selenium_grid 目录</a>，其中包含你需要的一切，包括帮助你入门的 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/utilities/selenium_grid/ReadMe.md">Selenium Grid ReadMe</a>。</li>

<li>如果使用 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/mysql_installation.md">SeleniumBase MySQL 功能</a> 在服务器上保存测试结果，可以安装 <a href="https://dev.mysql.com/downloads/tools/workbench/">MySQL Workbench</a> 帮助更轻松地读写数据库。</li>

<li>如果使用 AWS，可以创建 <a href="https://aws.amazon.com/s3/" target="_blank">Amazon S3</a> 账户来保存测试日志与截图。要启用此功能，需在 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py">settings.py</a> 的 S3 部分填写连接信息，并在运行测试时加上 <code translate="no">--with-s3-logging</code>。</li>
</ul>

启用一些附加功能后运行测试的示例：

```zsh
pytest [YOUR_TEST_FILE.py] --with-db-reporting --with-s3-logging
```

</details>


<a id="detailed_method_specifications"></a>
<h3><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> 方法详解与示例：</h3>

🔵 **打开网页（及相关命令）：**

```python
self.open("https://xkcd.com/378/")  # 打开指定页面。

self.go_back()  # 返回上一页。

self.go_forward()  # 在历史记录中前进。

self.refresh_page()  # 重新加载当前页面。

self.get_current_url()  # 返回当前页面 URL。

self.get_page_source()  # 返回当前页面源码。
```

<b>ProTip™：</b> 你可以将 <code translate="no">self.get_page_source()</code> 与 Python 的 <code translate="no">find()</code> 命令结合，从 HTML 中查找特定内容。（如需更高级的解析，请参考 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_parse_soup.py">BeautifulSoup 示例</a>。）

```python
source = self.get_page_source()
head_open_tag = source.find('<head>')
head_close_tag = source.find('</head>', head_open_tag)
everything_inside_head = source[head_open_tag+len('<head>'):head_close_tag]
```

🔵 **点击：**

点击页面上的某个元素：

```python
self.click("div#my_id")
```

**ProTip™：** 在大多数浏览器中，你可以右键页面并选择 `检查元素` 来查看用于编写脚本所需的 CSS 选择器细节。

🔵 **输入文本：**

<code translate="no">self.type(selector, text)</code> 会用指定的值更新匹配元素的文本内容。如果元素缺失或不可编辑，会抛出异常。例如：

```python
self.type("input#id_value", "2012")
```

你也可以使用 <code translate="no">self.add_text()</code> 或 <a href="https://www.selenium.dev/documentation/webdriver/" target="_blank">WebDriver</a> 的 <code translate="no">.send_keys()</code>，但这些方法不会先清空文本框。

🔵 **获取页面元素的文本：**

```python
text = self.get_text("header h2")
```

🔵 **获取元素的属性值：**

```python
attribute = self.get_attribute("#comic img", "title")
```

🔵 **在指定秒数内断言元素存在于页面：**

```python
self.wait_for_element_present("div.my_class", timeout=10)
```

（注意：也可以使用 `self.assert_element_present(ELEMENT)`）

🔵 **在指定秒数内断言元素在页面上可见：**

```python
self.wait_for_element_visible("a.my_class", timeout=5)
```

（注意：简短版本是 `self.find_element(ELEMENT)` 和 `self.assert_element(ELEMENT)`。其中 `find_element()` 会返回元素。）

由于上述方法返回元素，你可以将其与 `.click()` 链式组合：

```python
self.find_element("a.my_class", timeout=5).click()

# 但更建议使用下面这条等价的语句：

self.click("a.my_class")  # 推荐这样写！
```

**ProTip™：** 你可以使用点号在 CSS 选择器中表示类名（例如：`div.class_name`），它是 `div[class="class_name"]` 的简化写法。

你也可以使用 `*=` 在 CSS 选择器中匹配任意部分值，例如：

```python
self.click('a[name*="partial_name"]')
```

🔵 **在指定秒数内断言元素中文本可见：**

```python
self.assert_text("Make it so!", "div#trek div.picard div.quotes")
self.assert_text("Tea. Earl Grey. Hot.", "div#trek div.picard div.quotes", timeout=3)
```

（注意：`self.find_text(TEXT, ELEMENT)` 与 `self.wait_for_text(TEXT, ELEMENT)` 也能完成此操作。出于向后兼容，旧方法名仍保留，但默认超时可能不同。）

🔵 **任意断言：**

```python
self.assert_true(var1 == var2)

self.assert_false(var1 == var2)

self.assert_equal(var1, var2)
```

🔵 **常用条件判断：（含趣味示例）**

❓ `is_element_visible(selector):`  （元素在页面上可见）

```python
if self.is_element_visible('div#warning'):
    print("红色警报：可能发生了什么糟糕的事情！")
```

❓ `is_element_present(selector):`  （元素存在于 HTML 中）

```python
if self.is_element_present('div#top_secret img.tracking_cookie'):
    self.contact_cookie_monster()  # 这并非 SeleniumBase 的真实方法
else:
    current_url = self.get_current_url()
    self.contact_the_nsa(url=current_url, message="Dark Zone Found")  # 这并非 SeleniumBase 的真实方法
```

```python
def is_there_a_cloaked_klingon_ship_on_this_page():
    if self.is_element_present("div.ships div.klingon"):
        return not self.is_element_visible("div.ships div.klingon")
    return False
```

❓ `is_text_visible(text, selector):`  （元素中文本可见）

```python
if self.is_text_visible("You Shall Not Pass!", "h1"):
    self.open("https://www.youtube.com/watch?v=3xYXUeSmb-Y")
```

<div></div>
<details>
<summary> ▶️ 点击查看 <code translate="no">is_text_visible():</code> 的更长示例</summary>

```python
def get_mirror_universe_captain_picard_superbowl_ad(superbowl_year):
    selector = "div.superbowl_%s div.commercials div.transcript div.picard" % superbowl_year
    if self.is_text_visible("Yes, it was I who summoned you all here.", selector):
        return "Picard Paramount+ Superbowl Ad 2020"
    elif self.is_text_visible("Commander, signal the following: Our Network is Secure!"):
        return "Picard Mirror Universe iboss Superbowl Ad 2018"
    elif self.is_text_visible("For the Love of Marketing and Earl Grey Tea!", selector):
        return "Picard Mirror Universe HubSpot Superbowl Ad 2015"
    elif self.is_text_visible("Delivery Drones... Engage", selector):
        return "Picard Mirror Universe Amazon Superbowl Ad 2015"
    elif self.is_text_visible("Bing it on Screen!", selector):
        return "Picard Mirror Universe Microsoft Superbowl Ad 2015"
    elif self.is_text_visible("OK Glass, Make it So!", selector):
        return "Picard Mirror Universe Google Superbowl Ad 2015"
    elif self.is_text_visible("Number One, I've Never Seen Anything Like It.", selector):
        return "Picard Mirror Universe Tesla Superbowl Ad 2015"
    elif self.is_text_visible("Let us make sure history never forgets the name ... Facebook", selector):
        return "Picard Mirror Universe Facebook Superbowl Ad 2015"
    elif self.is_text_visible("""With the first link, the chain is forged.
                              The first speech censored, the first thought forbidden,
                              the first freedom denied, chains us all irrevocably.""", selector):
        return "Picard Mirror Universe Wikimedia Superbowl Ad 2015"
    else:
        raise Exception("Reports of my assimilation are greatly exaggerated.")
```

</details>

❓ `is_link_text_visible(link_text):`

```python
if self.is_link_text_visible("Stop! Hammer time!"):
    self.click_link("Stop! Hammer time!")
```

<h3>🔵 切换标签页：</h3>

<p>如果用例打开了新的标签页/窗口，可以切换过去。（SeleniumBase 会自动切换到非 <code translate="no">about:blank</code> 的新标签页。）</p>

```python
self.switch_to_window(1)  # 切换到新标签页（0 是第一个）
```

<h3>🔵 如何处理 iframe：</h3>

🔵 <b>iframe</b> 与新窗口遵循相同的原则：必须先切入到 iframe 才能在其中执行操作：

```python
self.switch_to_frame("iframe")
# ... 在 iframe 中执行操作
self.switch_to_parent_frame()  # 退出当前 iframe
```

要从多层嵌套的 iframe 中退出，可使用 `self.switch_to_default_content()`。（如果只在单层 iframe 内，效果与 `self.switch_to_parent_frame()` 相同。）

```python
self.switch_to_frame('iframe[name="frame1"]')
self.switch_to_frame('iframe[name="frame2"]')
# ... 在内层 iframe 中执行操作
self.switch_to_default_content()  # 回到主页面
```

🔵 你也可以使用上下文管理器在 iframe 内操作：

```python
with self.frame_switch("iframe"):
    # ... 在代码块内执行操作
# 离开 iframe
```

也支持嵌套 iframe：

```python
with self.frame_switch('iframe[name="frame1"]'):
    with self.frame_switch('iframe[name="frame2"]'):
        # ... 在代码块内执行操作
    # 现在回到第一个 iframe 中
# 已经离开所有 iframe
```

<h3>🔵 如何执行自定义 jQuery 脚本：</h3>

<p>jQuery 是强大的 JavaScript 库，可以让你在浏览器中执行高级操作。
如果当前页面已加载 jQuery，你可以直接执行 jQuery 脚本。
要确认这一点，可在 HTML 中查找类似的标签：</p>

```html
<script src="https://ajax.googleapis.com/ajax/libs/jquery/3.6.3/jquery.min.js"></script>
```

🔵 即使页面尚未加载 jQuery，也可以使用它，先调用以下命令即可：

```python
self.activate_jquery()
```

<div></div>
<details>
<summary> ▶️ 在脚本中使用 jQuery 的若干示例。（<b>点击展开</b>）</summary>

```python
self.execute_script("jQuery, window.scrollTo(0, 600)")  # 滚动页面

self.execute_script("jQuery('#annoying-widget').hide()")  # 隐藏页面元素

self.execute_script("jQuery('#hidden-widget').show(0)")  # 显示页面隐藏元素

self.execute_script("jQuery('#annoying-button a').remove()")  # 移除页面元素

self.execute_script("jQuery('%s').mouseover()" % (mouse_over_item))  # 鼠标悬停元素

self.execute_script("jQuery('input#the_id').val('my_text')")  # 快速输入文本

self.execute_script("jQuery('div#dropdown a.link').click()")  # 点击页面元素

self.execute_script("return jQuery('div#amazing')[0].text")  # 返回元素的 css "text"

self.execute_script("return jQuery('textarea')[2].value")  # 返回页面中第 3 个 textarea 的 css "value"
```

（以上大部分操作都可以直接通过内置的 SeleniumBase 方法完成。）

</details>

<h3>🔵 如何处理严格的 CSP：</h3>

❗ 部分网站设置了严格的 [内容安全策略 CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP)，阻止用户加载 jQuery 等外部库。如果你需要在这些网站上使用 jQuery 或其它 JS 库，可在 `pytest` 命令行加上 `--disable-csp`，加载一个绕过 CSP 的 Chromium 扩展。

<h3>🔵 更多 JavaScript 玩法：</h3>

<div></div>
<details>
<summary> ▶️ 此示例使用 JavaScript 在页面创建一个推荐按钮，然后点击它。（<b>点击展开</b>）</summary>

```python
start_page = "https://xkcd.com/465/"
destination_page = "https://github.com/seleniumbase/SeleniumBase"
self.open(start_page)
referral_link = '''<a class='analytics test' href='%s'>Free-Referral Button!</a>''' % destination_page
self.execute_script('''document.body.innerHTML = \"%s\"''' % referral_link)
self.click("a.analytics")  # 点击生成的按钮
```

（应大众需求，该流量生成示例已通过 <code translate="no">self.generate_referral(start_page, end_page)</code> 与 <code translate="no">self.generate_traffic(start_page, end_page, loops)</code> 方法集成进 SeleniumBase。）

</details>

<h3>🔵 如何使用 Deferred Asserts（延迟断言）：</h3>

<p>假设你想在一个用例中验证页面上的多个不同元素，又不希望测试在第一次失败时就立刻终止——这样你就可以一次性发现页面上多个缺失元素，而不必反复重跑用例。这正是延迟断言的用途。例如：</p>

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class DeferredAssertTests(BaseCase):
    def test_deferred_asserts(self):
        self.open("https://xkcd.com/993/")
        self.wait_for_element("#comic")
        self.deferred_assert_element('img[alt="Brand Identity"]')
        self.deferred_assert_element('img[alt="Rocket Ship"]')  # 会失败
        self.deferred_assert_element("#comicmap")
        self.deferred_assert_text("Fake Item", "ul.comicNav")  # 会失败
        self.deferred_assert_text("Random", "ul.comicNav")
        self.deferred_assert_element('a[name="Super Fake !!!"]')  # 会失败
        self.deferred_assert_exact_text("Brand Identity", "#ctitle")
        self.deferred_assert_exact_text("Fake Food", "#comic")  # 会失败
        self.process_deferred_asserts()
```

<code translate="no">deferred_assert_element()</code> 与 <code translate="no">deferred_assert_text()</code> 会保存所有原本会被抛出的异常。
要在用例最后将所有失败的延迟断言以单条异常的形式抛出，请记得在用例方法末尾调用 <code translate="no">self.process_deferred_asserts()</code>。如果你的用例跨越多个页面，可以在跳转新页面前调用 <code translate="no">self.process_deferred_asserts()</code>，确保日志截图与延迟断言所在的 URL 对应。

<h3>🔵 如何访问原生 <a href="https://www.selenium.dev/documentation/webdriver/" target="_blank">WebDriver</a>：</h3>

<p>如果你需要访问标准 <a href="https://www.selenium.dev/documentation/webdriver/" target="_blank">WebDriver</a> 的命令，可以这样直接调用：</p>

```python
self.driver.delete_all_cookies()
capabilities = self.driver.capabilities
self.driver.find_elements("partial link text", "GitHub")
```

（一般来说，应优先使用 SeleniumBase 提供的等价方法。）

<h3>🔵 如何自动重试失败的用例：</h3>

<p>你可以使用 <code translate="no">pytest --reruns=NUM</code> 让失败用例重试指定次数。再加上 <code translate="no">--reruns-delay=SECONDS</code> 可在每次重试之间等待相应秒数。例如：</p>

```zsh
pytest --reruns=1 --reruns-delay=1
```

<p>你也可以使用 <code translate="no">@retry_on_exception()</code> 装饰器来重试失败的方法。（先导入：<code translate="no">from seleniumbase import decorators</code>）。要了解更多 SeleniumBase 装饰器，<a href="https://github.com/seleniumbase/SeleniumBase/tree/master/seleniumbase/common">点击这里</a>。</p>

--------

> "在代码部署到生产环境之前，先在 QA 阶段抓出 Bug！"

<p align="left"><a href="https://seleniumbase.io/error_page" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/error_page.gif" alt="Catch bugs in QA before deploying code to Production!" title="Catch bugs in QA before deploying code to Production!" /></a></p>

--------

<h2><img src="https://seleniumbase.github.io/img/logo7.png" title="SeleniumBase" width="32" /> Kiti 后台自动化（本仓库定制）</h2>

> 本节介绍仓库在上游 SeleniumBase 之上为 **Kiti 运营/审计后台** 沉淀的自动化体系，包括用例目录、运行方式、Allure 报告增强、以及如何扩展新脚本。
> 如果你只是想了解 SeleniumBase 框架本身，可以跳过本节。

<h3>🗂️ 仓库目录概览</h3>

```text
Kiti_Operation_backend/                # 运营后台测试套件
├── script/
│   ├── conftest.py                    # pytest-html + Allure 双报告 hooks
│   ├── allure_shim.py                 # Allure no-op fallback（未装 allure-pytest 时降级）
│   ├── login_flow.py                  # 登录基类 + test_login_only
│   ├── issue_gold.py / issue_merchant_gold.py / issue_points.py
│   ├── issue_svip_points.py / issue_game_coin.py        # 单笔货币发放
│   ├── test_anchor_join_guild.py      # 主播入会
│   ├── test_game_white_list.py        # 游戏白名单
│   ├── test_svip_points_mall_sort.py  # SVIP 积分商城排序
│   ├── test_send_push_non_crowd.py    # 非人群包 push
│   └── test_send_push_crowd.py        # 人群包 push（继承非人群包）
└── test_data/                         # 测试附件（cover_tr.png、模板.txt 等）

Kiti_Audit_backend/                    # 审计后台测试套件
└── script/
    ├── conftest.py
    ├── allure_shim.py
    ├── login_flow.py                  # 审计后台登录基类
    └── test_report_management.py      # 举报管理：筛选 + 审核流程

reports/                               # 运行产物（已在 .gitignore 忽略）
├── allure-results/                    # Allure 原始结果
└── allure-report/                     # allure generate 后的可视化报告
```

<h3>🚀 安装项目依赖</h3>

```zsh
# 1) 安装 SeleniumBase + 业务依赖
pip install -r requirements.txt
pip install ddddocr            # 登录验证码 OCR

# 2) 安装 Allure（报告核心）
pip install allure-pytest      # 用例运行时写 allure-results
# 安装 Allure 命令行（任选其一）
npm install -g allure-commandline      # 需要 Java 11+
# 或 scoop install allure                # Windows
# 或 brew install allure                 # macOS
```

<h3>🧪 现有用例 & Allure 标签</h3>

| 文件 | epic | feature | story | severity |
| --- | --- | --- | --- | --- |
| `Kiti_Operation_backend/script/login_flow.py::test_login_only` | Kiti Operation Backend | 登录 | 运营后台登录流程 | BLOCKER |
| `issue_gold.py::test_issue_gold_single` | Kiti Operation Backend | 货币管理 | 单笔发放金币 | CRITICAL |
| `issue_merchant_gold.py::test_issue_merchant_gold_single` | Kiti Operation Backend | 货币管理 | 单笔发放币商金币 | CRITICAL |
| `issue_points.py::test_issue_points_single` | Kiti Operation Backend | 货币管理 | 单笔发放积分 | CRITICAL |
| `issue_svip_points.py::test_issue_svip_points_single` | Kiti Operation Backend | 货币管理 | 单笔发放 SVIP 积分 | CRITICAL |
| `issue_game_coin.py::test_issue_game_coin_single` | Kiti Operation Backend | 货币管理 | 单笔发放游戏币 | CRITICAL |
| `test_anchor_join_guild.py::test_anchor_join_guild` | Kiti Operation Backend | 主播管理 | 主播入会 | CRITICAL |
| `test_game_white_list.py::test_add_game_white_list_user` | Kiti Operation Backend | 游戏管理 | 新增游戏白名单 | CRITICAL |
| `test_svip_points_mall_sort.py::test_svip_points_mall_sort` | Kiti Operation Backend | SVIP 积分商城 | 商品排序（拖拽/置顶/上架/下架） | CRITICAL |
| `test_send_push_non_crowd.py::test_send_push_non_crowd` | Kiti Operation Backend | Push 管理 | 非人群包发送 push | CRITICAL |
| `test_send_push_crowd.py::test_send_push_crowd` | Kiti Operation Backend | Push 管理 | 人群包发送 push | CRITICAL |
| `Kiti_Audit_backend/script/login_flow.py::test_login_only` | Kiti Audit Backend | 登录 | 审计后台登录流程 | BLOCKER |
| `test_report_management.py::test_report_management_filters_and_audit` | Kiti Audit Backend | 举报管理 | 筛选与审核流程 | CRITICAL |

<h3>▶️ 运行用例</h3>

```zsh
# 单条用例（运营后台 - 非人群包 push）
python -m pytest Kiti_Operation_backend/script/test_send_push_non_crowd.py --headed -s

# 整个运营后台套件 + 双报告（pytest-html + Allure）
python -m pytest Kiti_Operation_backend/script `
  --headed `
  --alluredir=reports/allure-results `
  --html=reports/operation.html --self-contained-html

# 同时跑两个 backend：因为两个目录各有一份 login_flow.py（模块名冲突），
# 推荐分别指定文件而不是父目录
python -m pytest `
  Kiti_Operation_backend/script `
  Kiti_Audit_backend/script/test_report_management.py `
  --alluredir=reports/allure-results

# 生成并打开 Allure 报告
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
# 或一步起服务
allure serve reports/allure-results

# 按 Allure 标签筛选（只跑「货币管理」）
python -m pytest Kiti_Operation_backend/script --allure-features="货币管理"
# 只跑非阻塞 + 严重级别
python -m pytest Kiti_Operation_backend/script --allure-severities=blocker,critical

# 数据驱动（货币发放类用例统一通过 --data 传 id/amount）
python -m pytest Kiti_Operation_backend/script/issue_gold.py --headed -s `
  --data="id=100019417,amount=1000"

# 不真实提交（仅做填写验证，避免污染测试环境）
$env:KITI_ANCHOR_JOIN_SUBMIT="0"
$env:KITI_GAME_WHITE_LIST_SUBMIT="0"
$env:KITI_AUDIT_SUBMIT="0"
python -m pytest Kiti_Operation_backend/script/test_anchor_join_guild.py --headed -s
```

<h3>📊 Allure 增强机制</h3>

仓库在 `Kiti_*_backend/script/conftest.py` 里做了三件事，让所有用例**默认**就拥有体面的 Allure 报告：

1. **自动注入默认标签**：若用例没有显式声明，`pytest_collection_modifyitems` 会按 `epic = Kiti Operation/Audit Backend`、`feature = <模块名推导>`、`story = <类名推导>` 自动补齐。
2. **自动附加证据**：在 `pytest_runtest_makereport` 中把以下内容统一附到 Allure 报告 + pytest-html：
   - 失败/结束截图（PNG）
   - 当前页面 URL（TEXT）
   - 浏览器 console logs（TEXT）
   - 业务上下文 `_kiti_report_context`（TEXT）
3. **driver 退出后仍可附件**：用例在执行过程中把上述数据写入 `self._kiti_report_screenshot / _kiti_report_url / _kiti_report_browser_logs`，conftest 在生成报告时优先读取这些实例字段——即便此时 `driver` 已被关闭也不影响。

每个用例脚本通过 `from allure_shim import allure` 引入 Allure：

```python
from allure_shim import allure

class KitiIssueGoldTest(BaseCase):
    @allure.epic("Kiti Operation Backend")
    @allure.feature("货币管理")
    @allure.story("单笔发放金币")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_issue_gold_single(self):
        allure.attach(
            json.dumps({"user_id": uid, "amount": amount}, ensure_ascii=False),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )
        with allure.step("登录运营后台并进入「货币发放」页"):
            ...
        with allure.step("打开「单笔发放」弹窗并填写表单"):
            ...
        with allure.step("提交并验证发放成功提示"):
            ...
```

`allure_shim` 在未安装 `allure-pytest` 时会自动降级为 no-op，**保证脚本在任意环境都能直接 `python xxx.py` 跑通**，不会因为缺包炸掉业务流程。

> ⚠️ 注意：基类（`KitiLoginFlowTest` / `KitiAuditLoginFlowTest`）和会被继承的脚本（`KitiSendPushNonCrowdTest`）的 Allure 标签放在 **方法级**，避免子类继承后 epic/feature/story **叠加到两组**，让 Allure 侧边栏出现重复分类。

<h3>🆕 新增一个业务脚本</h3>

参考 `.cursor/skills/seleniumbase-unit-tests/SKILL.md` 中的「SeleniumBase 单测开发流程」，简版步骤：

1. 在 `Kiti_Operation_backend/script/` 下新建 `test_<feature>.py`，继承 `KitiLoginFlowTest`（自动复用登录 + 验证码识别）。
2. 顶部 `from allure_shim import allure` + `from login_flow import KitiLoginFlowTest`。
3. `class` 加 `@allure.epic/feature/story/severity` 四件套；`test_*` 方法用 `with allure.step("...")` 拆步骤；入参用 `allure.attach(JSON)` 附在报告里。
4. 在测试末尾设置 `self._kiti_report_url / _kiti_report_browser_logs / _kiti_report_context` + `_kiti_report_screenshot`（或调用脚本里的 `_capture_report_screenshot` 帮助函数）。
5. 失败前先 `_capture_report_screenshot(...)` 再 `self.fail(...)`，确保 Allure 失败 step 里能看到截图证据。
6. 跑一次 `python -m pytest <path> --headed --alluredir=reports/allure-results` 验证标签和附件。

--------

<div><a href="https://github.com/seleniumbase/SeleniumBase/issues?q=is%3Aissue+is%3Aclosed"><img src="https://img.shields.io/github/issues-closed-raw/seleniumbase/SeleniumBase.svg?color=22BB88" title="Closed Issues" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/pulls?q=is%3Apr+is%3Aclosed"><img src="https://img.shields.io/github/issues-pr-closed/seleniumbase/SeleniumBase.svg?logo=github&logoColor=white&color=22BB99" title="Closed Pull Requests" /></a></div>
</p>

<p align="left"><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/sb_logo_10t.png" alt="SeleniumBase" title="SeleniumBase" width="274" /></a></p>

<a href="https://pypi.org/project/seleniumbase/" target="_blank"><img src="https://img.shields.io/pypi/pyversions/seleniumbase.svg?color=22AAEE&logo=python&logoColor=FEDC54" title="Supported Python Versions" /></a>

<p><div>
<span><a href="https://www.youtube.com/playlist?list=PLp9uKicxkBc5UIlGi2BuE3aWC7JyXpD3m"><img src="https://seleniumbase.github.io/cdn/img/youtube.png" title="SeleniumBase Playlist on YouTube" alt="SeleniumBase Playlist on YouTube" width="70" /></a></span>
<span><a href="https://github.com/seleniumbase/SeleniumBase"><img src="https://seleniumbase.github.io/img/social/share_github.svg" title="SeleniumBase on GitHub" alt="SeleniumBase on GitHub" width="64" /></a></span>
<span><a href="https://discord.gg/EdhQTn3EyE"><img src="https://seleniumbase.github.io/other/discord_icon.png" title="SeleniumBase on Discord" alt="SeleniumBase on Discord" width="66" /></a></span>
<span><a href="https://www.facebook.com/SeleniumBase"><img src="https://seleniumbase.io/img/social/share_facebook.svg" title="SeleniumBase on Facebook" alt="SeleniumBase on Facebook" width="62" /></a></span>
</div></p>
<div><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/super_logo_sb3.png" title="SeleniumBase" width="310" /></a></div>
<div><a href="https://seleniumbase.io"><img src="https://img.shields.io/badge/docs-seleniumbase.io-11BBAA.svg" alt="SeleniumBase Docs" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/LICENSE"><img src="https://img.shields.io/badge/license-MIT-22BBCC.svg" title="SeleniumBase" /></a> <a href="https://github.com/seleniumbase/SeleniumBase/stargazers"><img src="https://img.shields.io/github/stars/seleniumbase/seleniumbase.svg?color=19A57B" title="Stargazers" /></a></div>
<div><a href="https://github.com/seleniumbase/SeleniumBase"><img src="https://img.shields.io/badge/tested%20with-SeleniumBase-04C38E.svg" alt="Tested with SeleniumBase" /></a> <img src="https://views.whatilearened.today/views/github/seleniumbase/SeleniumBase.svg" width="98px" height="20px" alt="Views" /></div>
<div align="left"></div>
<div><a href="https://pepy.tech/projects/seleniumbase?timeRange=threeMonths&category=version&includeCIDownloads=true&granularity=daily&viewType=line&versions=*" target="_blank"><img src="https://static.pepy.tech/badge/seleniumbase" alt="SeleniumBase PyPI downloads" /></a> <a href="https://discord.gg/EdhQTn3EyE" target="_blank"><img src="https://img.shields.io/discord/727927627830001734?color=7289DA&label=Discord&logo=discord&logoColor=white"/></a></div>