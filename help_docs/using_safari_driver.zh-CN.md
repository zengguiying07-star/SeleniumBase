<!-- SeleniumBase 文档 -->

## 在 macOS 上使用 Safari 的 WebDriver 运行浏览器测试

*（注意：Safari 的 WebDriver 需要 macOS 10.13「High Sierra」或更高版本。）*

关于「在 Safari 中使用 WebDriver 进行测试」的官方 Apple 文档，请见：[https://developer.apple.com/documentation/webkit/testing_with_webdriver_in_safari](https://developer.apple.com/documentation/webkit/testing_with_webdriver_in_safari)

在终端中执行一次 ``safaridriver --enable``，即可启用 Safari 的 WebDriver。（如果你是从早期 macOS 版本升级而来，可能需要在命令前加上 ``sudo``。）

之后你就可以使用 ``--safari`` 参数让你的 **SeleniumBase** 测试在 Safari 上运行了。
