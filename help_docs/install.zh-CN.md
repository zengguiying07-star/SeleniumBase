<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> SeleniumBase 安装</h2>

<h4>如果直接从 <a href="https://pypi.python.org/pypi/seleniumbase">PyPI</a>（Python 软件包索引）安装 <code>seleniumbase</code>，使用：</h4>

```zsh
pip install seleniumbase
```

<h4>升级已通过 PyPI 安装的 <code>seleniumbase</code>：</h4>

```zsh
pip install -U seleniumbase
```

<h4>如果通过 Git 克隆来安装 <code>seleniumbase</code>，使用：</h4>

```zsh
git clone https://github.com/seleniumbase/SeleniumBase.git
cd SeleniumBase/
pip install .
```

<h4>以可编辑模式（development mode）安装：</h4>

```zsh
git clone https://github.com/seleniumbase/SeleniumBase.git
cd SeleniumBase/
pip install -e .
```

<h4>升级已通过 GitHub 源码安装的 <code>seleniumbase</code>：</h4>

```zsh
git pull  # 拉取最新版本
pip install -e .  # 或者 "pip install ."
```

<h4>从某个 <a href="https://github.com/seleniumbase/SeleniumBase">GitHub 分支</a> 安装 <code>seleniumbase</code>，使用：</h4>

```zsh
pip install git+https://github.com/seleniumbase/SeleniumBase.git@master#egg=seleniumbase
```

<h3><code>pip install</code> 可定制：</h3>

* （加 ``--upgrade`` 或 ``-U`` 升级 SeleniumBase。）
* （加 ``--force-reinstall`` 强制升级间接依赖库。）

（如果你没有使用虚拟环境，并且安装时遇到错误，可能需要在 ``pip`` 命令上加 ``--user``。）

--------

[<img src="https://seleniumbase.github.io/cdn/img/sb_logo_10t.png" title="SeleniumBase" width="290" />](https://github.com/seleniumbase/SeleniumBase/)
