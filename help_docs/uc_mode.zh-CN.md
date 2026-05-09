<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> UC Mode（UC 模式） 👤</h2>

👤 <b translate="no">SeleniumBase</b> <b translate="no">UC Mode</b>（Undetected-Chromedriver 模式）能让机器人表现得像真人一样，从而规避反爬服务的检测——这些服务往往会试图屏蔽机器人，或在各类网站上触发 CAPTCHA 验证码。

> ### （UC 模式的进阶版本，请参见 **[CDP Mode 🐙](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md)**）

---

<!-- YouTube View --><a href="https://www.youtube.com/watch?v=5dMFI3e85ig"><img src="http://img.youtube.com/vi/5dMFI3e85ig/0.jpg" title="SeleniumBase on YouTube" width="320" /></a>
<p>(<b><a href="https://www.youtube.com/watch?v=5dMFI3e85ig">在 YouTube 上观看第 1 个 UC 模式教程！▶️</a></b>)</p>

----

<!-- YouTube View --><a href="https://www.youtube.com/watch?v=2pTpBtaE7SQ"><img src="http://img.youtube.com/vi/2pTpBtaE7SQ/0.jpg" title="SeleniumBase on YouTube" width="320" /></a>
<p>(<b><a href="https://www.youtube.com/watch?v=2pTpBtaE7SQ">在 YouTube 上观看第 2 个 UC 模式教程！▶️</a></b>)</p>

----

<!-- YouTube View --><a href="https://www.youtube.com/watch?v=-EpZlhGWo9k"><img src="http://img.youtube.com/vi/-EpZlhGWo9k/0.jpg" title="SeleniumBase on YouTube" width="320" /></a>
<p>(<b><a href="https://www.youtube.com/watch?v=-EpZlhGWo9k">在 YouTube 上观看第 3 个 UC 模式教程！▶️</a></b>)</p>

----

<!-- YouTube View --><a href="https://www.youtube.com/watch?v=Mr90iQmNsKM"><img src="http://img.youtube.com/vi/Mr90iQmNsKM/0.jpg" title="SeleniumBase on YouTube" width="320" /></a>
<p>(<b><a href="https://www.youtube.com/watch?v=Mr90iQmNsKM">在 YouTube 上观看第 4 个 UC 模式教程！▶️</a></b>)</p>

----

👤 <b translate="no">UC Mode</b> 基于 [undetected-chromedriver](https://github.com/ultrafunkamsterdam/undetected-chromedriver) 实现。<span translate="no">UC Mode</span> 包含多项更新、修复与改进，例如提供专门用于绕过 CAPTCHA 的 <code>uc_*()</code> 方法。

👤 下面是一个使用 <b><code translate="no">Driver</code></b> 管理器的简单示例：

```python
from seleniumbase import Driver

driver = Driver(uc=True)
url = "https://gitlab.com/users/sign_in"
driver.uc_open_with_reconnect(url, 4)
driver.uc_gui_click_captcha()
driver.quit()
```

<img src="https://seleniumbase.github.io/other/gitlab_bypass.png" title="SeleniumBase" width="370">

👤 下面是一个使用 <b><code translate="no">SB</code></b> 管理器的示例（相比 <b><code translate="no">Driver</code></b> 形式，<b><code translate="no">SB</code></b> 提供了更多方法和功能）：

```python
from seleniumbase import SB

with SB(uc=True) as sb:
    url = "https://gitlab.com/users/sign_in"
    sb.uc_open_with_reconnect(url, 4)
    sb.uc_gui_click_captcha()
```

（注意：如果在无头的 Linux 机器上运行 UC 模式脚本，则必须使用 <b><code translate="no">SB</code></b> 管理器而非 <b><code translate="no">Driver</code></b> 管理器，因为 <b><code translate="no">SB</code></b> 管理器内置了一个特殊的虚拟显示器，能够支持 <b><code translate="no">PyAutoGUI</code></b> 操作。）

👤 下面是一个更长的示例：（注意，当检测到 CAPTCHA 时，<code translate="no">sb.uc_gui_click_captcha()</code> 会通过 <b><code translate="no">PyAutoGUI</code></b> 执行特殊点击。）

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    url = "https://gitlab.com/users/sign_in"
    sb.uc_open_with_reconnect(url, 4)
    sb.uc_gui_click_captcha()
    sb.assert_text("Username", '[for="user_login"]', timeout=3)
    sb.assert_element('label[for="user_login"]')
    sb.highlight('button:contains("Sign in")')
    sb.highlight('h1:contains("GitLab")')
    sb.post_message("SeleniumBase wasn't detected", duration=4)
```

👤 下面是一个 <b>需要勾选复选框</b>的示例（即使是真人也需要勾选）：<br />（常见于受 CAPTCHA 保护的表单。）

<img src="https://seleniumbase.github.io/other/cf_turnstile.png" title="SeleniumBase" width="260">

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    url = "https://seleniumbase.io/apps/turnstile"
    sb.uc_open_with_reconnect(url, reconnect_time=2)
    sb.uc_gui_handle_captcha()
    sb.assert_element("img#captcha-success", timeout=3)
    sb.set_messenger_theme(location="top_left")
    sb.post_message("SeleniumBase wasn't detected", duration=3)
```

<img src="https://seleniumbase.github.io/other/turnstile_click.jpg" title="SeleniumBase" width="440">

如果在 Linux 服务器上运行，`uc_gui_handle_captcha()` 可能不够用。此时改用 `uc_gui_click_captcha()` 会更具隐蔽性。注意，这些方法会在 CF Turnstile 与 Google reCAPTCHA 之间自动识别。

有时你需要在 <code translate="no">uc=True</code> 之外再加上 <code translate="no">incognito=True</code>，以最大化反检测能力。（某些网站如果不这样做就能识别出你。）

👤 下面是一个 <b>提交表单后才出现 CAPTCHA</b> 的示例：

```python
from seleniumbase import SB

with SB(uc=True, test=True, incognito=True, locale="en") as sb:
    url = "https://ahrefs.com/website-authority-checker"
    input_field = 'input[placeholder="Enter domain"]'
    submit_button = 'span:contains("Check Authority")'
    sb.uc_open_with_reconnect(url)  # 机器人检测在后面才出现
    sb.type(input_field, "github.com/seleniumbase/SeleniumBase")
    sb.uc_click(submit_button, reconnect_time=3.25)
    sb.uc_gui_click_captcha()
    sb.wait_for_text_not_visible("Checking", timeout=15)
    sb.click_if_visible('button[data-cky-tag="close-button"]')
    sb.highlight('p:contains("github.com/seleniumbase/SeleniumBase")')
    sb.highlight('a:contains("Top 100 backlinks")')
    sb.set_messenger_theme(location="bottom_center")
    sb.post_message("SeleniumBase wasn't detected!")
```

<img src="https://seleniumbase.github.io/other/ahrefs_bypass.png" title="SeleniumBase" width="540">

--------

👤 <b>在 Linux 上</b>，使用 `sb.uc_gui_click_captcha()` 来处理 CAPTCHA（Cloudflare Turnstile）：

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    url = "https://www.virtualmanager.com/en/login"
    sb.uc_open_with_reconnect(url, 4)
    print(sb.get_page_title())
    sb.uc_gui_click_captcha()  # 仅在需要时使用
    print(sb.get_page_title())
    sb.assert_element('input[name*="email"]')
    sb.assert_element('input[name*="login"]')
    sb.set_messenger_theme(location="bottom_center")
    sb.post_message("SeleniumBase wasn't detected!")
```

<a href="https://github.com/mdmintz/undetected-testing/actions/runs/9637461606/job/26576722411"><img width="540" alt="uc_gui_click_captcha on Linux" src="https://github.com/seleniumbase/SeleniumBase/assets/6788579/6aceb2a3-2a32-4521-b30a-f79446d2ce28"></a>

第 2 个 <code translate="no">print()</code> 应输出 <code translate="no">Virtual Manager</code>，这表示自动化已成功通过 Turnstile 校验。

（注意：<span translate="no">UC Mode</span> 在无头模式下是可被检测的，因此不要将这两个选项组合使用。在 Linux 上请改用 <code translate="no">xvfb=True</code> / `--xvfb` 启用专用虚拟显示器；当未改动有头/无头设置时，该选项默认是启用的。）

--------

👤 在 <b translate="no">UC Mode</b> 中，<code translate="no">driver.get(url)</code> 已对原版进行了改造：如果在导航至目标网站之前的 <code translate="no">requests.get(url)</code> 调用中检测到反爬服务，则会改用 <code translate="no">driver.uc_open_with_reconnect(url)</code>。如果想在 <b translate="no">UC Mode</b> 下以普通方式打开 URL，请使用 <code translate="no">driver.default_get(url)</code>。

--------

### 👤 下面是一些使用 UC 模式的示例：
* [SeleniumBase/examples/verify_undetected.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/verify_undetected.py)
* [SeleniumBase/examples/raw_turnstile.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_turnstile.py)
* [SeleniumBase/examples/raw_form_turnstile.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_form_turnstile.py)
* [SeleniumBase/examples/raw_uc_mode.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_uc_mode.py)

<img src="https://seleniumbase.github.io/other/cf_bypass.png" title="SeleniumBase" width="260">

--------

👤 下面是一个 <b>需要 <code translate="no">incognito=True</code> 才能绕过检测</b> 的示例：

```python
from seleniumbase import SB

with SB(uc=True, incognito=True, test=True) as sb:
    sb.driver.uc_open_with_reconnect("https://pixelscan.net/", 10)
    sb.sleep(2)
```

<img src="https://seleniumbase.github.io/other/pixelscan.jpg" title="SeleniumBase" width="540">

--------

### 👤 下面是 SeleniumBase UC 模式提供的方法：（**`--uc`** / **`uc=True`**）

```python
driver.uc_open(url)

driver.uc_open_with_tab(url)

driver.uc_open_with_reconnect(url, reconnect_time=None)

driver.uc_open_with_disconnect(url, timeout=None)

driver.reconnect(timeout)

driver.disconnect()

driver.connect()

driver.uc_click(
    selector, by="css selector",
    timeout=settings.SMALL_TIMEOUT, reconnect_time=None)

driver.uc_gui_press_key(key)

driver.uc_gui_press_keys(keys)

driver.uc_gui_write(text)

driver.uc_gui_click_x_y(x, y, timeframe=0.25)

driver.uc_gui_click_captcha(frame="iframe", retry=False, blind=False)
# driver.uc_gui_click_cf(frame="iframe", retry=False, blind=False)
# driver.uc_gui_click_rc(frame="iframe", retry=False, blind=False)

driver.uc_gui_handle_captcha(frame="iframe")
# driver.uc_gui_handle_cf(frame="iframe")
# driver.uc_gui_handle_rc(frame="iframe")
```

（注意，<b><code translate="no">reconnect_time</code></b> 用于指定 driver 与 Chrome 断开多久后再重新连接，以避免被检测。）

👤 由于在 <span translate="no">UC Mode</span> 下，<b><code translate="no">driver.get(url)</code></b> 为了绕过检测会变得更慢，如果想以标准方式加载页面，请改用 <b><code translate="no">driver.default_get(url)</code></b>：

```python
driver.default_get(url)  # 更快，但 Selenium 可能被检测到
```

👤 下面是一些使用上述特殊 <b translate="no">UC Mode</b> 方法的示例：（在 <b><code translate="no">BaseCase</code></b> 形式中使用 <b><code translate="no">self.driver</code></b>；在 <b><code translate="no">SB()</code></b> 形式中使用 <b><code translate="no">sb.driver</code></b>）：

```python
url = "https://gitlab.com/users/sign_in"
driver.uc_open_with_reconnect(url, reconnect_time=3)
driver.uc_open_with_reconnect(url, 3)

driver.reconnect(5)
driver.reconnect(timeout=5)
```

👤 你也可以将 <b><code translate="no">reconnect_time</code></b> / <b><code translate="no">timeout</code></b> 设为 <b><code translate="no">"breakpoint"</code></b>，这是一个有效选项。它允许用户进行手动操作（直到输入 <b><code translate="no">c</code></b> 并按下 <b><code translate="no">ENTER</code></b> 才从断点继续执行）：

```python
url = "https://gitlab.com/users/sign_in"
driver.uc_open_with_reconnect(url, reconnect_time="breakpoint")
driver.uc_open_with_reconnect(url, "breakpoint")

driver.reconnect(timeout="breakpoint")
driver.reconnect("breakpoint")
```

（注意，当特殊的 <b><code translate="no">UC Mode</code></b> 断点处于激活状态时，你无法在浏览器中使用 <b><code translate="no">Selenium</code></b> 命令，同时浏览器也无法检测到 <b><code translate="no">Selenium</code></b>。）

--------

👤 <b>在 Linux 上</b>，使用 <code translate="no">xvfb=True</code> / `--xvfb` 启用一个特殊的虚拟显示器。这样就能在没有图形界面（GUI）的环境中运行常规浏览器。这一点非常重要，原因有两个：第一，<span translate="no">UC Mode</span> 在无头模式下可被检测；第二，<code translate="no">pyautogui</code> 在无头模式下无法工作。（注意，<code translate="no">uc_gui_click_captcha()</code> 等部分方法依赖 <code translate="no">pyautogui</code> 来执行特殊操作。）

--------

👤 <code translate="no">uc_gui_click_captcha()</code> 在尝试点击之前会自动识别 CAPTCHA 类型。它是一个适用于 CF Turnstile 与 Google reCAPTCHA 的通用方法，会按需调用 <code translate="no">uc_gui_click_cf()</code> 与 <code translate="no">uc_gui_click_rc()</code> 中的代码。

👤 <code translate="no">uc_gui_click_cf(frame="iframe", retry=False, blind=False)</code> 有三个参数（均为可选）。第一个 <code translate="no">frame</code> 用于指定 <code translate="no">iframe</code> 上方的选择器，以应对 CAPTCHA 不在页面第一个 <code translate="no">iframe</code> 中的情况。（在 Shadow-DOM 的场景下，则指定 Shadow-DOM 上方某个元素的选择器。）第二个 <code translate="no">retry</code> 允许在首次点击失败（页面重新加载后仍存在 CAPTCHA）时重新加载页面并重试点击。第三个参数 <code translate="no">blind</code>（若为 <code translate="no">True</code>），将在首次点击失败后于页面重新加载后，直接在 CAPTCHA 复选框上次的已知坐标处再点击一次，而不会先通过 Selenium 确认页面上是否仍存在 CAPTCHA。

👤 <code translate="no">uc_gui_click_rc(frame="iframe", retry=False, blind=False)</code> 用于 reCAPTCHA。它可能只在前几次有效，之后就不再奏效——这并非因为 Selenium 被检测出来，而是因为 reCAPTCHA 使用了高级 AI 来识别异常活动；与之相比，CF Turnstile 仅采用基础检测。

--------

👤 想确认 <b translate="no">UC Mode</b> 是否能在某个特定网站上工作（在调整时序之前），可以使用以下脚本加载该网站：

```python
from seleniumbase import SB

with SB(uc=True) as sb:
    sb.uc_open_with_reconnect(URL, reconnect_time="breakpoint")
```

（如果你在加载页面并执行手动操作时未被检测到，那么就可以确定：只要把断点替换为时长，并按需添加 <b><code translate="no">sb.uc_click</code></b> 等特殊方法，就能写出可用的脚本。）

--------

👤 <b>多线程 UC 模式：</b>

如果使用 <b><code translate="no">pytest</code></b> 来运行多线程的 <b translate="no">UC Mode</b>（这要求采用其中一种 <b><code translate="no">pytest</code></b> [语法格式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md)），那么你只需在脚本运行时设置线程数即可（<code translate="no">-n NUM</code>）。例如：

```zsh
pytest --uc -n 4
```

（此时 <b><code translate="no">pytest-xdist</code></b> 会自动启动并管理这些线程。）

如果你不想使用 <b><code translate="no">pytest</code></b> 来做多线程，那就需要稍微多做一些工作。这包括使用其它多线程库（如 <b><code translate="no">concurrent.futures</code></b>），并确保对共享资源的进程进行正确的线程加锁。要启用线程加锁，请在 <b>SeleniumBase</b> 文件中加入 <b><code translate="no">sys.argv.append("-n")</code></b>。

下面是一个使用 <b><code translate="no">concurrent.futures</code></b> 启动多个进程的示例脚本：

```python
import sys
from concurrent.futures import ThreadPoolExecutor
from seleniumbase import Driver
sys.argv.append("-n")  # 让 SeleniumBase 在需要时执行线程加锁

def launch_driver(url):
    driver = Driver(uc=True)
    try:
        driver.get(url=url)
        driver.sleep(2)
    finally:
        driver.quit()

urls = ['https://seleniumbase.io/demo_page' for i in range(3)]
with ThreadPoolExecutor(max_workers=len(urls)) as executor:
    for url in urls:
        executor.submit(launch_driver, url)
```

--------

👤 <b>UC Mode 的工作原理是什么？</b>

<b translate="no">UC Mode</b> 主要通过以下 3 件事让机器人看起来像真人：

<ul>
<li>修改 <b><code translate="no">chromedriver</code></b>，重命名 <b translate="no">Chrome DevTools Console</b> 变量。</li>
<li>先启动 <b translate="no">Chrome</b> 浏览器，再将 <b><code translate="no">chromedriver</code></b> 附加到浏览器上。</li>
<li>在执行隐身操作期间，将 <b><code translate="no">chromedriver</code></b> 与 <b translate="no">Chrome</b> 断开连接。</li>
</ul>

举例来说，如果不重命名 <b translate="no">Chrome DevTools Console</b> 变量，那么在使用 <b><code translate="no">selenium</code></b> 进行浏览器自动化时就能很容易地发现它们：

<img src="https://seleniumbase.github.io/other/cdc_args.png" title="SeleniumBase" width="390">

（如果这些变量还在，网站就能轻易识别出你的机器人。）

如果通过 <b><code translate="no">chromedriver</code></b> 启动 <b translate="no">Chrome</b>，那么就会带上一些让浏览器看起来像机器人的设置。（与之相反，<b translate="no">UC Mode</b> 在浏览器启动之后才将 <b><code translate="no">chromedriver</code></b> 连接到 <b translate="no">Chrome</b>，让 <b translate="no">Chrome</b> 看起来就像普通的、由真人操作的浏览器。）

当 <b><code translate="no">chromedriver</code></b> 与 <b translate="no">Chrome</b> 处于连接状态时，网站服务能检测到它的存在。所幸原生 <b><code translate="no">selenium</code></b> 已经提供了 <b><code translate="no">driver.service.stop()</code></b> 用于停止 <b><code translate="no">chromedriver</code></b> 服务、<b><code translate="no">driver.service.start()</code></b> 用于启动 <b><code translate="no">chromedriver</code></b> 服务，以及 <b><code translate="no">driver.start_session(capabilities)</code></b> 用于以给定的 capabilities 恢复活动浏览器会话。（<b translate="no"><code>SeleniumBase</code> <span translate="no">UC Mode</span></b> 方法会按需自动调用这些原生 <b><code translate="no">selenium</code></b> 方法。）

下面提供了这些 <a href="https://github.com/SeleniumHQ/selenium">原生 <b>Selenium</b></a> 方法定义的链接，以供参考（你不需要直接调用这些方法）：

<ul>
<li><b><code translate="no"><a href="https://github.com/SeleniumHQ/selenium/blob/9c6ccdbf40356284fad342f70fbdc0afefd27bd3/py/selenium/webdriver/common/service.py#L135">driver.service.stop()</a></code></b></li>
<li><b><code translate="no"><a href="https://github.com/SeleniumHQ/selenium/blob/9c6ccdbf40356284fad342f70fbdc0afefd27bd3/py/selenium/webdriver/common/service.py#L91">driver.service.start()</a></code></b></li>
<li><b><code translate="no"><a href="https://github.com/SeleniumHQ/selenium/blob/9c6ccdbf40356284fad342f70fbdc0afefd27bd3/py/selenium/webdriver/remote/webdriver.py#L284">driver.start_session(capabilities)</a></code></b></li>
</ul>

另外要注意，如果 <b><code translate="no">chromedriver</code></b> 从未接触过某个浏览器标签页，它在该标签页中是无法被检测到的。下面这条 JS 命令可以让你（从当前标签页）在新标签页中打开一个 URL：

<ul>
<li><b><code translate="no">window.open("URL");</code></b> --> （详情：<a href="https://www.w3schools.com/jsref/met_win_open.asp" target="_blank">W3Schools</a>）</li>
</ul>

上面这个 JS 方法被用在 <b translate="no"><code>SeleniumBase</code></b> <b translate="no">UC Mode</b> 的方法中，用以隐身地打开 URL。由于某些网站会在初次页面加载时尝试检测你的浏览器是否为机器人，这种方式可以帮你绕过这些场景下的检测。几秒钟后（时间可自定义），<b translate="no">UC Mode</b> 才会让 <b><code translate="no">chromedriver</code></b> 连接到该标签页，从而开始下发自动化命令。在那一刻，如果网站正在寻找 <b><code translate="no">chromedriver</code></b>，它就有可能被检测到（不过，网站通常只会在特定事件期间寻找它，例如页面加载、表单提交和按钮点击）。

如果将点击操作安排在未来某个时刻执行——届时 <b><code translate="no">chromedriver</code></b> 服务已被停止——那么避免点击时被检测就很容易。下面这条 JS 命令可让你将事件（例如点击）安排到将来执行：

<li><b><code translate="no">window.setTimeout(function() { SCRIPT }, MS);</code></b> --> （详情：<a href="https://www.w3schools.com/jsref/met_win_settimeout.asp" target="_blank">W3Schools</a>）</li>

上面这个 JS 方法被用在 <b><code translate="no">SeleniumBase</code></b> <b translate="no">UC Mode</b> 的 <b><code translate="no">sb.uc_click(selector)</code></b> 方法内部，使点击得以以隐身方式完成。<b translate="no">UC Mode</b> 会先安排你的点击，再将 <b><code translate="no">chromedriver</code></b> 与 <b translate="no">Chrome</b> 断开，等待片刻（可自定义），然后重新连接。

--------

🏆 为你的业务/网站 <b>选择合适的 CAPTCHA 服务</b>：

<img src="https://seleniumbase.github.io/other/me_se_conf.jpg" title="SeleniumBase" width="370">

作为一名以「为乐趣绕过 CAPTCHA」为目的来构建机器人的道德黑客 / 网络安全研究者，<b>我个人推荐用来阻挡机器人的 CAPTCHA 服务</b>是 <b translate="no">Google reCAPTCHA</b>：

<img src="https://seleniumbase.github.io/other/g_recaptcha.png" title="SeleniumBase" width="315">

由于 Chrome 是 Google 出品，Google 自家的 <b translate="no">reCAPTCHA</b> 服务比其它 CAPTCHA 服务能拿到更多数据，因此能利用这些数据更好地判断网页活动究竟来自真人还是自动化机器人。

--------

⚖️ <b>网页爬取的法律影响</b>：

根据这篇文章 https://nubela.co/blog/meta-lost-the-scraping-legal-battle-to-bright-data/ （概述了一起社交网络公司 Meta 在与数据爬取公司 Bright Data 之间的诉讼中败诉的案例），法庭认定：只要满足以下条件，网页爬取在法律上是 100% 合法的：
1. 爬取的内容仅限于<b>公开数据</b>，<b>不包含私有数据</b>。
2. 爬取并非在被爬取站点的登录态下进行。

只要满足以上条件，就放心去爬吧！（根据该文章的说法。）

（注意：我不是律师，无法正式提供法律建议，但可以为大家指引网络上已有的文章，以便自行寻找答案。）

--------

<img src="https://seleniumbase.github.io/cdn/img/sb_text_f.png" alt="SeleniumBase" title="SeleniumBase" align="center" width="335">

<div><a href="https://github.com/seleniumbase/SeleniumBase"><img src="https://seleniumbase.github.io/cdn/img/sb_logo_gs.png" alt="SeleniumBase" title="SeleniumBase" width="335" /></a></div>
