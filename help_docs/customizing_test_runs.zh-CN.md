<!-- SeleniumBase 文档 -->

<a id="customizing_test_runs"></a>

<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="40"> 选项 / 自定义</h2>

<h3>🎛️ SeleniumBase 提供了多种设置选项的方式，具体取决于你使用的格式。可以通过命令行或方法调用来设置选项。</h3>

<blockquote>
<p dir="auto"></p>
<ul dir="auto">
<li><a href="#pytest_options"><strong>01. <code>pytest</code> 命令行选项</strong></a></li>
<li><a href="#sb_options"><strong>02. <code>SB()</code> 方法选项</strong></a></li>
<li><a href="#driver_options"><strong>03. <code>Driver()</code> 方法选项</strong></a></li>
<li><a href="#sb_cdp_chrome_options"><strong>04. <code>sb_cdp.Chrome()</code> 方法选项</strong></a></li>
<li><a href="#activate_cdp_mode_options"><strong>05. <code>activate_cdp_mode()</code> 方法选项</strong></a></li>
</ul>
</blockquote>

--------

<a id="pytest_options"></a>
<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 01. <code>pytest</code> 命令行选项</h2>

🎛️ SeleniumBase 的 [pytest 插件](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/plugins/pytest_plugin.py) 允许你通过 CLI（命令行界面）自定义测试运行，提供了用于设置/启用浏览器类型、仪表盘模式、演示模式、无头模式、移动端模式、多线程模式、Recorder 模式、UC 模式（隐身）、复用会话模式、代理模式等众多选项。

🎛️ 以下是一些配置测试的示例，可在 [examples/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples) 目录下运行：

```zsh
# 在 Chrome 中运行测试（默认浏览器）
pytest my_first_test.py

# 在 Edge 中运行测试
pytest test_swag_labs.py --edge

# 在演示模式下运行测试（高亮断言）
pytest test_demo_site.py --demo

# 在无头模式下运行测试（浏览器不可见）
pytest test_demo_site.py --headless

# 使用 [n] 个线程多线程运行测试
pytest test_suite.py -n4

# 在所有用例间复用浏览器会话（"--reuse-session"）
pytest test_suite.py --rs

# 复用浏览器会话，但在用例之间清除 Cookie
pytest test_suite.py --rs --crumbs

# 为测试结果创建一个实时仪表盘
pytest test_suite.py --dashboard

# 测试结束后生成 pytest-html 报告
pytest test_suite.py --html=report.html

# 让失败的用例多重试几次
pytest test_suite.py --reruns=1

# 在用例开始时进入调试模式（"n": next，"c": continue）
pytest test_null.py --trace -s

# 在用例失败时进入调试模式（"n": next，"c": continue）
pytest test_fail.py --pdb -s

# 在用例结束时进入调试模式（"n": next，"c": continue）
pytest test_fail.py --ftrace -s

# 在用例开始时启用 Recorder/调试模式（按 "c" 继续）
pytest test_null.py --recorder --trace -s

# 向用例传入额外数据（通过调用 self.data 获取）
pytest my_first_test.py --data="ABC"

# 在本地 Selenium Grid 上运行测试
pytest test_suite.py --server="127.0.0.1"

# 在远程 Selenium Grid 上运行测试
pytest test_suite.py --server=IP_ADDRESS --port=4444

# 在带身份验证的远程 Selenium Grid 上运行测试
pytest test_suite.py --server=USERNAME:KEY@IP_ADDRESS --port=80

# 通过代理服务器运行测试
pytest proxy_test.py --proxy=IP_ADDRESS:PORT

# 通过带身份验证的代理服务器运行测试
pytest proxy_test.py --proxy=USERNAME:PASSWORD@IP_ADDRESS:PORT

# 在运行测试时设置浏览器的 User Agent
pytest user_agent_test.py --agent="USER-AGENT-STRING"

# 使用 Chrome 的移动设备模拟器运行测试（默认设置）
pytest test_swag_labs.py --mobile

# 运行移动端测试，并指定 CSS 宽度、CSS 高度和像素比
pytest test_swag_labs.py --mobile --metrics="360,640,2"

# 使用 UC 模式运行测试以规避机器人检测服务
pytest verify_undetected.py --uc

# 在运行测试时修改 SeleniumBase 默认设置
pytest my_first_test.py --settings-file=custom_settings.py
```

🎛️ 对大多数用例而言，你可以将 `pytest` 替换为 `nosetests`，但推荐使用 `pytest`。（如果未指定，默认浏览器为 `chrome`。）

🎛️ 如果你在 SeleniumBase 仓库之外使用 `pytest` 来运行测试，那么你需要在新文件夹结构的根目录下放置一份 [pytest.ini](https://github.com/seleniumbase/SeleniumBase/blob/master/pytest.ini) 副本。如果使用 `nosetests`，则同样需要 [setup.cfg](https://github.com/seleniumbase/SeleniumBase/blob/master/setup.cfg)。

🎛️ 以下是 `pytest` 自带的一些常用命令行选项：

```zsh
-v  # 详细模式。打印每个用例的完整名称并显示更多细节。
-q  # 安静模式。运行测试时在控制台输出更少的细节。
-x  # 在第一个失败用例出现后停止运行。
--html=report.html  # 测试结束后生成详细的 pytest-html 报告。
--co | --collect-only  # 显示将会运行哪些测试（不实际运行）。
--co -q  # （两个选项一起用！）—— 进行 dry run 并显示完整用例名称。
-n=NUM  # 使用该数量的线程多线程运行测试。（加速测试运行！）
-s  # 显示 print 语句。（在存在 pytest.ini 时默认开启。）
--junit-xml=report.xml  # 测试结束后生成 junit-xml 报告。
--pdb  # 用例失败时进入事后调试模式。（不要在 CI 中使用！）
--trace  # 在每个用例开始时进入调试模式。（不要在 CI 中使用！）
-m=MARKER  # 运行带有指定 pytest 标记的用例。
```

🎛️ SeleniumBase 还为测试提供了额外的 `pytest` 命令行选项：

```zsh
--browser=BROWSER  # （要使用的浏览器，默认："chrome"。）
--chrome  # （等价于 "--browser=chrome"。默认开启。）
--edge  # （等价于 "--browser=edge"。）
--firefox  # （等价于 "--browser=firefox"。）
--safari  # （等价于 "--browser=safari"。）
--settings-file=FILE  # （覆盖 SeleniumBase 默认设置。）
--env=ENV  # （设置测试环境，用例中通过 "self.env" 访问。）
--account=STR  # （设置账户，用例中通过 "self.account" 访问。）
--data=STRING  # （额外测试数据，用例中通过 "self.data" 访问。）
--var1=STRING  # （额外测试数据，用例中通过 "self.var1" 访问。）
--var2=STRING  # （额外测试数据，用例中通过 "self.var2" 访问。）
--var3=STRING  # （额外测试数据，用例中通过 "self.var3" 访问。）
--variables=DICT  # （额外测试数据，用例中通过 "self.variables" 访问。）
--user-data-dir=DIR  # （设置要使用的 Chrome 用户数据目录。）
--protocol=PROTOCOL  # （Selenium Grid 协议：http|https。）
--server=SERVER  # （用于测试的 Selenium Grid 服务器/IP。）
--port=PORT  # （测试服务器使用的 Selenium Grid 端口。）
--cap-file=FILE  # （要使用的浏览器 desired capabilities。）
--cap-string=STRING  # （要使用的浏览器 desired capabilities。）
--proxy=SERVER:PORT  # （运行测试时连接到 server:port 代理）
--proxy=USERNAME:PASSWORD@SERVER:PORT  # （使用带身份验证的代理服务器）
--proxy-bypass-list=STRING # （以 ";" 分隔的、要绕过的主机，例如 "*.foo.com"）
--proxy-pac-url=URL  # （使用 PAC_URL.pac 文件连接到代理服务器。）
--proxy-pac-url=USERNAME:PASSWORD@URL  # （带身份验证的代理 PAC URL。）
--proxy-driver  # （如果需要下载驱动，将使用 --proxy=PROXY。）
--multi-proxy  # （多线程时允许使用多个带身份验证的代理。）
--agent=STRING  # （修改浏览器的 User-Agent 字符串。）
--mobile  # （在运行测试时使用移动设备模拟器。）
--metrics=STRING  # （设置移动端指标："CSSWidth,CSSHeight,PixelRatio"。）
--chromium-arg="ARG=N,ARG2"  # （设置 Chromium 参数，"," 分隔，无空格。）
--firefox-arg="ARG=N,ARG2"  # （设置 Firefox 参数，逗号分隔，无空格。）
--firefox-pref=SET  # （设置 Firefox 偏好 preference:value，逗号分隔。）
--extension-zip=ZIP  # （加载 Chrome 扩展 .zip|.crx，逗号分隔。）
--extension-dir=DIR  # （加载 Chrome 扩展目录，逗号分隔。）
--disable-features="F1,F2"  # （禁用功能，逗号分隔，无空格。）
--binary-location=PATH  # （设置要使用的 Chromium 浏览器二进制路径。）
--driver-version=VER  # （设置要使用的 chromedriver 或 uc_driver 版本。）
--sjw  # （跳过等待 readyState 为 "complete" 或 Angular 加载完成的 JS Waits。）
--wfa  # （在某些 Web 操作后等待 AngularJS 加载完成。）
--pls=PLS  # （设置 Chrome 的 pageLoadStrategy："normal"、"eager" 或 "none"。）
--headless  # （默认无头模式，Linux 默认使用此模式。）
--headless1  # （使用 Chrome 旧版无头模式，速度快但有限制。）
--headless2  # （使用 Chrome 新版无头模式，支持扩展。）
--headed  # （在 Linux 系统上以有头/GUI 模式运行测试，该平台不默认有头。）
--xvfb  # （在 Linux 系统上使用 Xvfb 虚拟显示服务器运行测试。）
--xvfb-metrics=STRING  # （设置 Linux 上 Xvfb 显示尺寸："Width,Height"。）
--locale=LOCALE_CODE  # （设置浏览器的语言区域代码。）
--interval=SECONDS  # （演示及引导教程步骤的自动播放间隔）
--start-page=URL  # （测试开始时浏览器的起始 URL。）
--archive-logs  # （归档已有日志文件，而不是删除。）
--archive-downloads  # （归档旧下载，而不是删除。）
--time-limit=SECONDS  # （安全地让超过时间限制的用例失败。）
--slow  # （减慢自动化操作。比演示模式更快。）
--demo  # （减慢并直观地查看测试操作的执行过程。）
--demo-sleep=SECONDS  # （设置 Slow & 演示模式操作后的等待时间。）
--highlights=NUM  # （演示模式动作的高亮动画次数。）
--message-duration=SECONDS  # （Messenger 提示的显示时长。）
--check-js  # （页面加载后检查 JavaScript 错误。）
--ad-block  # （阻止某些类型的展示广告加载。）
--host-resolver-rules=RULES  # （设置 host-resolver-rules，逗号分隔。）
--block-images  # （在测试期间阻止图片加载。）
--do-not-track  # （告知网站你不希望被追踪。）
--verify-delay=SECONDS  # （MasterQA 验证检查前的延迟。）
--ee | --esc-end  # （允许用户通过 ESC 键结束当前用例。）
--recorder  # （启用 Recorder，将浏览器操作转换为代码。）
--rec-behave  # （与 Recorder 模式相同，但同时生成 behave-gherkin。）
--rec-sleep  # （启用 Recorder 时，同时记录 self.sleep 调用。）
--rec-print  # （启用 Recorder 时，在测试结束后打印输出。）
--disable-cookies  # （在网站上禁用 Cookie，页面可能会出错！）
--disable-js  # （在网站上禁用 JavaScript，页面可能会出错！）
--disable-csp  # （禁用网站的 Content Security Policy。）
--disable-ws  # （在基于 Chromium 的浏览器上禁用 Web Security。）
--enable-ws  # （在基于 Chromium 的浏览器上启用 Web Security。）
--enable-sync  # （在网站上启用 "Chrome Sync"。）
--uc | --undetected  # （使用 undetected-chromedriver 规避机器人检测。）
--uc-cdp-events  # （在 "--undetected" 模式下捕获 CDP 事件。）
--log-cdp  # （"goog:loggingPrefs"，{"performance": "ALL", "browser": "ALL"}）
--remote-debug  # （同步到 Chrome 远程调试器 chrome://inspect/#devices）
--ftrace | --final-trace  # （每个用例之后进入调试模式。不要在 CI 中使用！）
--dashboard  # （启用 SeleniumBase 仪表盘，保存于 dashboard.html）
--dash-title=STRING  # （设置生成的仪表盘的标题。）
--enable-3d-apis  # （启用 WebGL 与 3D API。）
--swiftshader  # （Chrome "--use-gl=angle" / "--use-angle=swiftshader-webgl"）
--incognito  # （启用 Chrome 的无痕模式。）
--guest  # （启用 Chrome 的访客模式。）
--dark  # （启用 Chrome 的深色模式。）
--devtools  # （浏览器打开时同时打开 Chrome 的 DevTools。）
--rs | --reuse-session  # （在所有用例间复用浏览器会话。）
--rcs | --reuse-class-session  # （在同一类的用例之间复用会话。）
--crumbs  # （在复用会话的用例间删除所有 Cookie。）
--disable-beforeunload  # （禁用 Chrome 上的 "beforeunload" 事件。）
--window-position=X,Y  # （设置浏览器的初始窗口位置。）
--window-size=WIDTH,HEIGHT  # （设置浏览器的初始窗口大小。）
--maximize  # （以最大化窗口启动测试。）
--screenshot  # （在每个用例结束时保存截图。）
--no-screenshot  # （除非用例直接请求，否则不保存截图。）
--visual-baseline  # （为视觉/布局测试设置视觉基线。）
--wire  # （使用 selenium-wire 的 webdriver 替换 selenium webdriver。）
--external-pdf  # （设置 Chromium "plugins.always_open_pdf_externally":True。）
--timeout-multiplier=MULTIPLIER  # （将默认超时值乘以此倍率。）
--list-fail-page  # （每个失败用例之后列出失败页面的 URL。）
```

（更多详情，请查看完整的命令行选项列表 **[这里](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/plugins/pytest_plugin.py)**。）

🎛️ 你也可以通过以下命令查看适用于 SeleniumBase 的常用 `pytest` 选项列表：

```zsh
seleniumbase options
```

或者短格式：

```zsh
sbase options
```

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 使用日志的示例测试：</h3>

要查看日志功能，可以运行一个包含故意失败用例的测试套件：

```zsh
pytest test_suite.py
```

🔵 在测试失败期间，最近一次测试运行的日志和截图会被保存到 `latest_logs/` 文件夹。如果指定了 `--archive-logs`（或在 [settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 中将 ARCHIVE_EXISTING_LOGS 设为 True），测试日志还会被归档到 `archived_logs/` 文件夹。否则，日志文件将在下次测试运行开始时被清理（默认行为）。

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 演示模式：</h3>

🔵 如果某个用例运行得太快、你看不清发生了什么，可以通过在命令行加上 `--demo` 让它在 **演示模式** 下运行。该模式会在动作之间稍作停顿、高亮被操作的页面元素，并实时告知正在发生哪些测试断言：

```zsh
pytest my_first_test.py --demo
```

🔵 你可以通过更新 [settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 或在使用演示模式时附加 `--demo-sleep=NUM` 来覆盖默认的等待时间。（注意：如果你不加 `--demo` 而单独使用 `--demo-sleep=NUM`，将不会有任何效果。）

```zsh
pytest my_first_test.py --demo --demo-sleep=1.2
```

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 向用例传递额外数据：</h3>

如果你希望从命令行向用例传入额外数据，可以使用 `--data=STRING`。在用例内部，你可以通过 `self.data` 来访问这些数据。

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 多线程运行测试：</h3>

要让 `pytest` 以多个进程运行，可在命令行加上 `-n=NUM`、`-n NUM` 或 `-nNUM`，其中 `NUM` 是你希望使用的 CPU 数量。

```zsh
pytest -n=8
pytest -n 8
pytest -n8
```

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 如何自动重试失败的用例：</h3>

<p>你可以使用 <code translate="no">pytest --reruns=NUM</code> 来重试失败的用例指定的次数，并通过 <code translate="no">--reruns-delay=SECONDS</code> 设置重试之间等待的秒数。例如：</p>

```zsh
pytest --reruns=1 --reruns-delay=1
```

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 调试用例：</h3>

🔵 在脚本中使用 `breakpoint()` 来辅助你调试问题：

```python
breakpoint()  # 调试模式。n: next, c: continue, s: step, u: up, d: down。
```

🔵 要让一个抛出异常或错误的活动用例暂停（*并在控制台进入 **调试模式** 的同时保持浏览器窗口打开*），可在 `pytest` 选项中加上 **`--pdb`**：

```zsh
pytest test_fail.py --pdb
```

🔵 要让用例在开始时就进入调试模式，可加上 **`--trace`** 作为 `pytest` 选项：

```zsh
pytest test_coffee_cart.py --trace
```

（**`pdb`** 命令：`n`、`c`、`s`、`u`、`d` => `next`、`continue`、`step`、`up`、`down`）。

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 选项组合：</h3>

🎛️ 有时你会希望组合多个命令行选项以达到叠加效果。
例如，多进程选项 `-n8` 可以通过附加以下选项进行自定义：
`--dist=loadscope` 或 `--dist=loadfile`。
更多信息见这里：[pytest-xdist](https://pypi.org/project/pytest-xdist/2.5.0/)：

* `-n8 --dist=loadscope`：测试函数按模块分组，测试方法按类分组。每组作为一个整体分配给可用的 worker。这能保证同组中所有用例都在同一进程中运行，对那些昂贵的模块级或类级 fixture 很有用。按类分组的优先级高于按模块分组。

* `-n8 --dist=loadfile`：用例按其所在文件分组。每组作为一个整体分配给可用的 worker。这能保证同一文件中的所有用例都在同一 worker 中运行。

<details>
<summary> ▶️ <code translate="no">-n8 --dist=loadgroup</code>（<b>点击展开</b>）</summary>
<div>

<ul><li>用例按 <code translate="no">xdist_group</code> 标记进行分组。每组作为一个整体分配给可用的 worker。这能保证带有相同 <code translate="no">xdist_group</code> 名称的所有用例都在同一 worker 中运行。</li></ul>

```python
@pytest.mark.xdist_group(name="group1")
def test_1():
    pass

class Test:
    @pytest.mark.xdist_group("group1")
    def test_2():
        pass
```

<blockquote><p>这会让 <code translate="no">test_1</code> 和 <code translate="no">Test::test_2</code> 在同一个 worker 中运行。没有 <code translate="no">xdist_group</code> 标记的用例则按正常方式分配。</p></blockquote>

</div>
</details>

🎛️ 你也可能希望同时组合多个选项。例如：

```zsh
pytest --headless -n8 --dashboard --html=report.html -v --rs --crumbs
```

上面这条命令不仅以并行进程运行测试，还会让同一进程中的用例共享同一个浏览器会话，以无头模式运行测试，按行显示每个用例的完整名称，创建测试结果的实时仪表盘，并在所有用例完成后生成完整报告。

--------

🎛️ 为了获得额外的速度，可以使用 `chrome-headless-shell` 运行测试：

首先，如果还没有 `chrome-headless-shell`，先获取它：

```zsh
sbase get chs
```

然后使用 `--chs` / `chs=True` 运行脚本：

```zsh
pytest --chs -n8 --dashboard --html=report.html -v --rs
```

这能让你的测试以无头模式飞速运行。

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> SeleniumBase 仪表盘：</h3>

🔵 pytest 的 `--dashboard` 选项会生成一个 SeleniumBase 仪表盘，位于 `dashboard.html`，并在用例运行并产生结果时自动更新。例如：

```zsh
pytest --dashboard --rs --headless
```

<img src="https://seleniumbase.github.io/cdn/img/dashboard_1.png" alt="SeleniumBase 仪表盘" title="SeleniumBase 仪表盘" width="360" />

🔵 此外，你还可以在自选端口上托管自己的 SeleniumBase 仪表盘服务器。下面是一个使用 Python 3 `http.server` 的示例：

```zsh
python -m http.server 1948
```

🔵 现在你可以访问 `http://localhost:1948/dashboard.html`，以 Web 应用形式查看仪表盘。这需要两个不同的终端窗口：一个用于运行服务器，另一个用于运行测试，且二者应在同一目录下运行。（按 <kbd>Ctrl+C</kbd> 停止 http 服务器。）

🔵 下面是 SeleniumBase 仪表盘大致样子的完整示例：

```zsh
pytest test_suite.py --dashboard --rs --headless
```

<img src="https://seleniumbase.github.io/cdn/img/dashboard_2.png" alt="SeleniumBase 仪表盘" title="SeleniumBase 仪表盘" width="480" />

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> Pytest 报告：</h3>

🔵 使用 `--html=report.html` 会在测试套件完成后生成一份精美的报告，文件名即为指定的名称。

```zsh
pytest test_suite.py --html=report.html
```

<img src="https://seleniumbase.github.io/cdn/img/html_report.png" alt="Pytest 报告示例" title="Pytest 报告示例" width="520" />

🔵 当将 pytest html 报告与 SeleniumBase 仪表盘结合使用时，仪表盘的饼图会被加入到 html 报告中。此外，如果你将 html 报告 URL 设为与仪表盘 URL 相同（例如 `--dashboard --html=dashboard.html`），那么在所有用例完成后，仪表盘将变成一个高级的 html 报告。

🔵 下面是一个升级版 html 报告的示例：

```zsh
pytest test_suite.py --dashboard --html=report.html
```

<img src="https://seleniumbase.github.io/cdn/img/dash_report.jpg" alt="仪表盘 Pytest HTML 报告" title="仪表盘 Pytest HTML 报告" width="520" />

如果你在 [Jenkins](https://www.jenkins.io/) 中查看 pytest html 报告，可能需要 [配置 Jenkins 设置](https://stackoverflow.com/a/46197356/7058266) 才能正确渲染 html。这是由于 [Jenkins CSP 改动](https://www.jenkins.io/doc/book/system-administration/security/configuring-content-security-policy/) 所致。

你也可以使用 `--junit-xml=report.xml` 来生成 xml 报告。Jenkins 可以使用该文件为你的用例展示更好的报告。

```zsh
pytest test_suite.py --junit-xml=report.xml
```

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> Nosetest 报告：</h3>

`--report` 选项会在测试套件完成后给你一份精美的报告。

```zsh
nosetests test_suite.py --report
```

<img src="https://seleniumbase.github.io/cdn/img/nose_report.png" alt="Nosetest 报告示例" title="Nosetest 报告示例" width="320" />

（注意：你可以加上 `--show_report` 在测试套件完成后立即显示 Nosetest 报告。仅在本地运行测试时使用 `--show_report`，因为它会暂停测试运行。）

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 语言区域代码</h3>

你可以指定一个语言区域代码，以在受支持的网站上自定义网页内容。在 SeleniumBase 中，可以通过下面的命令行方式更改浏览器的区域：

```zsh
pytest --locale=CODE  # 例如：--locale=ru
```

访问 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/locale_codes.md"><b>🗾 Locales</b></a> 查看完整的代码列表。

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 更改默认驱动版本：</h3>

🔵 默认情况下，SeleniumBase 会确保在 Chromium 测试中驱动主版本号与浏览器主版本号匹配。（例如，若已安装 Chrome `117.X` 且你拥有 chromedriver `117.X`，则不会发生任何变化；但如果你只有 chromedriver `116.X`，SeleniumBase 会下载 chromedriver `117.X` 以匹配浏览器版本。）

🎛️ 要更改这一默认行为，你可以使用：

```zsh
pytest --driver-version=VER
```

`--driver-version=VER` 中的 `VER` 可以是：
* 主驱动版本号。例如 `117`（milestone）。
* 精确的驱动版本号。例如 `117.0.5938.92`。
* `"browser"`（与浏览器版本精确匹配）
* `"keep"`（继续使用你已有的驱动）
* `"latest"` / `"stable"`（最新稳定版本）
* `"previous"` / `"latest-1"`（最新版减一）
* `"beta"`（最新 beta 版本）
* `"dev"`（最新 dev 版本）
* `"canary"`（最新 canary 版本）
* `"mlatest"`（该 milestone 的最新版本）

请注意，不同选项可能得到相同的结果。（例如，如果你拥有某个 milestone 下浏览器的最新版本，那么在该 milestone 的最新驱动版本与浏览器版本一致时，`"browser"` 与 `"mlatest"` 应当返回相同的驱动。）

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 设置二进制位置：</h3>

🔵 默认情况下，SeleniumBase 会使用 System PATH 上检测到的浏览器二进制。

🎛️ 要更改这一默认行为，你可以使用：

```zsh
pytest --binary-location=PATH
```

`--binary-location=PATH` / `--bl=PATH` 中的 `PATH` 可以是：
* 浏览器二进制的相对或精确路径。
* `"cft"`，`Chrome for Testing` 的特殊选项。
* `"chs"`，`Chrome-Headless-Shell` 的特殊选项。

在使用 `"cft"` / `"chs"` 选项之前，请先调用 `sbase get cft` / `sbase get chs`，将指定的二进制下载到 `seleniumbase/drivers` 文件夹。默认版本为 https://googlechromelabs.github.io/chrome-for-testing/ 上的最新稳定版。你可以通过将参数作为入参来更改它（例如：`sbase get cft 131`、`sbase get chs 132` 等）。

在 `SB()` 与 `Driver()` 格式中，二进制位置通过 `binary_location` 参数设置。

--------

🎛️ 使用特殊的 `Chromium` 二进制：

```zsh
sbase get chromium
```

然后使用 `--use-chromium` / `use_chromium=True` 运行脚本：

```zsh
pytest --use-chromium -n8 --dashboard --html=report.html -v --rs --headless
```

--------

🎛️ 使用特殊的 `Chrome for Testing` 二进制：

```zsh
sbase get cft
```

然后使用 `--cft` / `cft=True` 运行脚本：

```zsh
pytest --cft -n8 --dashboard --html=report.html -v --rs --headless
```

--------

（注意：`--chs` / `chs=True` 用于激活 `Chrome-Headless-Shell`）

`Chrome-Headless-Shell` 是 Chrome 中速度最快的版本，专为无头自动化设计。（此模式与 UC 模式不兼容！）

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 自定义默认设置：</h3>

🎛️ 覆盖 [seleniumbase/config/settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 的一种简单方式是使用自定义设置文件。
下面是要附加到测试中的命令行选项：（参见 [examples/custom_settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/custom_settings.py)）

```zsh
pytest --settings-file=custom_settings.py
```

（设置项包括默认超时值、双因素认证密钥、数据库凭据、S3 凭据，以及测试使用的其它重要设置。）

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 在远程 Selenium Grid 上运行测试：</h3>

🌐 SeleniumBase 让你能够在远程 Selenium Grid 上运行测试，例如 [BrowserStack](https://www.browserstack.com/automate#) 的 Selenium Grid、[Sauce Labs](https://saucelabs.com/products/platform-configurator) 的 Selenium Grid、其它 Grid，甚至你自己的 Grid：

🌐 关于在远程运行 Selenium 时设置浏览器 desired capabilities，请参阅此处的 ReadMe：https://github.com/seleniumbase/SeleniumBase/tree/master/examples/capabilities

下面是连接到 BrowserStack Selenium Grid 服务器以运行测试的方式：

```zsh
pytest test_demo_site.py --server=USERNAME:KEY@hub.browserstack.com --port=80
```

下面是连接到 Sauce Labs Selenium Grid 服务器以运行测试的方式：

```zsh
pytest test_demo_site.py --server=USERNAME:KEY@ondemand.us-east-1.saucelabs.com --port=443 --protocol=https
```

🌐 你也可以创建你自己的 Selenium Grid 来分发测试。（[详情请看这份 ReadMe](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/utilities/selenium_grid/ReadMe.md)）

🌐 要使用 `https` 协议的服务器，请加上 `--protocol=https`：（*当端口为 443 时此设置已自动启用。*）

```zsh
pytest test_demo_site.py --protocol=https --server=IP_ADDRESS --port=PORT
```

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 使用代理服务器：</h3>

🌐 如果你希望为浏览器测试（Chromium 或 Firefox）使用代理服务器，可以在命令行加上 `--proxy=IP_ADDRESS:PORT`。

```zsh
pytest proxy_test.py --proxy=IP_ADDRESS:PORT
```

🌐 如果你要使用的代理服务器需要身份验证，可以这样做（仅 Chromium）：

```zsh
pytest proxy_test.py --proxy=USERNAME:PASSWORD@IP_ADDRESS:PORT
```

🌐 SeleniumBase 还支持 SOCKS4 与 SOCKS5 代理：

```zsh
pytest proxy_test.py --proxy="socks4://IP_ADDRESS:PORT"

pytest proxy_test.py --proxy="socks5://IP_ADDRESS:PORT"
```

为方便使用，你可以将常用代理添加到 [proxy_list.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/proxy_list.py) 的 PROXY_LIST 中，然后通过 `--proxy=KEY_FROM_PROXY_LIST` 使用该 key 对应的 IP_ADDRESS:PORT。

```zsh
pytest proxy_test.py --proxy=proxy1
```

--------

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 修改 User-Agent：</h3>

🔤 如果你希望修改浏览器测试的 User-Agent（仅 Chrome 与 Firefox），可以在命令行加上 `--agent="USER-AGENT-STRING"`。

```zsh
pytest user_agent_test.py --agent="Mozilla/5.0 (Nintendo 3DS; U; ; en) Version/1.7412.EU"
```

<h3><img src="https://seleniumbase.github.io/img/green_logo.png" title="SeleniumBase" width="32" /> 移动设备测试：</h3>

📱 使用 `--mobile` 可快速通过 Chrome 的移动设备模拟器运行测试，使用默认的设备指标值（CSS 宽度、CSS 高度、像素比）和默认的 User Agent。要配置移动设备指标，使用 `--metrics="CSS_Width,CSS_Height,Pixel_Ratio"` 设置这些值。你也可以通过 `--agent="USER-AGENT-STRING"` 设置 User Agent（如未指定将使用默认值）。要查找真实的设备指标值，[请参阅这份 GitHub Gist](https://gist.github.com/sidferreira/3f5fad525e99b395d8bd882ee0fd9d00)。要查看可用的 User Agent 字符串列表，[请访问此页面](https://developers.whatismybrowser.com/useragents/explore/)。

```zsh
# 使用 Chrome 的移动设备模拟器运行测试（默认设置）
pytest test_swag_labs.py --mobile

# 运行移动端测试，并指定 CSS 宽度、CSS 高度和像素比
pytest test_swag_labs.py --mobile --metrics="412,732,3"

# 运行移动端测试，并指定 User Agent
pytest test_swag_labs.py --mobile --agent="Mozilla/5.0 (Linux; Android 9; Pixel 3 XL)"
```

--------

<a id="sb_options"></a>
<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 02. <code>SB()</code> 方法选项</h2>

```python
test=None  # 测试模式：输出、日志、出现失败时继续，除非设置了 "rtf"。
rtf=None  # "raise_test_failure" 的快捷方式 / 别名。
raise_test_failure=None  # 在 "test" 模式下，首次失败时抛出异常。
browser=None  # 从 "chrome"、"edge"、"firefox" 或 "safari" 中选择。
headless=None  # 为 Chromium 与 Firefox 使用默认的无头模式。
headless1=None  # 使用 Chromium 旧版无头模式。（速度快，但有限制）
headless2=None  # 使用 Chromium 新版无头模式。（功能更多）
locale_code=None  # 设置浏览器的语言区域代码。
protocol=None  # Selenium Grid 协议："http" 或 "https"。
servername=None  # 用于测试的 Selenium Grid 服务器/IP。
port=None  # 测试服务器使用的 Selenium Grid 端口。
proxy=None  # 使用代理。格式："SERVER:PORT" 或 "USER:PASS@SERVER:PORT"。
proxy_bypass_list=None  # 使用列出的域名时跳过代理。
proxy_pac_url=None  # 使用 PAC 文件。（格式：URL 或 USERNAME:PASSWORD@URL）
multi_proxy=None  # 多线程时允许使用多个带身份验证的代理。
agent=None  # 修改浏览器的 User-Agent 字符串。
cap_file=None  # 用于 Selenium Grid 的 desired capabilities。
cap_string=None  # 用于 Selenium Grid 的 desired capabilities。
recorder_ext=None  # 启用 SeleniumBase Recorder Chromium 扩展。
disable_cookies=None  # 在网站上禁用 Cookie。（页面可能会出错！）
disable_js=None  # 在网站上禁用 JavaScript。（页面可能会出错！）
disable_csp=None  # 禁用网站的 Content Security Policy。
enable_ws=None  # 在基于 Chromium 的浏览器上启用 Web Security。
enable_sync=None  # 在网站上启用 "Chrome Sync"。
use_auto_ext=None  # 使用 Chrome 的自动化扩展。
undetectable=None  # 使用 undetected-chromedriver 规避机器人检测。
uc_cdp_events=None  # 在 undetected-chromedriver 模式下捕获 CDP 事件。
uc_subprocess=None  # 以子进程方式使用 undetected-chromedriver。
log_cdp_events=None  # 捕获 {"performance": "ALL", "browser": "ALL"}
incognito=None  # 启用 Chromium 的无痕模式。
guest_mode=None  # 启用 Chromium 的访客模式。
dark_mode=None  # 启用 Chromium 的深色模式。
devtools=None  # 浏览器打开时同时打开 Chromium 的 DevTools。
remote_debug=None  # 在 "http://localhost:9222" 启用 Chrome 调试器。
enable_3d_apis=None  # 启用 WebGL 与 3D API。
swiftshader=None  # Chrome：--use-gl=angle / --use-angle=swiftshader-webgl
ad_block_on=None  # 阻止某些类型的展示广告加载。
host_resolver_rules=None  # 设置 host-resolver-rules，逗号分隔。
block_images=None  # 在测试期间阻止图片加载。
do_not_track=None  # 告知网站你不希望被追踪。
chromium_arg=None  # "ARG=N,ARG2"（设置 Chromium 参数，"," 分隔）
firefox_arg=None  # "ARG=N,ARG2"（设置 Firefox 参数，逗号分隔）
firefox_pref=None  # SET（设置 Firefox PREFERENCE:VALUE，"," 分隔）
user_data_dir=None  # 设置要使用的 Chrome 用户数据目录。
extension_zip=None  # 加载 Chrome 扩展 .zip|.crx，逗号分隔。
extension_dir=None  # 加载 Chrome 扩展目录，逗号分隔。
disable_features=None  # "F1,F2"（禁用 Chrome 功能，"," 分隔）
binary_location=None  # 设置要使用的 Chromium 浏览器二进制路径。
driver_version=None  # 设置要使用的 chromedriver 或 uc_driver 版本。
skip_js_waits=None  # 跳过 JS Waits（readyState=="complete" 与 Angular）。
wait_for_angularjs=None  # 在某些操作后等待 AngularJS 加载完成。
use_wire=None  # 使用 selenium-wire 的 webdriver 替代 selenium webdriver。
external_pdf=None  # 设置 Chrome "plugins.always_open_pdf_externally":True。
window_position=None  # 设置浏览器的初始窗口位置："X,Y"
window_size=None  # 设置浏览器的初始窗口大小："Width,Height"
is_mobile=None  # 在运行测试时使用移动设备模拟器。
mobile=None  # "is_mobile" 的快捷方式 / 别名。
device_metrics=None  # 设置移动端指标："CSSWidth,CSSHeight,PixelRatio"
xvfb=None  # 在 Linux 系统上使用 Xvfb 虚拟显示服务器运行测试。
xvfb_metrics=None  # 设置 Linux 上 Xvfb 显示尺寸："Width,Height"。
start_page=None  # 测试开始时浏览器的起始 URL。
rec_print=None  # 启用 Recorder 时，在测试结束后打印输出。
rec_behave=None  # 类似 Recorder 模式，但同时生成 behave-gherkin。
record_sleep=None  # 启用 Recorder 时，同时记录 self.sleep 调用。
data=None  # 额外测试数据，用例中通过 "self.data" 访问。
var1=None  # 额外测试数据，用例中通过 "self.var1" 访问。
var2=None  # 额外测试数据，用例中通过 "self.var2" 访问。
var3=None  # 额外测试数据，用例中通过 "self.var3" 访问。
variables=None  # DICT（额外测试数据，用例中通过 "self.variables" 访问）
account=None  # 设置账户，用例中通过 "self.account" 访问。
environment=None  # 设置测试环境，用例中通过 "self.env" 访问。
headed=None  # 在 Linux 上以有头/GUI 模式运行测试，该平台不默认有头。
maximize=None  # 以最大化窗口启动测试。
disable_ws=None  # "enable_ws" 的反向选项。（None 与 False 含义不同）
disable_beforeunload=None  # 禁用 Chromium 上的 "beforeunload" 事件。
settings_file=None  # 用于覆盖 SeleniumBase 默认设置的文件。
position=None  # "window_position" 的快捷方式 / 别名。
size=None  # "window_size" 的快捷方式 / 别名。
uc=None  # "undetectable" 的快捷方式 / 别名。
undetected=None  # "undetectable" 的快捷方式 / 别名。
uc_cdp=None  # "uc_cdp_events" 的快捷方式 / 别名。
uc_sub=None  # "uc_subprocess" 的快捷方式 / 别名。
locale=None  # "locale_code" 的快捷方式 / 别名。
log_cdp=None  # "log_cdp_events" 的快捷方式 / 别名。
ad_block=None  # "ad_block_on" 的快捷方式 / 别名。
server=None  # "servername" 的快捷方式 / 别名。
guest=None  # "guest_mode" 的快捷方式 / 别名。
wire=None  # "use_wire" 的快捷方式 / 别名。
pls=None  # "page_load_strategy" 的快捷方式 / 别名。
sjw=None  # "skip_js_waits" 的快捷方式 / 别名。
wfa=None  # "wait_for_angularjs" 的快捷方式 / 别名。
cft=None  # 使用 "Chrome for Testing"
chs=None  # 使用 "Chrome-Headless-Shell"
use_chromium=None  # 使用基础版 "Chromium"
save_screenshot=None  # 在每个用例结束时保存截图。
no_screenshot=None  # 除非用例直接请求，否则不保存截图。
page_load_strategy=None  # 设置 Chrome PLS 为 "normal"、"eager" 或 "none"。
timeout_multiplier=None  # 将默认超时值乘以此倍率。
js_checking_on=None  # 页面加载后检查 JavaScript 错误。
slow=None  # 减慢自动化操作。比演示模式更快。
demo=None  # 减慢并直观地查看测试操作的执行过程。
demo_sleep=None  # SECONDS（设置 Slow & 演示模式操作后的等待时间。）
message_duration=None  # SECONDS（Messenger 提示的显示时长。）
highlights=None  # 演示模式动作的高亮动画次数。
interval=None  # SECONDS（SB Slides 与引导教程步骤的自动播放间隔。）
time_limit=None  # SECONDS（安全地让超过时间限制的用例失败。）
```

示例：[SeleniumBase/examples/raw_robot.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_robot.py)

--------

<a id="driver_options"></a>
<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 03. <code>Driver()</code> 方法选项</h2>

```python
browser=None  # 从 "chrome"、"edge"、"firefox" 或 "safari" 中选择。
headless=None  # 为 Chromium 与 Firefox 使用默认的无头模式。
headless1=None  # 使用 Chromium 旧版无头模式。（速度快，但有限制）
headless2=None  # 使用 Chromium 新版无头模式。（功能更多）
headed=None  # 在 Linux 上以有头/GUI 模式运行测试，该平台不默认有头。
locale_code=None  # 设置浏览器的语言区域代码。
protocol=None  # Selenium Grid 协议："http" 或 "https"。
servername=None  # 用于测试的 Selenium Grid 服务器/IP。
port=None  # 测试服务器使用的 Selenium Grid 端口。
proxy=None  # 使用代理。格式："SERVER:PORT" 或 "USER:PASS@SERVER:PORT"。
proxy_bypass_list=None  # 使用列出的域名时跳过代理。
proxy_pac_url=None  # 使用 PAC 文件。（格式：URL 或 USERNAME:PASSWORD@URL）
multi_proxy=None  # 多线程时允许使用多个带身份验证的代理。
agent=None  # 修改浏览器的 User-Agent 字符串。
cap_file=None  # 用于 Selenium Grid 的 desired capabilities。
cap_string=None  # 用于 Selenium Grid 的 desired capabilities。
recorder_ext=None  # 启用 SeleniumBase Recorder Chromium 扩展。
disable_cookies=None  # 在网站上禁用 Cookie。（页面可能会出错！）
disable_js=None  # 在网站上禁用 JavaScript。（页面可能会出错！）
disable_csp=None  # 禁用网站的 Content Security Policy。
enable_ws=None  # 在基于 Chromium 的浏览器上启用 Web Security。
disable_ws=None  # "enable_ws" 的反向选项。（None 与 False 含义不同）
enable_sync=None  # 在网站上启用 "Chrome Sync"。
use_auto_ext=None  # 使用 Chrome 的自动化扩展。
undetectable=None  # 使用 undetected-chromedriver 规避机器人检测。
uc_cdp_events=None  # 在 undetected-chromedriver 模式下捕获 CDP 事件。
uc_subprocess=None  # 以子进程方式使用 undetected-chromedriver。
log_cdp_events=None  # 捕获 {"performance": "ALL", "browser": "ALL"}
no_sandbox=None  # （已弃用）—— 现在始终使用 "--no-sandbox"。
disable_gpu=None  # （已弃用）—— 除非设置了 "swiftshader"，否则 GPU 已被禁用。
incognito=None  # 启用 Chromium 的无痕模式。
guest_mode=None  # 启用 Chromium 的访客模式。
dark_mode=None  # 启用 Chromium 的深色模式。
devtools=None  # 浏览器打开时同时打开 Chromium 的 DevTools。
remote_debug=None  # 在 "http://localhost:9222" 启用 Chrome 调试器。
enable_3d_apis=None  # 启用 WebGL 与 3D API。
swiftshader=None  # Chrome：--use-gl=angle / --use-angle=swiftshader-webgl
ad_block_on=None  # 阻止某些类型的展示广告加载。
host_resolver_rules=None  # 设置 host-resolver-rules，逗号分隔。
block_images=None  # 在测试期间阻止图片加载。
do_not_track=None  # 告知网站你不希望被追踪。
chromium_arg=None  # "ARG=N,ARG2"（设置 Chromium 参数，"," 分隔）
firefox_arg=None  # "ARG=N,ARG2"（设置 Firefox 参数，逗号分隔）
firefox_pref=None  # SET（设置 Firefox PREFERENCE:VALUE，"," 分隔）
user_data_dir=None  # 设置要使用的 Chrome 用户数据目录。
extension_zip=None  # 加载 Chrome 扩展 .zip|.crx，逗号分隔。
extension_dir=None  # 加载 Chrome 扩展目录，逗号分隔。
disable_features=None  # "F1,F2"（禁用 Chrome 功能，"," 分隔）
binary_location=None  # 设置要使用的 Chromium 浏览器二进制路径。
driver_version=None  # 设置要使用的 chromedriver 或 uc_driver 版本。
page_load_strategy=None  # 设置 Chrome PLS 为 "normal"、"eager" 或 "none"。
use_wire=None  # 使用 selenium-wire 的 webdriver 替代 selenium webdriver。
external_pdf=None  # 设置 Chrome "plugins.always_open_pdf_externally":True。
window_position=None  # 设置浏览器的初始窗口位置："X,Y"
window_size=None  # 设置浏览器的初始窗口大小："Width,Height"
is_mobile=None  # 在运行测试时使用移动设备模拟器。
mobile=None  # "is_mobile" 的快捷方式 / 别名。
d_width=None  # 设置设备宽度
d_height=None  # 设置设备高度
d_p_r=None  # 设置设备像素比
position=None  # "window_position" 的快捷方式 / 别名。
size=None  # "window_size" 的快捷方式 / 别名。
uc=None  # "undetectable" 的快捷方式 / 别名。
undetected=None  # "undetectable" 的快捷方式 / 别名。
uc_cdp=None  # "uc_cdp_events" 的快捷方式 / 别名。
uc_sub=None  # "uc_subprocess" 的快捷方式 / 别名。
locale=None  # "locale_code" 的快捷方式 / 别名。
log_cdp=None  # "log_cdp_events" 的快捷方式 / 别名。
ad_block=None  # "ad_block_on" 的快捷方式 / 别名。
server=None  # "servername" 的快捷方式 / 别名。
guest=None  # "guest_mode" 的快捷方式 / 别名。
wire=None  # "use_wire" 的快捷方式 / 别名。
pls=None  # "page_load_strategy" 的快捷方式 / 别名。
use_chromium=None  # 使用基础版 "Chromium"
cft=None  # 使用 "Chrome for Testing"
chs=None  # 使用 "Chrome-Headless-Shell"
```

示例：[SeleniumBase/examples/raw_driver_manager.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_driver_manager.py)

--------

<a id="sb_cdp_chrome_options"></a>
<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 04. <code>sb_cdp.Chrome()</code> 方法选项</h2>

```python
url: Optional[str] = None
user_data_dir: Optional[PathLike] = None
headless: Optional[bool] = False
incognito: Optional[bool] = False
guest: Optional[bool] = False
browser_executable_path: Optional[PathLike] = None
browser_args: Optional[List[str]] = None
xvfb_metrics: Optional[List[str]] = None  # Linux 上 "Width,Height"
ad_block: Optional[bool] = False
sandbox: Optional[bool] = True
lang: Optional[str] = None  # 设置语言区域代码
host: Optional[str] = None  # Chrome remote-debugging-host
port: Optional[int] = None  # Chrome remote-debugging-port
xvfb: Optional[int] = None  # 在 Linux 上使用特殊的虚拟显示
headed: Optional[bool] = None  # 在 Linux 上覆盖默认的 Xvfb 模式
expert: Optional[bool] = None  # 打开关闭的 Shadow-root 元素
agent: Optional[str] = None  # 设置 user-agent 字符串
proxy: Optional[str] = None  # "host:port" 或 "user:pass@host:port"
tzone: Optional[str] = None  # 例如 "America/New_York"、"Asia/Kolkata"
geoloc: Optional[list | tuple] = None  # 例如 (48.87645, 2.26340)
extension_dir: Optional[str] = None  # Chrome 扩展目录
platform: Optional[str] = None  # 设置 Platform。例如："MacIntel"
```

示例：[SeleniumBase/examples/cdp_mode/raw_geolocation.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_geolocation.py)

--------

<a id="activate_cdp_mode_options"></a>
<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 05. <code>activate_cdp_mode()</code> 方法选项</h2>

```python
url: Optional[str] = None  # 要导航到的 URL
lang: Optional[str] = None  # 设置语言区域代码
agent: Optional[str] = None  # 设置 user-agent 字符串
tzone: Optional[str] = None  # 例如 "America/New_York"、"Asia/Kolkata"
geoloc: Optional[list | tuple] = None  # 例如 (48.87645, 2.26340)
platform: Optional[str] = None  # 设置 Platform。例如："MacIntel"
```

示例：[SeleniumBase/examples/cdp_mode/raw_geolocation_sb.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_geolocation_sb.py)

请注意，如果 CDP 模式已经激活，上述选项也可以在调用 `sb.cdp.open()` 时使用。（此时 `url` 参数是必需的。）

--------

[<img src="https://seleniumbase.github.io/cdn/img/fancy_logo_14.png" title="SeleniumBase" width="290">](https://github.com/seleniumbase/SeleniumBase)
