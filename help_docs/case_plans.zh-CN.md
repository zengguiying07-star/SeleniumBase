<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> SeleniumBase 用例计划 🗂️</h2>

<img src="https://seleniumbase.github.io/cdn/img/cp/sb_case_plans.png" title="SeleniumBase Case Plans Summary" width="625">

🗂️ <b>SeleniumBase 用例计划（Case Plans）</b>是一款测试用例管理软件，使用 Markdown 表格直接在 GitHub（以及其他支持 Markdown 格式的源代码管理系统）中展示测试计划。

🗂️ ``case_summary.md`` 文件由仓库中各 ``case_plans/`` 文件夹下的单个用例计划生成。（请参阅下方示例，了解用例汇总（Case Summary）文件的样式。）

--------

> **``case_summary.md`` 文件示例：**

<h2>已有用例计划汇总</h2>

|   |    |   |
| - | -: | - |
| 🔵 | 8 | 包含自定义表格的用例计划 |
| ⭕ | 2 | 使用样板代码的用例计划 |
| 🚧 | 1 | 缺少表格的用例计划 |

--------

<h3>🔎 （点击行展开） 🔍</h3>

<details>
<summary> 🔵 <code><b>basic_test.py::MyTestClass::test_basics</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 使用 ``standard_user`` 登录 https://www.saucedemo.com 。 | 登录成功。 |
| 2 | 点击 ``Backpack`` 的 ``ADD TO CART`` 按钮。 | 按钮文字变为 ``REMOVE``。 |
| 3 | 点击购物车图标。 | 购物车中可见 ``Backpack``。 |
| 4 | 从购物车中移除 ``Backpack``。 | 购物车中不再有 ``Backpack``。 |
| 5 | 从网站登出。 | 登出成功。 |

</details>

<details>
<summary> 🔵 <code><b>list_assert_test.py::MyTestClass::test_assert_list_of_elements</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 打开 https://seleniumbase.io/demo_page 。 | |
| 2 | 使用 ``self.assert_elements_present("head", "style", "script")`` 验证 HTML 中存在多个元素。 | 断言成功。 |
| 3 | 使用 ``self.assert_elements("h1", "h2", "h3")`` 验证多个元素可见。 | 断言成功。 |
| 4 | 使用 ``self.assert_elements(["#myDropdown", "#myButton", "#svgRect"])`` 验证多个元素可见。 | 断言成功。 |

</details>

<details>
<summary> ⭕ <code><b>locale_code_test.py::LocaleCodeTests::test_locale_code</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 执行操作 1 | 验证操作 1 |
| 2 | 执行操作 2 | 验证操作 2 |

</details>

<details>
<summary> 🔵 <code><b>my_first_test.py::MyTestClass::test_swag_labs</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 使用 ``standard_user`` 登录 https://www.saucedemo.com 。 | 登录成功。 |
| 2 | 点击 ``Backpack`` 的 ``ADD TO CART`` 按钮。 | 按钮文字变为 ``REMOVE``。 |
| 3 | 点击购物车图标。 | 购物车中可见 ``Backpack``。 |
| 4 | 点击 ``CHECKOUT`` 按钮。 <br /> 输入用户信息并点击 ``CONTINUE``。 | 在 ``CHECKOUT: OVERVIEW`` 页面的购物车中可见 ``Backpack``。 |
| 5 | 点击 ``FINISH`` 按钮。 | 出现 ``Thank You`` 消息和 ``Pony Express`` 配送 logo。 |
| 6 | 从网站登出。 | 登出成功。 |

</details>

<details>
<summary> ⭕ <code><b>proxy_test.py::ProxyTests::test_proxy</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 执行操作 1 | 验证操作 1 |
| 2 | 执行操作 2 | 验证操作 2 |

</details>

<details>
<summary> 🔵 <code><b>shadow_root_test.py::ShadowRootTest::test_shadow_root</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 打开 https://seleniumbase.io/other/shadow_dom 。 <br /> 点击每个标签页，并验证 Shadow Root 区块中的文本。 | 标签页 1 文本：``Content Panel 1`` <br /> 标签页 2 文本：``Content Panel 2`` <br /> 标签页 3 文本：``Content Panel 3`` |

</details>

🚧 <code><b>test_agent.py::UserAgentTests::test_user_agent</b></code>

<details>
<summary> 🔵 <code><b>test_calculator.py::CalculatorTests::test_6_times_7_plus_12_equals_54</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 打开 https://seleniumbase.io/apps/calculator 。 <br /> 执行以下计算：``6 × 7 + 12`` | 按下 ``=`` 后输出为 ``54`` |

</details>

<details>
<summary> 🔵 <code><b>test_demo_site.py::DemoSiteTests::test_demo_site</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 打开 https://seleniumbase.io/demo_page |  |
| 2 | 断言当前网页的标题。 <br /> 断言指定元素在页面上可见。 <br /> 断言某个文本子串出现在元素文本中。 | 断言均成功。 |
| 3 | 在不同文本框中输入文本然后进行验证。 | 断言均成功。 |
| 4 | 验证悬停下拉链接是否会改变页面文本。 | 断言成功。 |
| 5 | 验证按钮点击是否会改变页面上的文本。 | 断言成功。 |
| 6 | 验证页面上是否存在 SVG 元素。 | 断言成功。 |
| 7 | 验证滑块控件是否会更新进度条。 | 断言成功。 |
| 8 | 验证 "select" 选项是否会更新计量条。 | 断言成功。 |
| 9 | 断言 iFrame 内的元素。 | 断言成功。 |
| 10 | 断言 iFrame 内的文本。 | 断言成功。 |
| 11 | 验证点击单选按钮后其被选中。 | 断言成功。 |
| 12 | 验证点击空复选框后其被勾选。 | 断言成功。 |
| 13 | 验证一次调用即可点击多个元素。 | 断言均成功。 |
| 14 | 验证点击 iFrame 内的复选框后其被勾选。 | 断言均成功。 |
| 15 | 验证拖放（Drag and Drop）功能正常。 | 断言成功。 |
| 16 | 断言链接文本。 | 断言成功。 |
| 17 | 验证点击链接文本。 | 操作成功。 |
| 18 | 断言元素中的精确文本。 | 断言成功。 |
| 19 | 高亮一个页面元素。 | 操作成功。 |
| 20 | 验证演示模式正常工作。 | 断言成功。 |

</details>

<details>
<summary> 🔵 <code><b>test_login.py::SwagLabsLoginTests::test_swag_labs_login</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 使用 ``standard_user`` 登录 https://www.saucedemo.com 。 | 登录成功。 |
| 2 | 从网站登出。 | 登出成功。 |

</details>

<details>
<summary> 🔵 <code><b>test_mfa_login.py::TestMFALogin::test_mfa_login</b></code></summary>

| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 打开 https://seleniumbase.io/realworld/login <br /> 输入凭据并登录。 | 登录成功。 |
| 2 | 点击 ``This Page`` 按钮。 <br /> 将截图保存到日志中。 | |
| 3 | 点击退出登录 | 退出登录成功。 |

</details>

--------

🗂️ 在生成包含已有用例计划的 ``case_summary.md`` 文件之前，你需要先选择要为哪些已有测试创建样板用例计划。为此，你可以使用 SeleniumBase 用例计划图形界面：

```zsh
sbase caseplans
```

<img src="https://seleniumbase.github.io/cdn/img/cp/case_plan_boilerplate_gen.png" title="SeleniumBase Case Plans GUI" width="525">

🗂️ 启动用例计划图形界面后，选择需要用例计划的已有测试，然后点击：``Generate boilerplate Case Plans for selected tests missing them``。对于每一个尚未拥有用例计划文件的所选测试，都会生成一个用例计划文件。每个新的用例计划文件以默认的样板代码（含一个 Markdown 表格）开始。例如：

```zsh
``proxy_test.py::ProxyTests::test_proxy``
---
| # | Step Description | Expected Result |
| - | ---------------- | --------------- |
| 1 | Perform Action 1 | Verify Action 1 |
| 2 | Perform Action 2 | Verify Action 2 |

```

🗂️ 当渲染为 Markdown 表格时，效果如下：

``proxy_test.py::ProxyTests::test_proxy``
---
| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 执行操作 1 | 验证操作 1 |
| 2 | 执行操作 2 | 验证操作 2 |

🗂️ Markdown 表格非常灵活，但必须正确编写才能正常显示。要让 Markdown 表格被渲染出来，必须将竖线（``|``）、短横线（``-``）和空格放置在正确的位置。如果想在某一步内换行，请使用 ``<br />``。如果想留空一个步骤，请在两根竖线之间放一个空格，例如：``| |``。

🗂️ 下面是 [my_first_test.py](https://github.com/seleniumbase/SeleniumBase/blob/master/examples/my_first_test.py) 的用例计划示例：

``my_first_test.py::MyTestClass::test_swag_labs``
---
| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 使用 ``standard_user`` 登录 https://www.saucedemo.com 。 | 登录成功。 |
| 2 | 点击 ``Backpack`` 的 ``ADD TO CART`` 按钮。 | 按钮文字变为 ``REMOVE``。 |
| 3 | 点击购物车图标。 | 购物车中可见 ``Backpack``。 |
| 4 | 点击 ``CHECKOUT`` 按钮。 <br /> 输入用户信息并点击 ``CONTINUE``。 | 在 ``CHECKOUT: OVERVIEW`` 页面的购物车中可见 ``Backpack``。 |
| 5 | 点击 ``FINISH`` 按钮。 | 出现 ``Thank you`` 消息。 |
| 6 | 从网站登出。 | 登出成功。 |

🗂️ 创建一些用例计划之后，你可以使用用例计划图形界面中的 ``Generate Summary of existing Case Plans`` 按钮来生成用例计划汇总文件。

<img src="https://seleniumbase.github.io/cdn/img/cp/case_plan_summary_gen.png" title="SeleniumBase Case Plans GUI" width="550">

🗂️ 生成的用例计划汇总文件 ``case_summary.md`` 会创建在用例计划图形界面启动时所在的位置。这与单个用例计划样板文件生成的位置不同——后者位于 ``case_plans/`` 文件夹中。``case_plans/`` 文件夹会生成在测试所在的目录中，这意味着如果你的测试分布在多个文件夹中，那么也可能会有多个 ``case_plans/`` 文件夹。渲染后的 ``case_summary.md`` 文件可能如下所示：

<img src="https://seleniumbase.github.io/cdn/img/cp/case_plan_summary.png" title="SeleniumBase Case Plans Summary" width="550">

🗂️ 在调用 ``sbase caseplans`` 时，可以提供额外参数来限定列表中显示的测试。其测试发现规则与使用 ``pytest`` 时相同。例如：

```zsh
sbase caseplans
sbase caseplans -k agent
sbase caseplans -m marker2
sbase caseplans test_suite.py
sbase caseplans offline_examples/
```

--------

<div>想要了解更多关于 SeleniumBase 的内容，请访问文档站点：</div>
<a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20%20SeleniumBase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a>

<div>所有代码都在 GitHub 上：</div>
<a href="https://github.com/seleniumbase/SeleniumBase">
<img src="https://img.shields.io/badge/✅%20View%20Code-on%20GitHub%20🌎-02A79E.svg" alt="SeleniumBase on GitHub" /></a>
