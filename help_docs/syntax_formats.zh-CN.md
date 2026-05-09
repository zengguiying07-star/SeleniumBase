<!-- SeleniumBase 文档 -->

<a id="syntax_formats"></a>

<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="40"> 25 种语法格式 / 设计模式</h2>

<h3>🔠 SeleniumBase 支持多种组织测试的方式：</h3>

<blockquote>
<p dir="auto"></p>
<ul dir="auto">
<li><a href="#sb_sf_01"><strong>01. BaseCase 直接类继承</strong></a></li>
<li><a href="#sb_sf_02"><strong>02. BaseCase 子类继承</strong></a></li>
<li><a href="#sb_sf_03"><strong>03. "sb" pytest fixture（无类）</strong></a></li>
<li><a href="#sb_sf_04"><strong>04. "sb" pytest fixture（在类中）</strong></a></li>
<li><a href="#sb_sf_05"><strong>05. 配合 BaseCase 使用页面对象模型（POM）</strong></a></li>
<li><a href="#sb_sf_06"><strong>06. 配合 "sb" fixture 使用页面对象模型（POM）</strong></a></li>
<li><a href="#sb_sf_07"><strong>07. 通过 "request" 获取 "sb"（无类）</strong></a></li>
<li><a href="#sb_sf_08"><strong>08. 通过 "request" 获取 "sb"（在类中）</strong></a></li>
<li><a href="#sb_sf_09"><strong>09. 通过 BaseCase 覆盖 driver</strong></a></li>
<li><a href="#sb_sf_10"><strong>10. 通过 "sb" fixture 覆盖 driver</strong></a></li>
<li><a href="#sb_sf_11"><strong>11. BaseCase 中文翻译版</strong></a></li>
<li><a href="#sb_sf_12"><strong>12. BaseCase 荷兰语翻译版</strong></a></li>
<li><a href="#sb_sf_13"><strong>13. BaseCase 法语翻译版</strong></a></li>
<li><a href="#sb_sf_14"><strong>14. BaseCase 意大利语翻译版</strong></a></li>
<li><a href="#sb_sf_15"><strong>15. BaseCase 日语翻译版</strong></a></li>
<li><a href="#sb_sf_16"><strong>16. BaseCase 韩语翻译版</strong></a></li>
<li><a href="#sb_sf_17"><strong>17. BaseCase 葡萄牙语翻译版</strong></a></li>
<li><a href="#sb_sf_18"><strong>18. BaseCase 俄语翻译版</strong></a></li>
<li><a href="#sb_sf_19"><strong>19. BaseCase 西班牙语翻译版</strong></a></li>
<li><a href="#sb_sf_20"><strong>20. 配合 "behave" BDD 运行器使用 Gherkin 语法</strong></a></li>
<li><a href="#sb_sf_21"><strong>21. SeleniumBase SB（Python 上下文管理器）</strong></a></li>
<li><a href="#sb_sf_22"><strong>22. Driver 管理器（通过上下文管理器）</strong></a></li>
<li><a href="#sb_sf_23"><strong>23. Driver 管理器（通过直接导入）</strong></a></li>
<li><a href="#sb_sf_24"><strong>24. 纯 CDP 模式（异步 API，无 Selenium）</strong></a></li>
<li><a href="#sb_sf_25"><strong>25. 纯 CDP 模式（同步 API，无 Selenium）</strong></a></li>
</ul>
</blockquote>

--------

<a id="sb_sf_01"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 1. BaseCase 直接类继承</h2>

在该格式（也是 <a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples">SeleniumBase examples 目录</a>下大多数测试所采用的方式）中，需要在 Python 文件顶部导入 <code translate="no">BaseCase</code>，然后定义一个继承 <code translate="no">BaseCase</code> 的 Python 类。这样，该类中定义的任何测试方法都会自动获得 SeleniumBase 的方法支持，包括会在测试开始和结束时自动调用的 <code translate="no">setUp()</code> 与 <code translate="no">tearDown()</code> 方法，分别用于打开和关闭浏览器。

要运行此格式的测试，请使用 **``pytest``** 或 ``pynose``。添加 ``BaseCase.main(__name__, __file__)`` 后，``python`` 也可以间接通过 ``pytest`` 运行你的文件。示例如下：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class MyTestClass(BaseCase):
    def test_demo_site(self):
        self.open("https://seleniumbase.io/demo_page")
        self.type("#myTextInput", "This is Automated")
        self.click("#myButton")
        self.assert_element("tbody#tbodyId")
        self.assert_text("Automation Practice", "h3")
        self.click_link("SeleniumBase Demo Page")
        self.assert_exact_text("Demo Page", "h1")
        self.assert_no_js_errors()
```

（完整测试参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_demo_site.py">examples/test_demo_site.py</a>。）

使用 ``BaseCase`` 继承是 SeleniumBase 初学者的理想起点，并且符合良好的面向对象编程原则。

<a id="sb_sf_02"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 2. BaseCase 子类继承</h2>

在某些场景下，你可能需要自定义测试的 <code translate="no">setUp</code> 与 <code translate="no">tearDown</code>。比如希望所有测试都先登录某个网站，或者希望根据测试通过/失败的结果通过 API 上报结果。<b>实现方式是创建一个 <code translate="no">BaseCase</code> 的子类，并在自定义的 <code translate="no">setUp()</code> 和 <code translate="no">tearDown()</code> 方法中小心保留 SeleniumBase 默认 <code translate="no">setUp()</code> 与 <code translate="no">tearDown()</code> 的关键功能。</b>之后，你的测试类继承这个 <code translate="no">BaseCase</code> 子类（而非直接继承 <code translate="no">BaseCase</code>），即可获得这些扩展功能。示例如下：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class BaseTestCase(BaseCase):
    def setUp(self):
        super().setUp()
        # <<< 在 super().setUp() 之后执行测试自定义的 setUp() 代码 >>>

    def tearDown(self):
        self.save_teardown_screenshot()  # 在失败时或使用 "--screenshot" 时截图
        if self.has_exception():
            # <<< 测试失败时执行的自定义代码 >>>
            pass
        else:
            # <<< 测试通过时执行的自定义代码 >>>
            pass
        # （将不稳定的 tearDown() 代码包裹在 try/except 块中。）
        # <<< 在 super().tearDown() 之前执行自定义的 tearDown() 代码 >>>
        super().tearDown()

    def login(self):
        # <<< 占位符。在此添加你的代码。 >>>
        # 通过这种可复用的方法可以减少测试中的重复代码。
        # 当 UI 发生变化时，只需在一处修复即可。
        pass

    def example_method(self):
        # <<< 占位符。在此添加你的代码。 >>>
        pass

class MyTests(BaseTestCase):
    def test_example(self):
        self.login()
        self.example_method()
        self.type("input", "Name")
        self.click("form button")
        # ...
```

（更多信息参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/boilerplates/base_test_case.py">examples/boilerplates/base_test_case.py</a>。）

<a id="sb_sf_03"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 3. "sb" pytest fixture（无类）</h2>

pytest 框架自带一种独特的机制——fixture，它通过把库直接注入到测试定义中，从而替代 Python 文件顶部的 import 语句。fixture 不仅是一种导入方式，pytest fixture 还能在测试方法开始和结束时自动调用预定义的 <code translate="no">setUp()</code> 与 <code translate="no">tearDown()</code>。要使用它，只需在每个需要 SeleniumBase 功能的测试方法定义中加入参数 <code translate="no">sb</code>。这样你的 Python 文件中无需再写 SeleniumBase 的 import 语句。<b>如果测试中还使用了其他 pytest fixture，出于兼容性考虑，你可能需要使用 SeleniumBase 的 fixture（而不是 <code translate="no">BaseCase</code> 类继承）。</b>下面是在不使用 Python 类的测试中使用 <code translate="no">sb</code> fixture 的示例：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

def test_sb_fixture_with_no_class(sb: BaseCase):
    sb.open("seleniumbase.io/help_docs/install/")
    sb.type('input[aria-label="Search"]', "GUI Commander")
    sb.click('mark:contains("Commander")')
    sb.assert_title_contains("GUI / Commander")
```

（测试代码参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_sb_fixture.py">examples/test_sb_fixture.py</a> 顶部。）

<a id="sb_sf_04"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 4. "sb" pytest fixture（在类中）</h2>

<code translate="no">sb</code> pytest fixture 也可以在类中使用。语法略有不同——测试方法定义参数时还需包含 <code translate="no">self</code>。（<code translate="no">self</code> 参数代表类对象，所有定义在类中的测试方法都会用到它。）同样地，你的 Python 文件中无需任何 import 语句。下面是在 Python 类中使用 <code translate="no">sb</code> fixture 的示例：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class Test_SB_Fixture:
    def test_sb_fixture_inside_class(self, sb: BaseCase):
        sb.open("seleniumbase.io/help_docs/install/")
        sb.type('input[aria-label="Search"]', "GUI Commander")
        sb.click('mark:contains("Commander")')
        sb.assert_title_contains("GUI / Commander")
```

（测试代码参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_sb_fixture.py">examples/test_sb_fixture.py</a> 底部。）

<a id="sb_sf_05"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 5. 配合 BaseCase 使用页面对象模型（POM）</h2>

在 SeleniumBase 中，你可以用页面对象（Page Object）将代码从测试中拆分出来，但请注意：测试方法（继承自 <code translate="no">BaseCase</code>）中的 <code translate="no">self</code> 变量包含了 driver 以及框架特有的所有变量定义。因此，要在外部类方法中调用 SeleniumBase 方法，必须将 <code translate="no">self</code> 作为参数传入。在下面的示例中，测试方法的 <code translate="no">self</code> 被传入 Page Object 类方法的 <code translate="no">sb</code> 参数，因为 Page Object 类方法自身的 <code translate="no">self</code> 已被该类自己使用。Python 中每个类方法定义的第一个参数都必须是 <code translate="no">self</code>。

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class LoginPage:
    def login_to_swag_labs(self, sb: BaseCase, username):
        sb.open("https://www.saucedemo.com")
        sb.type("#user-name", username)
        sb.type("#password", "secret_sauce")
        sb.click('input[type="submit"]')

class MyTests(BaseCase):
    def test_swag_labs_login(self):
        LoginPage().login_to_swag_labs(self, "standard_user")
        self.assert_element("div.inventory_list")
        self.assert_element('div:contains("Sauce Labs Backpack")')
```

（完整测试参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/boilerplates/samples/swag_labs_test.py">examples/boilerplates/samples/swag_labs_test.py</a>。）

<a id="sb_sf_06"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 6. 配合 "sb" fixture 使用页面对象模型（POM）</h2>

这与基于 <code translate="no">BaseCase</code> 继承的经典页面对象模型类似，区别在于这次我们把测试中的 <code translate="no">sb</code> pytest fixture 传入 Page Object 类方法的 <code translate="no">sb</code> 参数（而不是传入 <code translate="no">self</code>）。由于此时使用的是 <code translate="no">sb</code> pytest fixture，你的代码中再也不需要任何地方导入 <code translate="no">BaseCase</code>。示例如下：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class LoginPage:
    def login_to_swag_labs(self, sb: BaseCase, username):
        sb.open("https://www.saucedemo.com")
        sb.type("#user-name", username)
        sb.type("#password", "secret_sauce")
        sb.click('input[type="submit"]')

class MyTests:
    def test_swag_labs_login(self, sb: BaseCase):
        LoginPage().login_to_swag_labs(sb, "standard_user")
        sb.assert_element("div.inventory_list")
        sb.assert_element('div:contains("Sauce Labs Backpack")')
        sb.js_click("a#logout_sidebar_link")
        sb.assert_element("div#login_button_container")
```

（完整测试参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/boilerplates/samples/sb_swag_test.py">examples/boilerplates/samples/sb_swag_test.py</a>。）

<a id="sb_sf_07"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 7. 通过 "request" 获取 "sb"（无类）</h2>

pytest 的 <code translate="no">request</code> fixture 可以在测试内部获取其他 pytest fixture，例如 <code translate="no">sb</code> fixture。这样可以更精细地控制 fixture 的初始化时机，因为不再需要在测试方法的最开始就加载 fixture。具体做法是在测试中调用 <code translate="no">request.getfixturevalue('sb')</code>。下面是在不使用 Python 类的测试方法中通过 <code translate="no">request</code> fixture 加载 <code translate="no">sb</code> fixture 的示例：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

def test_request_sb_fixture(request):
    sb: BaseCase = request.getfixturevalue("sb")
    sb.open("https://seleniumbase.io/demo_page")
    sb.assert_text("SeleniumBase", "#myForm h2")
    sb.assert_element("input#myTextInput")
    sb.type("#myTextarea", "This is me")
    sb.click("#myButton")
    sb.tearDown()
```

（测试代码参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_request_sb_fixture.py">examples/test_request_sb_fixture.py</a> 顶部。）

<a id="sb_sf_08"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 8. 通过 "request" 获取 "sb"（在类中）</h2>

pytest 的 <code translate="no">request</code> fixture 同样可以在 Python 类内部获取 <code translate="no">sb</code> fixture。示例如下：

```python
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class Test_Request_Fixture:
    def test_request_sb_fixture_in_class(self, request):
        sb: BaseCase = request.getfixturevalue("sb")
        sb.open("https://seleniumbase.io/demo_page")
        sb.assert_element("input#myTextInput")
        sb.type("#myTextarea", "Automated")
        sb.assert_text("This Text is Green", "#pText")
        sb.click("#myButton")
        sb.assert_text("This Text is Purple", "#pText")
        sb.tearDown()
```

（测试代码参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_request_sb_fixture.py">examples/test_request_sb_fixture.py</a> 底部。）

<a id="sb_sf_09"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 9. 通过 BaseCase 覆盖 driver</h2>

如果你希望通过 <code translate="no">BaseCase</code> 使用 SeleniumBase 的方法，但又想完全自由地控制浏览器的启动方式，那么这种格式正合适。虽然 SeleniumBase 已经提供了大量命令行选项来控制浏览器的启动方式，但当现有选项不足以满足需求时，这种格式能给你更高的自由度。示例如下：

```python
from selenium import webdriver
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

class OverrideDriverTest(BaseCase):
    def get_new_driver(self, *args, **kwargs):
        """该方法覆盖了 BaseCase 中的 get_new_driver()。"""
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-3d-apis")
        options.add_argument("--disable-notifications")
        if self.headless:
            options.add_argument("--headless=new")
            options.add_argument("--disable-gpu")
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation", "enable-logging"],
        )
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        }
        options.add_experimental_option("prefs", prefs)
        return webdriver.Chrome(options=options)

    def test_simple(self):
        self.open("https://seleniumbase.io/demo_page")
        self.assert_text("Demo Page", "h1")
```

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_override_driver.py">examples/test_override_driver.py</a>）

上述格式可以让你自定义 [selenium-wire](https://github.com/wkeeling/selenium-wire)，以便在 SeleniumBase 测试期间拦截和检查请求与响应。下面是一个 ``selenium-wire`` 集成的示例：

```python
from seleniumbase import BaseCase
from seleniumwire import webdriver  # 需要 "pip install selenium-wire"
BaseCase.main(__name__, __file__)

class WireTestCase(BaseCase):
    def get_new_driver(self, *args, **kwargs):
        options = webdriver.ChromeOptions()
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation"]
        )
        options.add_experimental_option("useAutomationExtension", False)
        return webdriver.Chrome(options=options)

    def test_simple(self):
        self.open("https://seleniumbase.io/demo_page")
        for request in self.driver.requests:
            print(request.url)
```

（注意：``selenium-wire`` 集成现已包含在 ``seleniumbase`` 中：在 ``pytest`` 命令行选项中加上 ``--wire`` 即可启用。）

<a id="sb_sf_10"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 10. 通过 "sb" fixture 覆盖 driver</h2>

如果你希望通过 ``sb`` pytest fixture 使用 SeleniumBase 的方法，但又想完全自由地控制浏览器的启动方式，那么这种格式正合适。虽然 SeleniumBase 已经提供了大量命令行选项来控制浏览器的启动方式，但当现有选项不足以满足需求时，这种格式能给你更高的自由度。

```python
"""通过覆盖 "sb" fixture 来覆盖 driver。"""
import pytest
from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)

@pytest.fixture()
def sb(request):
    from selenium import webdriver
    from seleniumbase import BaseCase
    from seleniumbase import config as sb_config
    from seleniumbase.core import session_helper

    class BaseClass(BaseCase):
        def get_new_driver(self, *args, **kwargs):
            """该方法覆盖了 BaseCase 中的 get_new_driver()。"""
            options = webdriver.ChromeOptions()
            if self.headless:
                options.add_argument("--headless=new")
                options.add_argument("--disable-gpu")
            options.add_experimental_option(
                "excludeSwitches", ["enable-automation"],
            )
            return webdriver.Chrome(options=options)

        def setUp(self):
            super().setUp()

        def base_method(self):
            pass

        def tearDown(self):
            self.save_teardown_screenshot()  # 在失败时或使用 "--screenshot" 时截图
            super().tearDown()

    if request.cls:
        if sb_config.reuse_class_session:
            the_class = str(request.cls).split(".")[-1].split("'")[0]
            if the_class != sb_config._sb_class:
                session_helper.end_reused_class_session_as_needed()
                sb_config._sb_class = the_class
        request.cls.sb = BaseClass("base_method")
        request.cls.sb.setUp()
        request.cls.sb._needs_tearDown = True
        request.cls.sb._using_sb_fixture = True
        request.cls.sb._using_sb_fixture_class = True
        sb_config._sb_node[request.node.nodeid] = request.cls.sb
        yield request.cls.sb
        if request.cls.sb._needs_tearDown:
            request.cls.sb.tearDown()
            request.cls.sb._needs_tearDown = False
    else:
        sb = BaseClass("base_method")
        sb.setUp()
        sb._needs_tearDown = True
        sb._using_sb_fixture = True
        sb._using_sb_fixture_no_class = True
        sb_config._sb_node[request.node.nodeid] = sb
        yield sb
        if sb._needs_tearDown:
            sb.tearDown()
            sb._needs_tearDown = False

def test_override_fixture_no_class(sb: BaseCase):
    sb.open("https://seleniumbase.io/demo_page")
    sb.type("#myTextInput", "This is Automated")

class TestOverride:
    def test_override_fixture_inside_class(self, sb: BaseCase):
        sb.open("https://seleniumbase.io/demo_page")
        sb.type("#myTextInput", "This is Automated")
```

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/test_override_sb_fixture.py">examples/test_override_sb_fixture.py</a>）

下面是在覆盖 ``sb`` pytest fixture 来覆盖 driver 时，[selenium-wire](https://github.com/wkeeling/selenium-wire) 集成的示例：

```python
import pytest

@pytest.fixture()
def sb(request):
    import sys
    from seleniumbase import BaseCase
    from seleniumbase import config as sb_config
    from seleniumwire import webdriver  # 需要 "pip install selenium-wire"

    class BaseClass(BaseCase):
        def get_new_driver(self, *args, **kwargs):
            options = webdriver.ChromeOptions()
            if "linux" in sys.platform:
                options.add_argument("--headless=new")
            options.add_experimental_option(
                "excludeSwitches", ["enable-automation"],
            )
            return webdriver.Chrome(options=options)

        def setUp(self):
            super().setUp()

        def tearDown(self):
            self.save_teardown_screenshot()  # 在失败时或使用 "--screenshot" 时截图
            super().tearDown()

        def base_method(self):
            pass

    if request.cls:
        request.cls.sb = BaseClass("base_method")
        request.cls.sb.setUp()
        request.cls.sb._needs_tearDown = True
        request.cls.sb._using_sb_fixture = True
        request.cls.sb._using_sb_fixture_class = True
        sb_config._sb_node[request.node.nodeid] = request.cls.sb
        yield request.cls.sb
        if request.cls.sb._needs_tearDown:
            request.cls.sb.tearDown()
            request.cls.sb._needs_tearDown = False
    else:
        sb = BaseClass("base_method")
        sb.setUp()
        sb._needs_tearDown = True
        sb._using_sb_fixture = True
        sb._using_sb_fixture_no_class = True
        sb_config._sb_node[request.node.nodeid] = sb
        yield sb
        if sb._needs_tearDown:
            sb.tearDown()
            sb._needs_tearDown = False

def test_wire_with_no_class(sb):
    sb.open("https://seleniumbase.io/demo_page")
    for request in sb.driver.requests:
        print(request.url)

class TestWire:
    def test_wire_inside_class(self, sb):
        sb.open("https://seleniumbase.io/demo_page")
        for request in sb.driver.requests:
            print(request.url)
```

（注意：``selenium-wire`` 集成现已包含在 ``seleniumbase`` 中：在 ``pytest`` 命令行选项中加上 ``--wire`` 即可启用。如果你需要同时使用 ``--wire`` 与 ``--undetected`` 模式，则仍然需要覆盖 ``get_new_driver()``。）

<a id="sb_sf_11"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 11. 带中文翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为中文。下面是一个示例：

```python
from seleniumbase.translate.chinese import 硒测试用例
硒测试用例.main(__name__, __file__)

class 我的测试类(硒测试用例):
    def test_例子1(self):
        self.开启("https://zh.wikipedia.org/wiki/")
        self.断言标题("维基百科，自由的百科全书")
        self.断言元素('a[title="Wikipedia:关于"]')
        self.如果可见请单击('button[aria-label="关闭"]')
        self.如果可见请单击('button[aria-label="關閉"]')
        self.断言元素('span:contains("创建账号")')
        self.断言元素('span:contains("登录")')
        self.输入文本('input[name="search"]', "舞龍")
        self.单击('button:contains("搜索")')
        self.断言文本("舞龍", "#firstHeading")
        self.断言元素('img[src*="Chinese_draak.jpg"]')
        self.回去()
        self.输入文本('input[name="search"]', "麻婆豆腐")
        self.单击('button:contains("搜索")')
        self.断言文本("麻婆豆腐", "#firstHeading")
        self.断言元素('figure:contains("一家中餐館的麻婆豆腐")')
        self.回去()
        self.输入文本('input[name="search"]', "精武英雄")
        self.单击('button:contains("搜索")')
        self.断言元素('img[src*="Fist_of_legend.jpg"]')
        self.断言文本("李连杰", 'li a[title="李连杰"]')
```

（中文用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/chinese_test_1.py">examples/translations/chinese_test_1.py</a>。）

<a id="sb_sf_12"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 12. 带荷兰语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为荷兰语。下面是一个示例：

```python
from seleniumbase.translate.dutch import Testgeval
Testgeval.main(__name__, __file__)

class MijnTestklasse(Testgeval):
    def test_voorbeeld_1(self):
        self.openen("https://nl.wikipedia.org/wiki/Hoofdpagina")
        self.controleren_element('a[title*="Welkom voor nieuwkomers"]')
        self.controleren_tekst("Welkom op Wikipedia", "td.hp-welkom")
        self.typ("#searchform input", "Stroopwafel")
        self.klik("#searchform button")
        self.controleren_tekst("Stroopwafel", "#firstHeading")
        self.controleren_element('img[src*="Stroopwafels"]')
        self.typ("#searchform input", "Rijksmuseum Amsterdam")
        self.klik("#searchform button")
        self.controleren_tekst("Rijksmuseum", "#firstHeading")
        self.controleren_element('img[src*="Rijksmuseum"]')
        self.terug()
        self.controleren_url_bevat("Stroopwafel")
        self.vooruit()
        self.controleren_url_bevat("Rijksmuseum")
```

（荷兰语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/dutch_test_1.py">examples/translations/dutch_test_1.py</a>。）

<a id="sb_sf_13"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 13. 带法语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为法语。下面是一个示例：

```python
from seleniumbase.translate.french import CasDeBase
CasDeBase.main(__name__, __file__)

class MaClasseDeTest(CasDeBase):
    def test_exemple_1(self):
        self.ouvrir("https://fr.wikipedia.org/wiki/")
        self.vérifier_texte("Wikipédia")
        self.vérifier_élément('[alt="Wikipédia"]')
        self.cliquer_si_affiché('button[aria-label="Fermer"]')
        self.js_taper("#searchform input", "Crème brûlée")
        self.cliquer("#searchform button")
        self.vérifier_texte("Crème brûlée", "#firstHeading")
        self.vérifier_élément('img[alt*="Crème brûlée"]')
        self.js_taper("#searchform input", "Jardin des Tuileries")
        self.cliquer("#searchform button")
        self.vérifier_texte("Jardin des Tuileries", "#firstHeading")
        self.vérifier_élément('img[alt*="Jardin des Tuileries"]')
        self.retour()
        self.vérifier_url_contient("brûlée")
        self.en_avant()
        self.vérifier_url_contient("Jardin")
```

（法语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/french_test_1.py">examples/translations/french_test_1.py</a>。）

<a id="sb_sf_14"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 14. 带意大利语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为意大利语。下面是一个示例：

```python
from seleniumbase.translate.italian import CasoDiProva
CasoDiProva.main(__name__, __file__)

class MiaClasseDiTest(CasoDiProva):
    def test_esempio_1(self):
        self.apri("https://it.wikipedia.org/wiki/")
        self.verificare_testo("Wikipedia")
        self.verificare_elemento('a[title="Lingua italiana"]')
        self.digitare('input[name="search"]', "Pizza")
        self.fare_clic("#searchform button")
        self.verificare_testo("Pizza", "#firstHeading")
        self.verificare_elemento('figure img[src*="pizza"]')
        self.digitare('input[name="search"]', "Colosseo")
        self.fare_clic("#searchform button")
        self.verificare_testo("Colosseo", "#firstHeading")
        self.verificare_elemento('figure img[src*="Colosseo"]')
        self.indietro()
        self.verificare_url_contiene("Pizza")
        self.avanti()
        self.verificare_url_contiene("Colosseo")
```

（意大利语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/italian_test_1.py">examples/translations/italian_test_1.py</a>。）

<a id="sb_sf_15"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 15. 带日语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为日语。下面是一个示例：

```python
from seleniumbase.translate.japanese import セレニウムテストケース
セレニウムテストケース.main(__name__, __file__)

class 私のテストクラス(セレニウムテストケース):
    def test_例1(self):
        self.を開く("https://ja.wikipedia.org/wiki/")
        self.テキストを確認する("ウィキペディア")
        self.要素を確認する('[title*="ウィキペディアへようこそ"]')
        self.JS入力('input[name="search"]', "アニメ")
        self.クリックして("#searchform button")
        self.テキストを確認する("アニメ", "#firstHeading")
        self.JS入力('input[name="search"]', "寿司")
        self.クリックして("#searchform button")
        self.テキストを確認する("寿司", "#firstHeading")
        self.要素を確認する('img[src*="Various_sushi"]')
        self.JS入力("#searchInput", "レゴランド・ジャパン")
        self.クリックして("#searchform button")
        self.要素を確認する('img[src*="LEGOLAND_JAPAN"]')
        self.リンクテキストを確認する("名古屋城")
        self.リンクテキストをクリックします("テーマパーク")
        self.テキストを確認する("テーマパーク", "#firstHeading")
```

（日语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/japanese_test_1.py">examples/translations/japanese_test_1.py</a>。）

<a id="sb_sf_16"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 16. 带韩语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为韩语。下面是一个示例：

```python
from seleniumbase.translate.korean import 셀레늄_테스트_케이스
셀레늄_테스트_케이스.main(__name__, __file__)

class 테스트_클래스(셀레늄_테스트_케이스):
    def test_실시예_1(self):
        self.열기("https://ko.wikipedia.org/wiki/")
        self.텍스트_확인("위키백과")
        self.요소_확인('[title="위키백과:소개"]')
        self.JS_입력("#searchform input", "김치")
        self.클릭("#searchform button")
        self.텍스트_확인("김치", "#firstHeading")
        self.요소_확인('img[src*="Various_kimchi.jpg"]')
        self.링크_텍스트_확인("한국 요리")
        self.JS_입력("#searchform input", "비빔밥")
        self.클릭("#searchform button")
        self.텍스트_확인("비빔밥", "#firstHeading")
        self.요소_확인('img[src*="Dolsot-bibimbap.jpg"]')
        self.링크_텍스트를_클릭합니다("돌솥비빔밥")
        self.텍스트_확인("돌솥비빔밥", "#firstHeading")
```

（韩语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/korean_test_1.py">examples/translations/korean_test_1.py</a>。）

<a id="sb_sf_17"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 17. 带葡萄牙语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为葡萄牙语。下面是一个示例：

```python
from seleniumbase.translate.portuguese import CasoDeTeste
CasoDeTeste.main(__name__, __file__)

class MinhaClasseDeTeste(CasoDeTeste):
    def test_exemplo_1(self):
        self.abrir("https://pt.wikipedia.org/wiki/")
        self.verificar_texto("Wikipédia")
        self.verificar_elemento('[title="Língua portuguesa"]')
        self.digitar("#searchform input", "João Pessoa")
        self.clique("#searchform button")
        self.verificar_texto("João Pessoa", "#firstHeading")
        self.verificar_elemento('img[alt*="João Pessoa"]')
        self.digitar("#searchform input", "Florianópolis")
        self.clique("#searchform button")
        self.verificar_texto("Florianópolis", "h1#firstHeading")
        self.verificar_elemento('td:contains("Avenida Beira-Mar")')
        self.voltar()
        self.verificar_url_contém("João_Pessoa")
        self.atualizar_a_página()
        self.js_digitar("#searchform input", "Teatro Amazonas")
        self.clique("#searchform button")
        self.verificar_texto("Teatro Amazonas", "#firstHeading")
        self.verificar_texto_do_link("Festival Amazonas de Ópera")
```

（葡萄牙语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/portuguese_test_1.py">examples/translations/portuguese_test_1.py</a>。）

<a id="sb_sf_18"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 18. 带俄语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为俄语。下面是一个示例：

```python
from seleniumbase.translate.russian import ТестНаСелен
ТестНаСелен.main(__name__, __file__)

class МойТестовыйКласс(ТестНаСелен):
    def test_пример_1(self):
        self.открыть("https://ru.wikipedia.org/wiki/")
        self.подтвердить_элемент('[title="Русский язык"]')
        self.подтвердить_текст("Википедия", "div.main-wikimedia-header")
        self.введите("#searchInput", "МГУ")
        self.нажмите("#searchButton")
        self.подтвердить_текст("университет", "#firstHeading")
        self.подтвердить_элемент('img[alt*="Главное здание МГУ"]')
        self.введите("#searchInput", "приключения Шурика")
        self.нажмите("#searchButton")
        self.подтвердить_текст("Операция «Ы» и другие приключения Шурика")
        self.подтвердить_элемент('img[alt="Постер фильма"]')
        self.назад()
        self.подтвердить_URL_содержит("университет")
        self.вперед()
        self.подтвердить_URL_содержит("Шурика")
```

（俄语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/russian_test_1.py">examples/translations/russian_test_1.py</a>。）

<a id="sb_sf_19"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 19. 带西班牙语翻译的 BaseCase</h2>

这种格式与继承 <code translate="no">BaseCase</code> 的英文版类似，但导入语句不同，方法名也已被翻译为西班牙语。下面是一个示例：

```python
from seleniumbase.translate.spanish import CasoDePrueba
CasoDePrueba.main(__name__, __file__)

class MiClaseDePrueba(CasoDePrueba):
    def test_ejemplo_1(self):
        self.abrir("https://es.wikipedia.org/wiki/")
        self.verificar_texto("Wikipedia")
        self.verificar_elemento('[title="Wikipedia:Bienvenidos"]')
        self.escriba('[name="search"]', "Parque de Atracciones Tibidabo")
        self.haga_clic('button:contains("Buscar")')
        self.verificar_texto("Tibidabo", "#firstHeading")
        self.verificar_elemento('img[src*="Tibidabo"]')
        self.escriba('input[name="search"]', "Palma de Mallorca")
        self.haga_clic('button:contains("Buscar")')
        self.verificar_texto("Palma de Mallorca", "#firstHeading")
        self.verificar_elemento('img[src*="Palma"]')
        self.volver()
        self.verificar_url_contiene("Tibidabo")
        self.adelante()
        self.verificar_url_contiene("Mallorca")
```

（西班牙语用例可参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/translations/spanish_test_1.py">examples/translations/spanish_test_1.py</a>。）

<a id="sb_sf_20"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 20. 配合 "behave" BDD 运行器的 Gherkin 语法</h2>

借助 [Behave 的 BDD Gherkin 格式](https://behave.readthedocs.io/en/stable/gherkin.html)，你可以用自然语言来编写测试，并使用 SeleniumBase 的方法。Behave 测试通过在命令行调用 ``behave`` 来运行，这需要按照特定的目录结构准备一些专用文件。下面是该结构的一个示例：

```zsh
features/
├── __init__.py
├── behave.ini
├── environment.py
├── feature_file.feature
└── steps/
    ├── __init__.py
    ├── imported.py
    └── step_file.py
```

一个 ``*.feature`` 文件可能长这样：

```gherkin
Feature: SeleniumBase scenarios for the RealWorld App

  Scenario: Verify RealWorld App (log in / sign out)
    Given Open "seleniumbase.io/realworld/login"
    And Clear Session Storage
    When Type "demo_user" into "#username"
    And Type "secret_pass" into "#password"
    And Do MFA "GAXG2MTEOR3DMMDG" into "#totpcode"
    Then Assert exact text "Welcome!" in "h1"
    And Highlight "img#image1"
    And Click 'a:contains("This Page")'
    And Save screenshot to logs
    When Click link "Sign out"
    Then Assert element 'a:contains("Sign in")'
    And Assert text "You have been signed out!"
```

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/behave_bdd/features/realworld.feature">examples/behave_bdd/features/realworld.feature</a>）

测试要正常工作，还需要 ``environment.py`` 文件。其内容如下：

```python
from seleniumbase import BaseCase
from seleniumbase.behave import behave_sb
behave_sb.set_base_class(BaseCase)  # 接收一个 BaseCase 子类
from seleniumbase.behave.behave_sb import before_all  # noqa
from seleniumbase.behave.behave_sb import before_feature  # noqa
from seleniumbase.behave.behave_sb import before_scenario  # noqa
from seleniumbase.behave.behave_sb import before_step  # noqa
from seleniumbase.behave.behave_sb import after_step  # noqa
from seleniumbase.behave.behave_sb import after_scenario  # noqa
from seleniumbase.behave.behave_sb import after_feature  # noqa
from seleniumbase.behave.behave_sb import after_all  # noqa
```

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/behave_bdd/features/environment.py">examples/behave_bdd/features/environment.py</a>）

在该文件中，你可以用 ``BaseCase``（或其子类）作为继承的基类。

为了让你的 ``behave`` 测试能够使用 SeleniumBase 的 Behave 步骤，你可以创建一个 ``imported.py`` 文件，其内容为以下一行：

```python
from seleniumbase.behave import steps  # noqa
```

这样你就可以在 ``*.feature`` 文件中使用类似下面这样的语句：

```gherkin
Feature: SeleniumBase scenarios for the RealWorld App

  Scenario: Verify RealWorld App (log in / sign out)
    Given Open "seleniumbase.io/realworld/login"
    And Clear Session Storage
    When Type "demo_user" into "#username"
    And Type "secret_pass" into "#password"
    And Do MFA "GAXG2MTEOR3DMMDG" into "#totpcode"
    Then Assert exact text "Welcome!" in "h1"
    And Highlight "img#image1"
    And Click 'a:contains("This Page")'
    And Save screenshot to logs
```

你也可以创建自己的步骤文件（例如 ``step_file.py``）：

```python
from behave import step

@step("Open the Swag Labs Login Page")
def go_to_swag_labs(context):
    sb = context.sb
    sb.open("https://www.saucedemo.com")
    sb.clear_local_storage()

@step("Login to Swag Labs with {user}")
def login_to_swag_labs(context, user):
    sb = context.sb
    sb.type("#user-name", user)
    sb.type("#password", "secret_sauce\n")
```

（更多信息请参阅 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/behave_bdd/ReadMe.md">SeleniumBase Behave BDD ReadMe</a>。）

<a id="sb_sf_21"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 21. SeleniumBase SB（Python 上下文管理器）</h2>

该格式提供了一种纯 Python 的方式来使用 SeleniumBase，无需依赖测试运行器。可通过方法实例化或命令行传入选项。当将 <code translate="no">test</code> 选项设置为 <code translate="no">True</code>（或运行 <code translate="no">python --test</code>）时，将启用标准的测试日志记录，例如失败用例的截图与报告。所有常用的 SeleniumBase 选项（如自定义浏览器设置等）均可使用。以下是一些示例：

```python
from seleniumbase import SB

with SB() as sb:
    sb.open("seleniumbase.io/simple/login")
    sb.type("#username", "demo_user")
    sb.type("#password", "secret_pass")
    sb.click('a:contains("Sign in")')
    sb.assert_exact_text("Welcome!", "h1")
    sb.assert_element("img#image1")
    sb.highlight("#image1")
    sb.click_link("Sign out")
    sb.assert_text("signed out", "#top_message")
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_login_sb.py">examples/raw_login_sb.py</a>。）

下面是另一个使用 <code translate="no">test</code> 模式的示例：

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    sb.open("https://google.com/ncr")
    sb.type('[name="q"]', "SeleniumBase on GitHub\n")
    sb.highlight('a[href*="github.com/seleniumbase"]')
    sb.sleep(0.5)

with SB(test=True, rtf=True, demo=True) as sb:
    sb.open("seleniumbase.github.io/demo_page")
    sb.type("#myTextInput", "This is Automated")
    sb.assert_text("This is Automated", "#myTextInput")
    sb.assert_text("This Text is Green", "#pText")
    sb.click('button:contains("Click Me")')
    sb.assert_text("This Text is Purple", "#pText")
    sb.click("#checkBox1")
    sb.assert_element_not_visible("div#drop2 img#logo")
    sb.drag_and_drop("img#logo", "div#drop2")
    sb.assert_element("div#drop2 img#logo")
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_test_scripts.py">examples/raw_test_scripts.py</a>。）

下面是另一个示例，演示在 SeleniumBase SB 格式中使用 [CDP 模式](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/ReadMe.md)：

```python
from seleniumbase import SB

with SB(uc=True, test=True) as sb:
    url = "www.planetminecraft.com/account/sign_in/"
    sb.activate_cdp_mode(url)
    sb.sleep(2)
    sb.solve_captcha()
    sb.wait_for_element_absent("input[disabled]")
    sb.sleep(2)
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_planetmc.py">examples/cdp_mode/raw_planetmc.py</a>。）

<a id="sb_sf_22"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 22. Driver 管理器（通过上下文管理器）</h2>

这种纯 Python 格式可在 <code translate="no">with</code> 代码块中获得一个原始的 <code translate="no">webdriver</code> 实例。SeleniumBase Driver 管理器会自动确保你的 driver 与浏览器版本兼容，并允许通过方法参数或命令行充分自定义 driver 选项。当代码离开 <code translate="no">with</code> 代码块后，driver 会自动调用 <code translate="no">quit()</code>。以下是一些示例：

```python
"""DriverContext() 示例。（使用 "python" 运行）。"""
from seleniumbase import DriverContext

with DriverContext() as driver:
    driver.open("seleniumbase.io/")
    driver.highlight('img[alt="SeleniumBase"]', loops=6)

with DriverContext(browser="chrome", incognito=True) as driver:
    driver.open("seleniumbase.io/apps/calculator")
    driver.click('[id="4"]')
    driver.click('[id="2"]')
    driver.assert_text("42", "#output")
    driver.highlight("#output", loops=6)

with DriverContext() as driver:
    driver.open("seleniumbase.io/demo_page")
    driver.highlight("h2")
    driver.type("#myTextInput", "Automation")
    driver.click("#checkBox1")
    driver.highlight("img", loops=6)
```

（示例请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_driver_context.py">examples/raw_driver_context.py</a>。）

<a id="sb_sf_23"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 23. Driver 管理器（通过直接导入）</h2>

另一种使用纯 ``python`` 运行 Selenium 测试（而不是借助 ``pytest`` 或 ``pynose``）的方式就是使用此格式。它绕过了 [BaseCase](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/fixtures/base_case.py) 方法，但仍可通过管理器获得灵活的 driver。SeleniumBase 还提供了诸如 [page_actions.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/fixtures/page_actions.py) 之类的辅助文件，帮助你绕开不使用 ``BaseCase`` 时带来的某些限制。下面是一个示例：

```python
"""Driver() 示例。（使用 "python" 运行）。"""
from seleniumbase import Driver

driver = Driver()
try:
    driver.open("seleniumbase.io/demo_page")
    driver.highlight("h2")
    driver.type("#myTextInput", "Automation")
    driver.click("#checkBox1")
    driver.highlight("img", loops=6)
finally:
    driver.quit()

driver = Driver(browser="chrome", headless=False)
try:
    driver.open("seleniumbase.io/apps/calculator")
    driver.click('[id="4"]')
    driver.click('[id="2"]')
    driver.assert_text("42", "#output")
    driver.highlight("#output", loops=6)
finally:
    driver.quit()
```

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_driver_manager.py">examples/raw_driver_manager.py</a>）

下面展示了在使用 ``Driver()`` 格式时，[selenium-wire](https://github.com/wkeeling/selenium-wire) 集成的样子：

```python
from seleniumbase import Driver

driver = Driver(wire=True, headless=True)
try:
    driver.get("https://wikipedia.org")
    for request in driver.requests:
        print(request.url)
finally:
    driver.quit()
```

下面是另一个使用 ``Driver()`` 格式的 `selenium-wire` 示例：

```python
from seleniumbase import Driver

def intercept_response(request, response):
    print(request.headers)

driver = Driver(wire=True)
try:
    driver.response_interceptor = intercept_response
    driver.get("https://wikipedia.org")
finally:
    driver.quit()
```

下面是一个使用 ``Driver()`` 格式实现基本登录的示例：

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

（来自 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/raw_login_driver.py">examples/raw_login_driver.py</a>）

``Driver()`` 管理器格式几乎可以无缝替换任何 Python/Selenium 框架，因为它使用原始的 ``driver`` 实例来处理命令。``Driver()`` 方法以最优设置简化了 driver 管理工作，并支持通过多个参数进行配置。``Driver()`` 也接受命令行选项（例如 ``python --headless``），因此你无需直接修改测试代码即可使用不同设置。这些命令行选项仅在对应的方法参数未设置（或被设为 ``None``）时才会生效。

当使用 ``Driver()`` 格式时，如果你想在无头 Linux 环境下运行有头测试，可能需要自行启动一个虚拟显示。（详情请参见 https://github.com/mdmintz/sbVirtualDisplay 。）一个典型场景是使用带身份验证的代理，其通过运行时生成的 Chrome 扩展来配置。（注意：Chrome 的常规无头模式不支持扩展。）

<a id="sb_sf_24"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 24. 纯 CDP 模式（异步 API，无 Selenium）</h2>

该格式提供了一种纯 CDP 的 SeleniumBase 使用方式（无需 Selenium/WebDriver，也无需测试运行器），使用 <code>async</code>/<code>await</code> API。下面是一个示例：

```python
import asyncio
from seleniumbase import cdp_driver

async def main():
    url = "https://seleniumbase.io/simple/login"
    driver = await cdp_driver.start_async()
    page = await driver.get(url, lang="en")
    print(await page.get_title())
    await page.type("#username", "demo_user")
    await page.type("#password", "secret_pass")
    await page.click("#log-in")
    print(await page.get_title())
    element = await page.select("h1")
    assert element.text == "Welcome!"
    top_nav = await page.select("div.topnav")
    links = await top_nav.query_selector_all_async("a")
    for nav_item in links:
        print(nav_item.text)
    driver.stop()

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    loop.run_until_complete(main())
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_basic_async.py">examples/cdp_mode/raw_basic_async.py</a>。）

<a id="sb_sf_25"></a>
<h2><img src="https://seleniumbase.github.io/img/logo3b.png" title="SeleniumBase" width="32" /> 25. 纯 CDP 模式（同步 API，无 Selenium）</h2>

该格式提供了一种纯 CDP 的 SeleniumBase 使用方式（无需 Selenium/WebDriver，也无需测试运行器），使用扩展后的 <code>sb_cdp</code> 同步 API。下面是一个示例：

```python
from seleniumbase import sb_cdp

url = "https://seleniumbase.io/simple/login"
sb = sb_cdp.Chrome(url)
sb.type("#username", "demo_user")
sb.type("#password", "secret_pass")
sb.click('a:contains("Sign in")')
sb.assert_exact_text("Welcome!", "h1")
sb.assert_element("img#image1")
sb.highlight("#image1")
top_nav = sb.find_element("div.topnav")
links = top_nav.query_selector_all("a")
for nav_item in links:
    print(nav_item.text)
sb.click_link("Sign out")
sb.assert_text("signed out", "#top_message")
sb.driver.stop()
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_basic_cdp.py">examples/cdp_mode/raw_basic_cdp.py</a>。）

下面是一个纯 CDP 模式示例，演示绕过反爬检测从网站抓取数据：

```python
from seleniumbase import sb_cdp

def main():
    url = "https://www.priceline.com/"
    sb = sb_cdp.Chrome(url, lang="en")
    sb.sleep(2)
    sb.internalize_links()  # 不要在新标签页中打开链接
    sb.click("#link_header_nav_experiences")
    sb.sleep(3)
    sb.remove_elements("msm-cookie-banner")
    sb.sleep(1)
    location = "Amsterdam"
    where_to = 'div[data-automation*="experiences"] input'
    button = 'button[data-automation*="experiences-search"]'
    sb.wait_for_text("Where to?")
    sb.click(where_to)
    sb.press_keys(where_to, location)
    sb.sleep(1)
    sb.click(button)
    sb.sleep(2)
    sb.click_if_visible('button[aria-label="Close"]')
    sb.sleep(1)
    print(sb.get_title())
    print("************")
    for i in range(8):
        sb.scroll_down(50)
        sb.sleep(0.2)
    cards = sb.select_all('span[data-automation*="product-list-card"]')
    for card in cards:
        print("* %s" % card.text)
    sb.driver.stop()

if __name__ == "__main__":
    main()
```

（测试代码请参见 <a href="https://github.com/seleniumbase/SeleniumBase/blob/master/examples/cdp_mode/raw_cdp.py">examples/cdp_mode/raw_cdp.py</a>。）

--------

<h3 align="left"><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/sb_logo_10.png" title="SeleniumBase" width="280" /></a></h3>
