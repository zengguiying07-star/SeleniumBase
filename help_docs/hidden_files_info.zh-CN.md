<!-- SeleniumBase 文档 -->

## 在 macOS 上显示隐藏文件

根据 macOS 的设置，部分文件可能会在 Finder 窗口中被隐藏，例如 ``.gitignore``。

* 在较新版本的 macOS 上，可以在 Finder 窗口中执行下列操作来查看隐藏文件：

同时按下 **「Command」+「Shift」+「.」（句点）** 三个键。

（隐藏文件会以半透明方式出现在文件夹中。如果想再次将其隐藏，再按一次同样的「Command」+「Shift」+「.」（句点）组合即可。）

* 在较旧版本的 macOS 上，可在「终端」窗口中执行以下命令来显示隐藏文件，然后重新打开 Finder 窗口：

```zsh
defaults write com.apple.finder AppleShowAllFiles -bool true
```

更多相关信息可参考：<ul>
<li><a href="https://www.defaults-write.com/show-hidden-files-in-os-x-finder/">https://www.defaults-write.com/show-hidden-files-in-os-x-finder/</a></li>
<li><a href="https://www.macworld.co.uk/how-to/mac-software/hidden-files-mac-3520878/">https://www.macworld.co.uk/how-to/mac-software/hidden-files-mac-3520878/</a></li>
<li><a href="https://setapp.com/how-to/show-hidden-files-on-mac">https://setapp.com/how-to/show-hidden-files-on-mac</a></li>
</ul>
