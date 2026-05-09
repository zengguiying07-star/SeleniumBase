<!-- SeleniumBase 文档 -->

<h2><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"> 录制器模式 🔴/⏺️</h2>

<!-- YouTube View --><a href="https://www.youtube.com/watch?v=eKN5nq7YbdM"><img src="http://img.youtube.com/vi/eKN5nq7YbdM/0.jpg" title="SeleniumBase on YouTube" width="285" /></a>
<!-- GitHub Only --><p>（<b><a href="https://www.youtube.com/watch?v=eKN5nq7YbdM">在 YouTube 观看教程</a></b>）</p>

🔴 <b>SeleniumBase 录制器模式</b>让你能够录制浏览器操作并将其导出为测试自动化脚本。<br>

<img src="https://seleniumbase.github.io/cdn/img/sb_recorder_notification.png" title="SeleniumBase" width="380">

⏺️ 录制器模式可以从命令行界面或录制器桌面应用中启动。

⏺️ 要从命令行界面创建一段新的录制，可以使用 ``sbase mkrec``、``sbase codegen`` 或 ``sbase record``：

```zsh
sbase mkrec TEST_NAME.py --url=URL
```

如果该文件已经存在，会报错。如果未提供 URL，则会从一个空白页面开始，你需要先导航到某个页面，录制器才会激活。（录制器只会捕获以 ``https``、``http`` 或 ``file`` 开头的 URL 上发生的事件。）上面的命令会运行一个空测试，并停在断点处，便于你为录制器执行手动浏览器操作。录制完成后，在命令行中输入 "``c``" 并按 ``[ENTER]`` 即可从断点处继续。测试完成后，会在 ``./recordings`` 文件夹中自动生成一个名为 ``TEST_NAME_rec.py`` 的文件。该文件随后会被复制回原文件夹，并以你指定的名称命名。（你可以在上面的命令中加入 ``--edge`` 来使用 Edge 而不是 Chrome 运行；对于带显示界面的 Linux 机器，加上 ``--gui`` 可以避免 Linux 默认的无头模式。）

示例：

```zsh
sbase mkrec new_test.py --url=wikipedia.org

* RECORDING initialized: new_test.py

pytest new_test.py --rec -q -s --url=wikipedia.org

>>>>>>>>>>>>>>>>>> PDB set_trace >>>>>>>>>>>>>>>>>

> PATH_TO_YOUR_CURRENT_DIRECTORY/new_test.py(9)
   .
   5         def test_recording(self):
   6             if self.recorder_ext:
   7                 # When done recording actions,
   8                 # type "c", and press [Enter].
   9  ->             breakpoint()
 return None
(Pdb+) c

>>>>>>>>>>>>>>>>>> PDB continue >>>>>>>>>>>>>>>>>>

>>> RECORDING SAVED as: recordings/new_test_rec.py
**************************************************

*** RECORDING COPIED to: new_test.py
```

🔴 你也可以从录制器桌面应用启动录制器模式：

```zsh
sbase recorder
* Starting the SeleniumBase Recorder Desktop App...
```

<img src="https://seleniumbase.github.io/cdn/img/recorder_desktop_2.png" title="SeleniumBase" width="340">

⏺️ 在录制过程中，你可以按 ``[ESC]`` 键暂停录制器。要恢复录制，可以按 ``[~`]`` 键，在大多数键盘上它就位于 ``[ESC]`` 键正下方。

⏺️ 录制器模式中还有两种额外的子模式：「断言元素模式（Assert Element Mode）」和「断言文本模式（Assert Text Mode）」。要切换到「断言元素模式」，请按 ``[^]`` 键（在标准 QWERTY 键盘上为 SHIFT+6）：边框会变为紫色，此时你可以点击页面元素以从测试中对其进行断言。要切换到「断言文本模式」，请按 ``[&]`` 键（在标准 QWERTY 键盘上为 SHIFT+7）：边框会变为青色，此时你可以点击元素以从测试中断言其文本。

⏺️ 在使用这两种特殊的断言模式时，某些操作（例如点击链接）将不再产生效果。这样你就可以在不离开当前页面的情况下对元素进行断言。要在不触发默认「点击」行为的情况下为按钮添加断言，可以在按钮上按下鼠标左键，然后在其他地方松开（这能避免触发已检测到的点击事件，同时仍然记录下断言）。要返回原始的录制器模式，请按 ``[SHIFT]`` 或 ``[BACKSPACE]`` 之外的任意键（例如：按 ``[CONTROL]`` 等）。按一次 ``[ESC]`` 可以离开断言模式，但再按一次会停止录制器。

⏺️ 为了更灵活地使用，``sbase mkrec`` 命令可以拆分为四个独立的命令：

```zsh
sbase mkfile TEST_NAME.py --rec

pytest TEST_NAME.py --rec -q -s

sbase print ./recordings/TEST_NAME_rec.py -n

cp ./recordings/TEST_NAME_rec.py ./TEST_NAME.py
```

第一条命令创建一个带断点的样板测试；第二条命令在录制器激活的状态下运行该测试；第三条命令将完成后的测试打印到控制台；第四条命令用完成后的测试替换最初的样板代码。如果你只是在试用录制器，可以根据需要多次运行第二条命令，它会覆盖之前保存到 ``./recordings/TEST_NAME_rec.py`` 的录制结果。（注意：必须使用 ``-s`` 才能允许断点，除非你已经存在一个设置了该项的 ``pytest.ini`` 文件。``-q`` 是可选的，用于精简 ``pytest`` 的控制台输出。）

⏺️ 你也可以使用录制器为已有的测试添加代码。为此，需要先在代码中插入一个断点，以便手动执行浏览器操作：

```python
breakpoint()
```

接下来你就可以使用 ``pytest`` 运行你的测试，它会停在断点处，等待你添加操作：（在命令行按 ``c`` 然后按 ``ENTER`` 可从断点继续。）

```zsh
pytest TEST_NAME.py --rec -s
```

⏺️ 你也可以通过添加 ``--trace`` 这个 ``pytest`` 命令行选项，让测试在开始时就停在一个断点处：（这在没有任何 ``pdb`` 断点的情况下运行录制器模式时非常有用。）

```zsh
pytest TEST_NAME.py --trace --rec -s
```

⏺️ 测试完成后，会在 ``./recordings`` 文件夹中自动生成一个名为 ``TEST_NAME_rec.py`` 的文件，它包含了测试执行的操作以及你手动添加的操作。

⏺️ 下面是一段录制完成后的命令行通知：

```zsh
>>> RECORDING SAVED as: recordings/TEST_NAME_rec.py
***************************************************
```

⏺️ 当从同一个 Python 模块中运行更多测试时，新的录制会被追加到第一次测试创建的文件中：

```zsh
>>> RECORDING ADDED to: recordings/TEST_NAME_rec.py
***************************************************
```

⏺️ 录制器模式的工作原理是：把你录制的操作保存到浏览器的 sessionStorage 中，然后 SeleniumBase 从浏览器的 sessionStorage 读取原始数据，并据此生成一份完整的测试。请记住：sessionStorage 仅在浏览器标签页停留在同一域名/源（domain/origin）时存在。（一旦离开该域名/源，该标签页的 sessionStorage 就会消失。）为了弥补这一点，在录制器模式下，跳转到不同域名/源网页的链接会自动为你打开一个新的标签页。

⏺️ 此外，如果目标域名/源与当前 URL 不同，SeleniumBase 的 <code>self.open(URL)</code> 方法在录制器模式下也会为你打开一个新标签页。如果你需要在同一标签页中导航到不同的域名/源，请先调用 <code>self.save_recorded_actions()</code>，它会保存已录制的数据以备后用。当一次录制测试完成后，SeleniumBase 会扫描所有已打开浏览器标签页的 sessionStorage 数据，以生成完整的脚本。

⏺️ 除了使用 <code>--rec</code> 命令行参数来激活录制器模式外，你也可以在测试中调用 <code>self.activate_recorder()</code>。但这种方式只对始终停留在同一 URL 的测试有用，因为标准的录制器模式作为一个 Chrome 扩展运行，会跟随浏览器持续生效。（而这种方式只在调用它的页面上生效。）

⏺️ （注意，<b>同一域名/源</b>不等同于<b>同一 URL</b>。例如：<a href="https://xkcd.com/353/" target="_blank">https://xkcd.com/353</a> 和 <a href="https://xkcd.com/1537/" target="_blank">https://xkcd.com/1537</a> 是两个不同的 URL，但它们具有<b>相同的域名/源</b>。这意味着两个 URL 共享同一个 sessionStorage，并且数据变化会持久化到同一域名/源下的不同 URL。如果你想在测试中获取某个网站的源（origin），只需调用：<code>self.get_origin()</code>，它会返回浏览器控制台中 <code>window.location.origin</code> 的值。）

⏺️ 在录制后的测试中，你可能会看到 <code>self.open_if_not_url(URL)</code> 方法，它会在浏览器当前不在指定 URL 时打开该 URL。当录制器检测到某个浏览器操作改变了当前 URL 时，SeleniumBase 会在录制脚本中使用此方法。该方法可以避免不必要的页面加载，并显示测试在某个浏览器操作后访问的页面。

⏺️ 通过使用 <code>sbase recorder --ee</code> 启动录制器应用，你可以通过按 {<code>SHIFT</code>+<code>ESC</code>} 来结束录制，而不必按常规方式从 <code>breakpoint()</code> 处输入 <code>c</code> 然后按 <code>Enter</code> 来结束录制。这两个键不需要同时按下，但 <code>SHIFT</code> 必须紧接着在 <code>ESC</code> 之前按下。

⏺️ 使用 <code>sbase recorder --uc</code> 可以在启用 UC Mode 的情况下启动录制器应用。（驱动会从 Chrome 断开连接，但录制器扩展仍会捕获浏览器操作。）

--------

<div>想要了解更多关于 SeleniumBase 的内容，请访问文档站点：</div>
<a href="https://seleniumbase.io">
<img src="https://img.shields.io/badge/docs-%20%20SeleniumBase.io-11BBDD.svg" alt="SeleniumBase.io Docs" /></a>

<div>所有代码都在 GitHub 上：</div>
<a href="https://github.com/seleniumbase/SeleniumBase">
<img src="https://img.shields.io/badge/✅%20💛%20View%20Code-on%20GitHub%20🌎%20🚀-02A79E.svg" alt="SeleniumBase on GitHub" /></a>
