<!-- SeleniumBase 文档 -->

## 常用 grep 命令

有几个非常实用的 **grep** 命令，可以帮助你在多个文件中查找和/或替换文本。示例：

#### 列出当前目录下所有包含 ``self.get_new_driver(`` 的文件，忽略 ".pyc" 文件：

``grep -rl "self.get_new_driver(" * --exclude=\*.pyc``
或
``grep -rl * -e "self.get_new_driver(" --exclude=\*.pyc``

如果只想搜索 ``.py`` 文件，使用 ``--include=\*.py``：

``grep -rl "self.get_new_driver(" * --include=\*.py``

--------

#### 在 Linux 上将当前目录下 Python 文件中所有的 "foo_abc" 替换为 "bar_xyz"：

``sed -i 's/foo_abc/bar_xyz/g' *.py``

#### 在 macOS 上将当前目录下 Python 文件中所有的 "foo_abc" 替换为 "bar_xyz"：

``sed -i '' 's/foo_abc/bar_xyz/g' *.py``

--------

#### 查找所有 chromedriver 进程（结合 ``ps`` 与 ``grep``）：

``ps -ef |grep chromedriver``

--------

#### 参考资料：
* https://stackoverflow.com/questions/16956810/how-do-i-find-all-files-containing-specific-text-on-linux
* https://stackoverflow.com/questions/11392478/how-to-replace-a-string-in-multiple-files-in-linux-command-line/20721292#20721292
