<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> SeleniumBase Commander 🎖️</h2>

🎖️ <b translate="no">SeleniumBase Commander</b> 让你通过桌面图形界面运行 <code translate="no">pytest</code> 脚本。<br>

🎖️ 启动方式：执行 ``sbase commander`` 或 ``sbase gui``：

```zsh
sbase gui
* Starting the SeleniumBase Commander Desktop App...
```

<img src="https://seleniumbase.github.io/cdn/img/sbase_commander_wide.png" title="SeleniumBase Commander" width="600">

🎖️ <b translate="no">SeleniumBase Commander</b> 加载的测试集合，与下列命令收集到的测试一致：

```zsh
pytest --co -q
```

🎖️ 你可以通过传入额外参数来定制要加载的测试：

```zsh
sbase commander [OPTIONAL PATH or TEST FILE]
sbase gui [OPTIONAL PATH or TEST FILE]
```

🎖️ 下面是定制测试收集的示例：

```zsh
sbase gui
sbase gui -k agent
sbase gui -m marker2
sbase gui test_suite.py
sbase gui offline_examples/
```

🎖️ 启动后，你可以进一步选择要运行哪些测试以及使用哪些设置。界面提供了多种控件用于切换设置、模式以及 SeleniumBase 专属的 pytest 命令行选项；你也可以设置一些没有可视化开关的额外选项。准备好以指定选项运行所选测试后，点击 <code translate="no">Run Selected Tests</code> 按钮即可。

--------

<h3><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 其它 SeleniumBase Commander：</h3>

* 🐝🎖️ [SeleniumBase Behave GUI / Commander](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/behave_gui.md)

<a href="https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/behave_gui.md"><img src="https://seleniumbase.github.io/cdn/img/sbase_behave_gui_wide_5.png" title="SeleniumBase Behave GUI" width="400"></a>

--------

<div>想了解更多关于 SeleniumBase 的内容，请访问文档站点：</div>
<a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20%20SeleniumBase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a>

<div>所有代码都在 GitHub 上：</div>
<a href="https://github.com/seleniumbase/SeleniumBase">
<img src="https://img.shields.io/badge/✅%20💛%20View%20Code-on%20GitHub%20🌎%20🚀-02A79E.svg" alt="SeleniumBase on GitHub" /></a>
