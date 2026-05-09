<!-- SeleniumBase Docs -->

<a id="language_tests"></a>

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 🌏 多语言翻译测试 🈺</h2>

<b>SeleniumBase</b> 支持以下 10 种语言：<i>英语</i>、<i>中文</i>、<i>荷兰语</i>、<i>法语</i>、<i>意大利语</i>、<i>日语</i>、<i>韩语</i>、<i>葡萄牙语</i>、<i>俄语</i>、<i>西班牙语</i>。（示例可在 <a href="https://github.com/seleniumbase/SeleniumBase/tree/master/examples/translations">SeleniumBase/examples/translations</a> 目录下找到）

多语言测试与其他测试一样，均通过 **pytest** 运行。测试方法与所支持语言之间是一一映射的关系。下面是一个翻译后的测试示例：

```python
# Chinese Translation
from seleniumbase.translate.chinese import 硒测试用例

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
```

下面是另一个示例：

```python
# Japanese Translation
from seleniumbase.translate.japanese import セレニウムテストケース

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
```

<a id="translation_api"></a>
<h2><img src="https://seleniumbase.io/img/logo6.png" title="SeleniumBase" width="32" /> 翻译 API 🈺</h2>

你可以通过 SeleniumBase 的控制台脚本接口，将任意测试中的方法名从一种语言有选择地翻译为另一种语言。此外，Python 文件顶部的 ``import`` 行也会被替换为新的 ``BaseCase``。例如：将测试翻译为葡萄牙语时，``BaseCase`` 会变成 ``CasoDeTeste``。

```zsh
seleniumbase translate
```

```zsh
* Usage:
seleniumbase translate [SB_FILE.py] [LANGUAGE] [ACTION]

* Languages:
``--en`` / ``--English``  |  ``--zh`` / ``--Chinese``
``--nl`` / ``--Dutch``    |  ``--fr`` / ``--French``
``--it`` / ``--Italian``  |  ``--ja`` / ``--Japanese``
``--ko`` / ``--Korean``   |  ``--pt`` / ``--Portuguese``
``--ru`` / ``--Russian``  |  ``--es`` / ``--Spanish``

* Actions:
``-p`` / ``--print``  (将翻译输出打印到屏幕)
``-o`` / ``--overwrite``  (覆盖被翻译的文件)
``-c`` / ``--copy``  (将翻译结果复制到一个新的 ``.py`` 文件)

* Options:
``-n``  (使用 Print 动作时附带行号)

* Examples:
将 test_1.py 翻译为中文，仅打印输出：
>>> seleniumbase translate test_1.py --zh  -p
将 test_2.py 翻译为葡萄牙语，并覆盖原文件：
>>> seleniumbase translate test_2.py --pt  -o
将 test_3.py 翻译为荷兰语，并复制为新文件：
>>> seleniumbase translate test_3.py --nl  -c

* Output:
将一个 SeleniumBase Python 文件翻译为指定的语言。
方法调用与 ``import`` 行会被相应替换。
必须同时指定一种语言和一个动作。
``-p`` 动作可以与另一个动作组合使用。
当使用 ``-c`` (或 ``--copy``) 时，新文件名会在原文件名后追加一个下划线，
再加上目标语言的两位字母代码。
（例如：使用 ``-c`` 将 ``test_1.py`` 翻译为日语，
将会生成名为 ``test_1_ja.py`` 的新文件。）
```

--------

<h3 align="left"><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/cdn/img/super_logo_m.png" title="SeleniumBase" width="280" /></a></h3>
