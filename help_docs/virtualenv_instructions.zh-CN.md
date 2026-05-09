<!-- SeleniumBase Docs -->

## 虚拟环境教程

创建 **[Python 虚拟环境](https://packaging.python.org/guides/installing-using-pip-and-virtual-environments/#creating-a-virtual-environment)** 有多种方式。本教程介绍其中两种：

* ``venv`` 命令（<i>Python 3+ 自带</i>）。
* virtualenvwrapper 的 ``mkvirtualenv`` 命令。

``venv`` 会在运行命令的位置创建虚拟环境（<i>通常位于 Python 项目目录中</i>）。

``mkvirtualenv`` 会在统一的位置创建虚拟环境（<i>通常位于你的 home 目录中</i>）。

（[Python 软件基金会](https://www.python.org/psf/) 推荐使用 ``venv`` 来创建虚拟环境。）


<h3><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 方式一：使用 "venv"</h3>

> macOS/Linux 终端（``python3 -m venv ENV``）

```zsh
python3 -m venv sbase_env
source sbase_env/bin/activate
```

> Windows CMD 命令提示符（``py -m venv ENV``）：

```zsh
py -m venv sbase_env
call sbase_env\\Scripts\\activate
```

要退出虚拟环境，输入 ``deactivate``。

--------

<h3><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> 方式二：使用 virtualenvwrapper</h3>

> macOS/Linux 终端：

```zsh
python3 -m pip install virtualenvwrapper --force-reinstall
export WORKON_HOME=$HOME/.virtualenvs
source `which virtualenvwrapper.sh`
```

（*快捷方式*：在 SeleniumBase 顶层目录中运行 ``source virtualenv_install.sh`` 即可一键完成上述步骤。）

（如果你将 ``source `which virtualenvwrapper.sh` `` 加入到本地的 bash 文件中（macOS 的 ``~/.bash_profile`` 或 Linux 的 ``~/.bashrc``），那么每次打开新的命令行窗口时，``mkvirtualenv`` 等 virtualenvwrapper 命令都将可用。）

> Windows CMD 命令提示符：

```zsh
py -m pip install virtualenvwrapper-win --force-reinstall --user
```

（*快捷方式*：在 SeleniumBase 顶层目录中运行 ``win_virtualenv.bat`` 即可一键完成上述步骤。）


<h3>创建虚拟环境：</h3>

* ``mkvirtualenv ENV``：

```zsh
mkvirtualenv sbase_env
```

（如果你的机器上安装了多个版本的 Python，并希望虚拟环境使用特定的 Python 版本，请在 ``mkvirtualenv`` 命令后追加 ``--python=PATH_TO_PYTHON_EXE``，指向所要使用的 Python 可执行文件。）


<h3><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32" /> virtualenvwrapper 命令：</h3>

创建虚拟环境：

```zsh
mkvirtualenv sbase_env
```

退出虚拟环境：

```zsh
deactivate
```

回到某个虚拟环境：

```zsh
workon sbase_env
```

列出所有虚拟环境：

```zsh
workon
```

删除某个虚拟环境：

```zsh
rmvirtualenv sbase_env
```

--------

如果在虚拟环境中（*macOS 或 Linux*）``python`` 与 ``python3`` 的版本不一致，可使用以下命令同步版本：

```zsh
alias python=python3
```

（移除别名可使用：``unalias NAME``）

--------

要查看 ``python`` 的版本，使用：

```zsh
python --version
```

要查看 ``python`` 的路径（macOS/Linux），使用：

```zsh
which python
```

--------

> <i>[python-guide.org/en/latest/dev/virtualenvs](http://docs.python-guide.org/en/latest/dev/virtualenvs/) 提供了更多关于 Python 虚拟环境的信息。关于 VirtualEnv 与 VirtualEnvWrapper 的详细内容，请参阅 [http://virtualenv.readthedocs.org/en/latest/](http://virtualenv.readthedocs.org/en/latest/) 与 [http://virtualenvwrapper.readthedocs.org/en/latest/](http://virtualenvwrapper.readthedocs.org/en/latest/)。</i>
