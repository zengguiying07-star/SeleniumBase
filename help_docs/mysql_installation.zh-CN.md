<!-- SeleniumBase 文档 -->

## MySQL 安装说明


### [MySQL](http://www.mysql.com/) （可选）

（注意：如果你不打算使用 SeleniumBase 的 MySQL 数据库特性，可以跳过本节。）

--------

### GitHub Actions Ubuntu Linux MySQL 配置：

```zsh
sudo /etc/init.d/mysql start
mysql -e 'CREATE DATABASE IF NOT EXISTS test_db;' -uroot -proot
wget https://raw.githubusercontent.com/seleniumbase/SeleniumBase/master/seleniumbase/core/create_db_tables.sql
sudo mysql -h 127.0.0.1 -uroot -proot test_db < create_db_tables.sql
sudo mysql -e 'ALTER USER "root"@"localhost" IDENTIFIED BY "test";' -uroot -proot
sudo service mysql restart
```

让 SeleniumBase 测试将结果写入 MySQL 数据库：

```zsh
pytest --with-db_reporting
```

查询 MySQL 数据库中的结果：

```zsh
mysql -e 'select test_address,browser,state,start_time,runtime from test_db.test_run_data;' -uroot -ptest
```

--------

### 标准 Ubuntu Linux MySQL 配置：

```zsh
sudo apt update
sudo apt install mysql-server
sudo mysql_secure_installation
sudo mysql -e 'CREATE DATABASE IF NOT EXISTS test_db;'
sudo mysql -h 127.0.0.1 -u root test_db < seleniumbase/core/create_db_tables.sql
sudo service mysql restart
```

将密码从 `root` 修改为 `test`：

```zsh
mysqladmin -u root -p'root' password 'test'
sudo service mysql restart
```

### macOS MySQL 配置：

```zsh
brew install mysql
```

然后启动 MySQL 服务：

```zsh
brew services start mysql
```

（继续按下方的步骤完成数据库配置。）

### Windows MySQL 配置：

[在此下载 MySQL](http://dev.mysql.com/downloads/windows/)
按 MySQL 下载页面给出的步骤进行安装。

（继续按下方的步骤完成数据库配置。）

### 访问你的 MySQL 数据库：

如果想用可视化工具更方便地管理 MySQL，[可以试试 MySQL Workbench](http://dev.mysql.com/downloads/workbench/)。

### 准备 MySQL 数据库：

使用 [create_db_tables.sql](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/core/create_db_tables.sql) 文件创建用于存储测试数据的所需表。

### 为 SeleniumBase 配置 MySQL 数据库：

更新 [settings.py](https://github.com/seleniumbase/SeleniumBase/blob/master/seleniumbase/config/settings.py) 文件，填入你的 MySQL 数据库凭证，这样测试运行时就可以将结果写入数据库。

### 让 SeleniumBase 测试写入你的 MySQL 数据库：

在命令行中加入 ``--with-db_reporting`` 参数即可让测试将结果写入 MySQL 数据库。示例：

```zsh
pytest --with-db_reporting
```
