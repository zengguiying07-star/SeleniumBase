<!-- SeleniumBase Docs -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 安装 WebDriver</h2>

要运行网页自动化，你需要为计划使用的每种浏览器准备相应的 webdriver。在 SeleniumBase 中，driver 会按需自动下载到 SeleniumBase 的 `drivers/` 目录中。

🎛️ 你也可以使用以下命令手动下载 driver：

```zsh
seleniumbase get chromedriver
seleniumbase get geckodriver
seleniumbase get edgedriver
```

执行上述命令后，webdriver 会被下载到 `seleniumbase/drivers/` 文件夹下。SeleniumBase 在测试运行时会使用这些 driver。（默认情况下 SeleniumBase 并不附带这些 driver。）

如果在运行测试时该位置没有找到所需的 driver，SeleniumBase 会转而在系统 PATH 中查找该 driver。如果系统 PATH 上也没有所需的 driver，SeleniumBase 会自动尝试下载所需的 driver。

🎛️ 你也可以下载特定版本的 driver。示例：

```zsh
sbase get chromedriver 114
sbase get chromedriver 114.0.5735.90
sbase get chromedriver stable
sbase get chromedriver beta
sbase get chromedriver dev
sbase get chromedriver canary
sbase get chromedriver previous  # 比 stable 版本低一个主版本
sbase get chromedriver mlatest  # 与已检测到的浏览器对应的里程碑最新版本
sbase get edgedriver 115.0.1901.183
```

（注意：`sbase` 是 `seleniumbase` 的简写）

--------

如果你计划使用 [Selenium Grid 集成](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/utilities/selenium_grid/ReadMe.md)（支持 ``remote`` webdriver），则需要将 driver 放到系统 PATH 上。在 macOS 与 Linux 上，``/usr/local/bin`` 是不错的 PATH 位置。在 Windows 上，你可能需要在"环境变量"中将 driver 文件所在位置添加到系统 PATH。作为一种快捷方式，你可以将 driver 文件放入 Python 安装目录下的 ``Scripts/`` 文件夹，该路径通常已经在系统 PATH 上。

下面是手动获取 webdriver 的来源：

* 对于 Chrome，将 [Chromedriver](https://sites.google.com/a/chromium.org/chromedriver/downloads) 加入系统 PATH。

* 对于 Edge，将 [Edge Driver (Microsoft WebDriver)](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/) 加入系统 PATH。

* 对于 Firefox，将 [Geckodriver](https://github.com/mozilla/geckodriver/releases) 加入系统 PATH。

* 对于 Safari，将 [Safari Driver](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/using_safari_driver.md) 加入系统 PATH。

**macOS 快捷方式**：

🎛️ 你也可以使用 ``brew``（即 ``homebrew``）来安装 driver：

```zsh
brew install --cask chromedriver

brew install geckodriver
```

🎛️ 你也可以升级已有的 webdriver：

```zsh
brew upgrade --cask chromedriver

brew upgrade geckodriver
```

**Linux 快捷方式**：

🎛️ 如果你仍需要 driver，下面这些脚本可以将 `chromedriver` 与 `geckodriver` 下载到 Linux 机器上：

```zsh
wget https://chromedriver.storage.googleapis.com/114.0.5735.90/chromedriver_linux64.zip
unzip chromedriver_linux64.zip
mv chromedriver /usr/local/bin/
chmod +x /usr/local/bin/chromedriver
```

```zsh
wget https://github.com/mozilla/geckodriver/releases/download/v0.35.0/geckodriver-v0.35.0-linux64.tar.gz
tar xvfz geckodriver-v0.35.0-linux64.tar.gz
mv geckodriver /usr/local/bin/
chmod +x /usr/local/bin/geckodriver
```

如要验证 webdriver 是否正常工作，请 **[按照这些说明操作](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/verify_webdriver.md)**。

--------

**浏览器二进制文件**：

🎛️ 使用 `sbase get` 命令可以下载 `Chrome for Testing` 与 `Chrome-Headless-Shell` 浏览器二进制文件。示例：

```zsh
sbase get cft  # （用于 `Chrome for Testing`）
sbase get chs  # （用于 `Chrome-Headless-Shell`）
```

这些命令会将相应的二进制文件下载到 `seleniumbase/drivers` 文件夹中。
要在 SeleniumBase 脚本中使用这里的二进制文件，请将 `binary_location` 设置为 `cft` 或 `chs`。

（来源：https://googlechromelabs.github.io/chrome-for-testing/）

--------

<a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/sb_logo_b.png" title="SeleniumBase" width="280"></a>
