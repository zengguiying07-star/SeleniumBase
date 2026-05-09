<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> HTML 检查器 🕵️</h2>

🕵️ <b>HTML 检查器</b> 提供关于网页的有用信息。

🕵️ （<i>基于：[github.com/philipwalton/html-inspector](https://github.com/philipwalton/html-inspector)</i>）

🕵️ 示例：[examples/test_inspect_html.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_inspect_html.py)（仅支持 Chromium）

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class HtmlInspectorTests(BaseCase):
    def test_html_inspector(self):
        self.open("https://xkcd.com/1144/")
        self.inspect_html()
```

--------

```zsh
pytest test_inspect_html.py
============== test session starts ==============

* HTML Inspection Results: https://xkcd.com/1144/
⚠️  'property' is not a valid attribute of the <meta> element.
⚠️  Do not use <div> or <span> elements without any attributes.
⚠️  'srcset' is not a valid attribute of the <img> element.
⚠️  The 'border' attribute is no longer valid on the <img> element.
⚠️  The <center> element is obsolete.
⚠️  The id 'comicLinks' appears more than once in the document.
* (See the Console output for details!)
```
