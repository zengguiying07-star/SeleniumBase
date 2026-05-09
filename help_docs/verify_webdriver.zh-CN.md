<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 验证 WebDriver 是否已安装</h2>

在较新版本的 SeleniumBase 中，driver 会按需自动下载到 ``seleniumbase/drivers`` 目录中，运行测试时无需将其放在系统 PATH 上。

可使用以下命令将 driver 手动下载到 ``seleniumbase/drivers`` 目录：

```zsh
sbase get chromedriver
sbase get geckodriver
sbase get edgedriver
```

--------

如果你想检查系统 PATH 上是否已安装正确的 driver（除非使用 Selenium Grid，否则不再需要这样做），可以继续阅读下文：

*下面假设你已经使用类似如下命令将 driver 下载到了 **系统 PATH** 上：*

```zsh
sbase get chromedriver --path
```

（上面的 ``--path`` 选项仅适用于 Linux/Mac，会将其放在 ``/usr/local/bin/``。Windows 上的「Path」不同，你需要手动将 driver 复制到系统路径中，系统路径在控制面板的「系统环境变量」中定义。）

*你可以在 Python 命令行中验证系统 PATH 上是否有正确的 driver。*

#### 验证 ChromeDriver

```zsh
python
```

```python
>>> from seleniumbase import get_driver
>>> driver = get_driver("chrome", headless=False)
>>> driver.get("https://www.google.com/chrome")
>>> driver.quit()
>>> exit()
```

#### 验证 Geckodriver（Firefox WebDriver）

```zsh
python
```

```python
>>> from seleniumbase import get_driver
>>> driver = get_driver("firefox", headless=False)
>>> driver.get("https://www.mozilla.org/firefox")
>>> driver.quit()
>>> exit()
```

#### 验证 Safari 的 WebDriver

```zsh
python
```

```python
>>> from seleniumbase import get_driver
>>> driver = get_driver("safari", headless=False)
>>> driver.get("https://www.apple.com/safari")
>>> driver.quit()
>>> exit()
```
