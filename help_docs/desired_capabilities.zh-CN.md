<!-- SeleniumBase Docs -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 使用 Desired Capabilities</h2>

当你在远程 Selenium Grid 服务器（例如 <a href="https://www.browserstack.com/automate/capabilities" target="_blank">BrowserStack</a> 或 <a href="https://saucelabs.com/products/platform-configurator" target="_blank">Sauce Labs</a>）上运行 SeleniumBase 测试时，可以指定浏览器能力配置。

在 [SeleniumBase/examples/](https://github.com/seleniumbase/SeleniumBase/tree/master/examples) 文件夹中运行时，命令示例可能如下所示：（浏览器现在改为在 capabilities 文件中指定。）

```zsh
pytest test_demo_site.py --browser=remote --server=USERNAME:KEY@hub.browserstack.com --port=80 --cap_file=capabilities/sample_cap_file_BS.py
```

```zsh
pytest test_demo_site.py --browser=remote --server=USERNAME:KEY@ondemand.us-east-1.saucelabs.com --port=443 --protocol=https --cap_file=capabilities/sample_cap_file_SL.py
```

（参数：``--browser=remote``、``--server=SERVER``、``--port=PORT`` 和 ``--cap_file=CAP_FILE.py``）

下面是一个使用较新 SDK 格式的 BrowserStack desired capabilities 文件示例（`.yml` / `.yaml` 文件）：

```yml
platforms:
  - browserName: safari
    osVersion: 17
    deviceName: iPhone 15 Pro Max
buildIdentifier: ${BUILD_NUMBER}
parallelsPerPlatform: 1
projectName: My Project
browserstackLocal: true
debug: true
networkLogs: true
```

下面是一个使用旧版 JSONWP 格式的 BrowserStack desired capabilities 文件示例（`.py` 文件）：

```python
desired_cap = {
    "browser": "Chrome",
    "os": "Windows",
    "os_version": "11",
    "browser_version": "latest",
    "browserstack.console": "info",
    "browserstack.debug": "true",
    "browserstack.networkLogs": "true",
    "browserstack.local": "true",
}
```

下面是一个 Sauce Labs 的 desired capabilities 文件示例：

```python
capabilities = {
    "browserName": "chrome",
    "browserVersion": "latest",
    "platformName": "macOS 10.14",
    "sauce:options": {},
}
```

（注意：使用 **远程** Selenium Grid 时，浏览器现在改为在 capabilities 文件中指定，而不再通过 ``--BROWSER`` 指定。如果使用 **本地** Selenium Grid，请通过命令行指定浏览器，例如 ``--firefox``。）

<div><b>你可以通过以下方式生成具体的 desired capabilities：</b></div>

<ul>
    <li><a href="https://www.browserstack.com/docs/automate/capabilities" target="_blank">BrowserStack desired capabilities</a></li>
    <li><a href="https://saucelabs.com/products/platform-configurator" target="_blank">Sauce Labs desired capabilities</a></li>
</ul>

<div><b>解析 desired capabilities：</b></div>

SeleniumBase 提供了一个 desired capabilities 解析器，可以从指定文件中识别下列格式的所有行：

```python
'KEY': 'VALUE'
'KEY': True
'KEY': False
caps['KEY'] = "VALUE"
caps['KEY'] = True
caps['KEY'] = False
```

（每对键值必须独占一行。单引号与双引号可以互换使用。）

你也可以将 ``--browser=remote`` 替换为某个具体的浏览器，例如 ``--browser=chrome``。这样在使用 ``--cap_file=FILE.py`` 时，SeleniumBase 默认的 desired capabilities 将与 capabilities 文件中指定的内容合并。capabilities 会覆盖其他参数，因此如果你将浏览器设置为某一个值，而 capabilities 文件中的浏览器是另一个值，SeleniumBase 将使用 capabilities 文件中的浏览器。

在以下情形中你需要使用 SeleniumBase 默认的 capabilities：
* 使用代理服务器（与 Selenium Grid 服务器不同）
* 将文件下载到指定目录
* 关闭 Chrome 上的部分警告
* 在 Chrome 上覆盖网站的内容安全策略（Content Security Policy）
* 其他可能的原因

你也可以通过命令行字符串设置浏览器的 desired capabilities。例如：

```zsh
pytest test_swag_labs.py --cap-string='{"browserName":"chrome","name":"test1"}' --server="127.0.0.1" --browser=remote
```

（cap-string 用单引号包裹。参数键名用双引号包裹。）

如果你将 ``"*"`` 传入 ``--cap-string`` 的 ``"name"`` 字段，名称将变为测试标识符。例如：

```zsh
pytest my_first_test.py --cap-string='{"browserName":"chrome","name":"*"}' --server="127.0.0.1" --browser=chrome
```

示例名称：``"my_first_test.MyTestClass.test_basics"``

<h3>使用本地 Selenium Grid</h3>

如果你在 SeleniumBase 中使用本地 Selenium Grid，请先启动 Grid Hub 与节点：

```zsh
sbase grid-hub start
sbase grid-node start
```

（首次使用 Grid 时会自动下载 Selenium Server JAR 文件。启动 Grid 还需要安装 Java。）
