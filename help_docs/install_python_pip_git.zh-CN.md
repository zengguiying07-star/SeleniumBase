<!-- SeleniumBase 文档 -->

## 安装 ``Git``、``Python`` 与 ``pip``

### [Git](http://www.git-scm.com)

你可以从 [此处下载 Git](http://git-scm.com/downloads)。

（<i>类似 [SourceTree](https://www.sourcetreeapp.com/) 或 [GitHub Desktop](https://desktop.github.com/) 这样的 Git 图形化工具能帮助你执行 Git 命令。</i>）

（你也可以不使用任何 git 相关命令，直接从 GitHub 下载 SeleniumBase。）

### [Python](https://www.python.org)

如果你的机器上还没有预装 Python，可以从 [https://www.python.org/downloads/](https://www.python.org/downloads/) 下载。

### [pip](https://en.wikipedia.org/wiki/Pip_%28package_manager%29)

**``pip`` 已经随 Python 一起提供！**（用于安装类似 ``seleniumbase`` 的软件包。）

⚠️ 如果你的 ``pip`` 安装出现问题，可以尝试：

```zsh
python -m ensurepip --default-pip
```

如果你现有的 pip 版本较旧，请升级到最新版本：

```zsh
python -m pip install --upgrade pip setuptools
```

在 CentOS 7 以及部分 Linux 版本上，可能需要使用 ``yum`` 安装 pip：

```zsh
yum -y update
yum -y install python-pip
```

如果获取 pip 时遇到困难，你可以 [在此获取 PIP](https://pip.pypa.io/en/latest/installation/)。

完成后，请确认 pip 的位置已加入到你的路径中：在 macOS/Linux 中是 ``$PATH``；（在 Windows 中是「系统环境变量」里的「系统变量」 ``Path``）。

你也可以通过以下命令获取（或修复）pip：

```zsh
curl https://bootstrap.pypa.io/get-pip.py | python
```

* （如果使用 pip 安装包时遇到 SSL 错误，请参考 [这篇 Stackoverflow 帖子](https://stackoverflow.com/questions/49768770/not-able-to-install-python-packages-ssl-tlsv1-alert-protocol-version)，它会告诉你执行上面那条命令。）

**让 Pip 与 Setuptools 保持最新：**

```zsh
python -m pip install -U pip setuptools
```

* （根据你的用户权限，如果不在 [Python 虚拟环境](https://github.com/seleniumbase/SeleniumBase/blob/master/help_docs/virtualenv_instructions.md) 中，可能需要在命令后加 ``--user``；在基于 UNIX 的系统上若安装时报错，可以使用「[sudo](https://en.wikipedia.org/wiki/Sudo)」。）
