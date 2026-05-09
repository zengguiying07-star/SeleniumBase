<!-- SeleniumBase Docs -->

<a id="feature_list"></a>

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> SeleniumBase 功能列表： 🏰</h2>

* 一个强大的 Python 框架，用于浏览器自动化与端到端 UI 测试。
* 提供 [CDP 模式](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md) 用于绕过反爬虫检测。（`activate_cdp_mode(url)`）
* [Stealthy Playwright 模式](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/playwright/ReadMe.md) 让你可以使用 Playwright 绕过反爬虫检测。
* 提供 [录制模式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/recorder_mode.md)，可立即生成 Python 浏览器测试脚本。
* 支持 [pytest](https://docs.pytest.org/en/latest/)、[unittest](https://docs.python.org/3/library/unittest.html)、[nose](http://nose.readthedocs.io/en/latest/) 与 [behave](https://behave.readthedocs.io/en/stable/index.html) 来发现并运行测试。
* 自动智能等待，提升测试稳定性，避免不稳定的测试。
* 全部代码开源，可深入了解任何功能特性。
* 强大的日志工具，支持 [仪表盘、报告与截图](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/example_logs/ReadMe.md)。
* 可以在无头模式下运行测试以隐藏浏览器界面。（`--headless`）
* 可以使用多个浏览器并行多线程运行测试。（`-n NUM_THREADS`）
* 可以使用共享浏览器会话运行测试。（`--reuse-session`/`--rs`）
* 可以使用 [Chromium 移动设备模拟器](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/mobile_testing.md) 运行测试。（`--mobile`）
* 可以通过代理服务器运行测试。（`--proxy=IP_ADDRESS:PORT`）
* 可以通过 PAC URL 配置代理运行测试。（`--proxy-pac-url=URL.pac`）
* 可以通过带身份认证的代理服务器运行测试。（`--proxy=USER:PASS@HOST:PORT`）
* 可以通过 PAC URL 配置带认证的代理运行测试。（`--proxy-pac-url=USER:PASS@URL.pac`）
* 可以使用自定义浏览器 User Agent 运行测试。（`--agent=USER_AGENT_STRING`）
* 可以指定要加载的 Chromium 用户数据目录。（`--user-data-dir=DIR`）
* 可以加载 Chromium 扩展程序文件夹。（`--extension-dir=DIR`）
* 强大的 [控制台脚本](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/console_scripts/ReadMe.md)。（输入 **`seleniumbase`** 或 **`sbase`** 即可使用。）
* 能够将测试翻译为 [多种自然语言](https://github.com/seleniumbase/SeleniumBase/tree/master/examples/translations)。
* 提供灵活的 [命令行接口](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/customizing_test_runs.md)，用于自定义测试运行。
* 提供 [全局配置文件](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py)，可按需配置各项设置。
* 包含用于 [创建交互式网页演示](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/presenter/ReadMe.md) 的工具。
* 包含 [Chart Maker](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/chart_maker/ReadMe.md)，用于创建交互式图表。
* 包含 [对话框构建器](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/dialog_boxes/ReadMe.md)，可在自动化过程中接收用户输入。
* 包含 [网站导览构建器](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/tour_examples/ReadMe.md)，用于创建交互式引导流程。
* 包含一个用于运行 pytest 脚本的图形界面：[SeleniumBase Commander](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/commander.md)。
* 内置对 [GitHub Actions](https://seleniumbase.io/integrations/github/workflows/ReadMe/)、[Google Cloud](https://github.com/seleniumbase/SeleniumBase/tree/master/integrations/google_cloud/ReadMe.md)、[Azure](https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/azure/jenkins/ReadMe.md)、[S3](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/plugins/s3_logging_plugin.py) 与 [Docker](https://github.com/seleniumbase/SeleniumBase/blob/master/integrations/docker/ReadMe.md) 的集成。
* 可使用 [Python 一次性密码库](https://pyotp.readthedocs.io/en/latest/) 处理 Google Authenticator 登录。
* 可加载并对来自网站或本地文件系统的 PDF 文件进行断言。
* 可使用 [HTML Inspector](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/html_inspector.md) 检查 HTML，发现问题与关注点。
* 向后兼容 Python [WebDriver](https://www.selenium.dev/projects/) 方法。（使用：`self.driver`）
* 可以从 Python 调用中执行 JavaScript 代码。（使用：`self.execute_script()`）
* 可穿透 [Shadow DOM 选择器](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/shadow_dom.md)。（在 CSS 片段中添加 `::shadow`。）
* 包含混合自动化解决方案 [MasterQA](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/masterqa/ReadMe.md)，用于加速手工测试。
* 包含基于 Markdown 技术的 [测试用例管理软件](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/case_plans.md)。
* 包含实用的 [Python 装饰器与密码混淆方法](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/common/ReadMe.md)。

--------

<a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/nice_logo_8t.png" title="SeleniumBase" width="320"></a>
