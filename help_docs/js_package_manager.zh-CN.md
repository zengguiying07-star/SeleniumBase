<!-- SeleniumBase Docs -->

<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"> JS 包管理器与代码生成器</h2>

<h3>❇️ SeleniumBase 让你可以通过 Python 将任意 CDN 链接的 JavaScript 包加载到任意网站中。</h3>

<b>🎨 以下 SeleniumBase 解决方案均使用了该功能：</b>

🎦 (<a href="https://seleniumbase.io/help_docs/demo_mode/">演示模式</a>)

🚎 (<a href="https://seleniumbase.io/examples/tour_examples/ReadMe/">导览生成器</a>)

🎞️ (<a href="https://seleniumbase.io/examples/presenter/ReadMe/">演示文稿生成器</a>)

📊 (<a href="https://seleniumbase.io/examples/chart_maker/ReadMe/">Chart Maker</a> / <a href="https://seleniumbase.io/examples/example_logs/ReadMe/">仪表盘</a>)

🛂 (<a href="https://seleniumbase.io/examples/dialog_boxes/ReadMe/">对话框</a> / <a href="https://seleniumbase.io/examples/master_qa/ReadMe/">MasterQA</a>)

--------

<p><div>🗺️ 下面这个例子展示了将一个网站导览库加载到浏览器中，用于一次 Google 地图导览：</div></p>

<img src="https://seleniumbase.github.io/cdn/gif/introjs_tour.gif" title="SeleniumBase Tour of Google" /><br />

<p>🗺️ 该示例来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/tour_examples/maps_introjs_tour.py">maps_introjs_tour.py</a>。（<code>--interval=1</code> 让导览在 1 秒后自动进入下一步。）</p>

```zsh
cd examples/tour_examples
pytest maps_introjs_tour.py --interval=1
```

<p>❇️ SeleniumBase 提供了强大的 JS 代码生成器，可以将 Python 代码转换为 JavaScript，以使用所支持的 JS 包。测试中几行 Python 代码可能会生成数百行 JavaScript 代码。</p>

<p>🗺️ 下面是来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/tour_examples/maps_introjs_tour.py">maps_introjs_tour.py</a> 的部分 Python 导览代码，它会展开成大量的 JavaScript 代码。</p>

```python
self.open("https://www.google.com/maps/@42.3591234,-71.0915634,15z")
self.create_tour(theme="introjs")
self.add_tour_step("Welcome to Google Maps!", title="SeleniumBase Tours")
self.add_tour_step("Enter Location", "#searchboxinput", title="Search Box")
self.add_tour_step("See it", "#searchbox-searchbutton", alignment="bottom")
self.add_tour_step("Thanks for using Tours!", title="End of Guided Tour")
self.export_tour(filename="maps_introjs_tour.js")
self.play_tour()
```

<p><div>❇️ 对于已有的功能特性，SeleniumBase 已经为你处理好了将所有必要的 JS 与 CSS 文件加载到浏览器中的工作。如果你想加载其他包，下面这些方法值得了解：</div></p>

```python
self.add_js_link(js_link)
```

<p><div>❇️ 这个示例加载了 <a href="https://introjs.com/">IntroJS</a> JavaScript 库：</div></p>

```python
self.add_js_link("https://cdn.jsdelivr.net/npm/intro.js@5.1.0/intro.min.js")
```

<div>❇️ 只要你知道 URL，就可以用这种方式加载任何 JS 包。</div>

<p>❇️ 如果你想知道 SeleniumBase 是如何做到这一点的，下面是来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/fixtures/js_utils.py">js_utils.py</a> 的完整 Python 代码，它使用 WebDriver 的 <code>execute_script()</code> 方法来执行 JS 调用，并按需用反斜杠对引号进行转义：</p>

```python
def add_js_link(driver, js_link):
    script_to_add_js = (
        """function injectJS(link) {
              var body = document.getElementsByTagName("body")[0];
              var script = document.createElement("script");
              script.src = link;
              script.defer;
              script.type="text/javascript";
              script.crossorigin = "anonymous";
              script.onload = function() { null };
              body.appendChild(script);
           }
           injectJS("%s");""")
    js_link = escape_quotes_if_needed(js_link)
    driver.execute_script(script_to_add_js % js_link)
```

<p>❇️ 在你将 JavaScript 加载到浏览器之后，可能还需要加载一些与之配套的 CSS：</p>

```python
self.add_css_link(css_link)
```

<p>❇️ 这是加载 <a href="https://introjs.com/">IntroJS</a> CSS 的代码：</p>

```python
self.add_css_link("https://cdnjs.cloudflare.com/ajax/libs/intro.js/2.9.3/introjs.css")
```

<p>❇️ 这是实现该功能的 Python WebDriver 代码：</p>

```python
def add_css_link(driver, css_link):
    script_to_add_css = (
        """function injectCSS(css) {
              var head = document.getElementsByTagName("head")[0];
              var link = document.createElement("link");
              link.rel = "stylesheet";
              link.type = "text/css";
              link.href = css;
              link.crossorigin = "anonymous";
              head.appendChild(link);
           }
           injectCSS("%s");""")
    css_link = escape_quotes_if_needed(css_link)
    driver.execute_script(script_to_add_css % css_link)
```

<div>❇️ 网站导览只是 JS 包管理器众多用途之一。</div>
<p><div>🛂 下面的示例展示了将 <a href="https://github.com/craftpip/jquery-confirm">JqueryConfirm</a> 包加载到网站中，用于创建酷炫的对话框：</div></p>

<img src="https://seleniumbase.github.io/cdn/img/emoji_sports_dialog.png" alt="SeleniumBase" width="480" />

<h4>↕️ (<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/dialog_boxes/dialog_box_tour.py">示例：dialog_box_tour.py</a>) ↕️</h4>

<img src="https://seleniumbase.github.io/cdn/gif/sports_dialog.gif" alt="SeleniumBase" width="480" />

<h4>该示例的运行方式如下：</h4>

```zsh
cd examples/dialog_boxes
pytest test_dialog_boxes.py
```

<p><div>（示例来自 <a href="https://seleniumbase.io/examples/dialog_boxes/ReadMe/">对话框 ReadMe</a>）</div></p>

<div>❇️ 由于这些包是直接通过 CDN 链接加载的，你不再需要 NPM、Bower 或 Yarn 等其他包管理器，就可以将所需的包加载到目标网站中。</div>

--------

<a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/super_logo_sb.png" title="SeleniumBase" width="220"></a>

<div>想要了解更多关于 SeleniumBase 的内容，请访问文档站点：</div>
<a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20%20SeleniumBase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a>

<div>所有代码都在 GitHub 上：</div>
<a href="https://github.com/seleniumbase/SeleniumBase">
<img src="https://img.shields.io/badge/✅%20💛%20View%20Code-on%20GitHub%20🌎%20🚀-02A79E.svg" alt="SeleniumBase on GitHub" /></a>
