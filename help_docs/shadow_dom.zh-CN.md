<!-- SeleniumBase 文档 -->

<h3 align="left"><img src="https://seleniumbase.github.io/cdn/img/sb_logo_b.png" alt="SeleniumBase" width="300" /></h3>

## Shadow DOM 支持 / 与 shadow-root 交互

🔵 SeleniumBase 让你能够穿透开放的 Shadow DOM 选择器（与其内部元素交互），方法是在包含 shadow-root 元素的 CSS 片段中加上 ``::shadow``。对于多层嵌套的 shadow-root，你必须为每一层想要穿透的 shadow-root 元素分别加上 ``::shadow``。

🔵 下面是一些 Shadow DOM 选择器的示例：

```python
css_1 = "downloads-manager::shadow #no-downloads"

css_2 = "downloads-manager::shadow #downloadsList downloads-item::shadow #file-link"

css_3 = "downloads-manager::shadow downloads-toolbar::shadow cr-toolbar::shadow cr-toolbar-search-field::shadow cr-icon-button"

css_4 = "downloads-manager::shadow downloads-toolbar::shadow cr-toolbar::shadow cr-toolbar-search-field::shadow #searchInput"

css_5 = "downloads-manager::shadow downloads-toolbar::shadow cr-toolbar::shadow cr-toolbar-search-field::shadow #clearSearch"
```

🔵 shadow-root（``::shadow``）元素是过渡性的，因此不能作为 CSS 选择器的最后一部分。请在 CSS 选择器末尾加上一个位于 shadow-root 内部的元素来完整定位。

🔵 注意：``::shadow`` 选择器仅在 SeleniumBase 中存在。（它不属于标准 CSS 的一部分。）

🔵 下面是一些与 Shadow DOM 元素交互的测试示例：
* [examples/shadow_root_test.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/shadow_root_test.py)
* [examples/test_shadow_dom.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_shadow_dom.py)
* [examples/old_wordle_script.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/old_wordle_script.py)
