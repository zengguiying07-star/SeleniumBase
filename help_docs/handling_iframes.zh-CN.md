<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 如何处理 iframe</h2>

🖼️ <b>iframe</b> 的处理与新窗口遵循相同的原则：要在 iframe 中执行操作，必须先切换到该 iframe：

```python
self.switch_to_frame("iframe")
# ... 现在可以在 iframe 内部执行操作
self.switch_to_parent_frame()  # 退出当前 iframe
```

如需从多层 iframe 中退出，使用 ``self.switch_to_default_content()``。（如果当前只在单层 iframe 中，效果与 ``self.switch_to_parent_frame()`` 相同。）

```python
self.switch_to_frame('iframe[name="frame1"]')
self.switch_to_frame('iframe[name="frame2"]')
# ... 现在可以在最内层的 iframe 中执行操作
self.switch_to_default_content()  # 回到主页面
```

🖼️ 你也可以使用上下文管理器在 iframe 内部执行操作：

```python
with self.frame_switch("iframe"):
    # ... 在代码块内部执行操作
# 此时已离开该 iframe
```

也支持嵌套 iframe：

```python
with self.frame_switch('iframe[name="frame1"]'):
    with self.frame_switch('iframe[name="frame2"]'):
        # ... 在代码块内部执行操作
    # 现在回到了第一层 iframe 中
# 此时已离开所有 iframe
```

🖼️ 在某些特殊场景下，你可能想把页面内容设置为某个 iframe 的内容：

```python
self.set_content_to_frame("iframe")
```

要从单层调用中回退，使用：

```python
self.set_content_to_parent()
```

要从所有嵌套调用中回退，使用：

```python
self.set_content_to_default()
```

🖼️ 完整的 iframe 命令使用示例可参考 [SeleniumBase/examples/iframe_tests.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/iframe_tests.py)。

--------

<p align="center"><div align="center"><a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20seleniumbase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a> <a href="https://github.com/seleniumbase/SeleniumBase"><img src="https://img.shields.io/badge/✅%20💛%20View%20Code-on%20GitHub%20🌎%20🚀-02A79E.svg" alt="SeleniumBase.io Docs" /></a></div></p>
