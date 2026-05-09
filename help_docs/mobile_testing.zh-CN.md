<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 移动端模式 / 移动端测试</h2>

使用 ``--mobile`` 即可让 SeleniumBase 测试运行在 Chrome 的移动设备模拟器中，采用默认的设备指标（Device Metrics）和 User-Agent。

<b>下面是一个移动端测试示例：</b>

[SeleniumBase/examples/test_roblox_mobile.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_roblox_mobile.py)

```zsh
pytest test_roblox_mobile.py --mobile
```

如需配置设备指标，使用：

```zsh
--metrics="CSS_Width,CSS_Height,Pixel_Ratio"
```

如需配置 User-Agent，使用：

```zsh
--agent="USER-AGENT-STRING"
```

查找真实设备指标，参考：

* [设备指标列表](https://gist.github.com/sidferreira/3f5fad525e99b395d8bd882ee0fd9d00)

查找真实 User-Agent 字符串，参考：

* [User Agent 字符串列表](https://developers.whatismybrowser.com/useragents/explore/)

--------

<b>下面是另一个移动端测试示例：</b>

[SeleniumBase/examples/test_swag_labs.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_swag_labs.py)

```zsh
pytest test_swag_labs.py --mobile
```

<a href="https://seleniumbase.github.io/cdn/gif/swag_mobile.gif"><img src="https://seleniumbase.github.io/cdn/gif/swag_mobile_2.gif" alt="SeleniumBase Mobile Testing" title="SeleniumBase Mobile Testing"></a>

<b>下面是该测试中配置移动端参数的示例：</b>

```zsh
# 使用 Chrome 移动设备模拟器（默认设置）运行测试
pytest test_swag_labs.py --mobile

# 指定 CSS 宽度、CSS 高度与像素比来运行移动端测试
pytest test_swag_labs.py --mobile --metrics="360,640,2"

# 指定 user agent 来运行移动端测试
pytest test_swag_labs.py --mobile --agent="Mozilla/5.0 (Linux; Android 9; Pixel 3 XL)"
```

--------

对于部分 [SeleniumBase 语法格式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md)，你也可以使用 `mobile=True` 在移动端模式下运行测试：

```python
from seleniumbase import Driver

driver = Driver(mobile=True)
try:
    driver.open("https://www.roblox.com/")
    driver.assert_element("#download-the-app-container")
    driver.assert_text("Roblox for Android")
    driver.highlight('span:contains("Roblox for Android")', loops=8)
    driver.highlight('span:contains("Continue in App")', loops=8)
finally:
    driver.quit()
```

--------

<p align="center"><div align="center"><a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20seleniumbase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a> <a href="https://github.com/seleniumbase/SeleniumBase"><img src="https://img.shields.io/badge/✅%20💛%20View%20Code-on%20GitHub%20🌎%20🚀-02A79E.svg" alt="SeleniumBase.io Docs" /></a></div></p>
