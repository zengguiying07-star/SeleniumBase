<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 演示模式 🎦</h2>

<p align="left"><img src="https://seleniumbase.github.io/cdn/gif/xkcd_vid.gif" width="480" alt="SeleniumBase Example" title="SeleniumBase Example" /></p>

<p align="left">🔵 <b translate="no">Demo Mode</b> 帮助你看清测试在做什么。</p>

<p align="left">🏇💨 👀 如果测试运行得太快、肉眼跟不上，可以使用 <b translate="no">Demo Mode</b> 来减慢节奏、高亮操作并显示断言。用法示例：</p>

```zsh
cd examples/
pytest test_coffee_cart.py --demo
```

<p align="left"><a href="https://seleniumbase.io/coffee/" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/coffee_cart.gif" width="480" alt="SeleniumBase Coffee Cart Test" title="SeleniumBase Coffee Cart Test" /></a></p>

> <p>（<code translate="no">--demo</code> 模式会减慢测试速度并高亮操作）</p>

--------

另一个示例：

```zsh
pytest my_first_test.py --demo
```

--------

<p align="left">下面演示如何在 <b>演示模式</b> 下运行 <a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples" target="_blank">examples/</a> 目录中的 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_swag_labs.py" target="_blank">test_swag_labs.py</a>：</p>


```zsh
pytest test_swag_labs.py --demo
```

<p align="left"><a href="https://www.saucedemo.com/" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/swag_demo_2.gif" width="450" alt="SeleniumBase Example" title="SeleniumBase Example" /></a></p>

--------

<p>下面这个示例仅使用 <code translate="no">highlight()</code> 方法来高亮浏览器操作：</p>


<p align="left">（<a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples" target="_blank">examples/</a> 目录中的 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_error_page.py" target="_blank">test_error_page.py</a>）</p>

```zsh
pytest test_error_page.py
```

<p align="left"><a href="https://seleniumbase.io/error_page/" target="_blank"><img src="https://seleniumbase.github.io/cdn/gif/error_page.gif" width="450" alt="SeleniumBase Example" title="SeleniumBase Example" /></a></p>

--------

下面是一个在 <b translate="no">Demo Mode</b> 下运行的移动端测试示例：

<p align="left"><img src="https://seleniumbase.github.io/cdn/gif/skype_mobile_test_2.gif" width="450" alt="SeleniumBase Example" title="SeleniumBase Example" /></p>
