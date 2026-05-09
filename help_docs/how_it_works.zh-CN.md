<!-- SeleniumBase Docs -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> SeleniumBase 工作原理 👁️</h2>

<a id="how_seleniumbase_works"></a>

👁️🔎 主要的 [SeleniumBase 语法格式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md) 是通过直接作为插件来扩展 [pytest](https://docs.pytest.org/en/latest/) 实现的。SeleniumBase 会自动为测试启动浏览器，然后通过 [BaseCase 类](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/fixtures/base_case.py) 让这些测试访问 SeleniumBase 库。测试还可以使用 [SeleniumBase 命令行选项](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/customizing_test_runs.md) 与 [SeleniumBase 方法](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/method_summary.md)。

👁️🔎 `pytest` 使用一种叫做"测试发现"的功能，自动查找并运行那些以 `test_` 开头的 Python 方法，前提是这些方法位于以 `test_` 开头或以 `_test.py`/`_tests.py` 结尾的 Python 文件中。

👁️🔎 主要的 [SeleniumBase 语法格式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md) 以导入 `BaseCase` 开始：

```python
from seleniumbase import BaseCase
```

👁️🔎 当某个文件被意外地直接通过 `python` 调用时，下面这一行会启用 `pytest`：

```python
BaseCase.main(__name__, __file__)
```

👁️🔎 类可以继承 `BaseCase` 来获得 SeleniumBase 的功能：

```python
class MyTestClass(BaseCase):
```

👁️🔎 `BaseCase` 类内部的测试方法会成为 SeleniumBase 测试：（这些测试在开始前会自动启动浏览器，结束后自动退出浏览器。默认设置可通过命令行选项进行修改。）

```python
class MyTestClass(BaseCase):
    def test_abc(self):
        # ...
```

👁️🔎 [SeleniumBase API](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/method_summary.md) 可以通过 `self` 在测试中调用：

```python
class MyTestClass(BaseCase):
    def test_abc(self):
        self.open("https://example.com")
```

👁️🔎 一个完整测试的样子大致如下：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class TestSimpleLogin(BaseCase):
    def test_simple_login(self):
        self.open("seleniumbase.io/simple/login")
        self.type("#username", "demo_user")
        self.type("#password", "secret_pass")
        self.click('a:contains("Sign in")')
        self.assert_exact_text("Welcome!", "h1")
        self.assert_element("img#image1")
        self.highlight("#image1")
        self.click_link("Sign out")
        self.assert_text("signed out", "#top_message")
```

（参见示例 [test_simple_login.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_simple_login.py)。）

👁️🔎 以下是使用 `pytest` 运行测试的一些示例：

```zsh
pytest test_mfa_login.py
pytest --headless -n8 --dashboard --html=report.html -v --rs --crumbs
pytest -m marker2
pytest -k agent
pytest offline_examples/
```

👁️🔎 这是一种使用原始 `driver` 的 [SeleniumBase 语法格式](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/syntax_formats.md)。与前面提到的格式不同，它可以使用 `python` 而不是 `pytest` 来运行。该 `driver` 既包含原始的 `driver` 方法，也包含由 SeleniumBase 新增的方法：

```python
from seleniumbase import Driver

driver = Driver()
try:
    driver.open("seleniumbase.io/simple/login")
    driver.type("#username", "demo_user")
    driver.type("#password", "secret_pass")
    driver.click('a:contains("Sign in")')
    driver.assert_exact_text("Welcome!", "h1")
    driver.assert_element("img#image1")
    driver.highlight("#image1")
    driver.click_link("Sign out")
    driver.assert_text("signed out", "#top_message")
finally:
    driver.quit()
```

（参见示例 [raw_login_driver.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_login_driver.py)。）

👁️🔎 注意：常规的 SeleniumBase 格式（使用 `BaseCase`、`SB` 上下文管理器或 `sb` `pytest` fixture 的格式）比改进版的 `driver` 格式拥有更多方法。常规格式也具备更多功能特性。某些功能（例如 [SeleniumBase 仪表盘](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/example_logs/ReadMe.md)）需要使用 `pytest` 格式。

--------

### ✅ 告别不稳定的测试！

<p>SeleniumBase 方法会在与页面元素交互之前，自动等待元素加载完成（<i>直至超时上限</i>）。</p>
<img src="https://img.shields.io/badge/Flaky%20Tests%3F-%20NO%21-11BBDD.svg" alt="NO MORE FLAKY TESTS!" />

**SeleniumBase 通过三层保护机制来确保测试的可靠性：**

* **(1)**：Selenium 的默认 `pageLoadStrategy` 是 `normal`：该策略会让 Selenium 等待整个页面加载完成，包括 HTML 内容与子资源的下载与解析。

* **(2)**：SeleniumBase 包含 `wait_for_ready_state_complete()` 等方法，这些方法会在其他 SeleniumBase 方法内部运行，以确保可以安全地继续执行下一条命令。

* **(3)**：SeleniumBase 方法会自动等待元素变为可见且可交互，然后才与之交互。

**如果你想加速测试，并且认为仅靠第三层保护就足够了，你可以使用命令行选项移除前两层保护中的一层或两层：**

* `--pls=none` --> 将 `pageLoadStrategy` 设置为 "none"：该策略会让 Selenium 在浏览器收到初始 HTML 内容后立刻返回。

* `--sjw` --> 跳过 JS 等待，例如 `wait_for_ready_state_complete()`。

--------

<p><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/super_logo_sb.png" alt="SeleniumBase" title="SeleniumBase" width="300" /></a></p>
<p><a href="https://www.python.org/downloads/" target="_blank"><img src="https://img.shields.io/pypi/pyversions/seleniumbase.svg?color=22AAEE&logo=python&logoColor=FEDC54" title="Supported Python Versions" /></a></p>
