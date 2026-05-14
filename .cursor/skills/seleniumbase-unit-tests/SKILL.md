---
name: seleniumbase-unit-tests
description: 遵循 SeleniumBase 项目的单元测试流程，完成基于 pytest 的框架验证、Case Plans 用例计划编写和测试结束后的报告生成。用于新增、编辑、运行或调试单元测试，尤其适用于涉及 pytester、BaseCase、sb fixture、get_driver、dashboard、rerun 行为，或需要为测试补充 case_plans Markdown 测试计划、生成 HTML 测试报告的场景。
---

# SeleniumBase 单元测试

## 用途

当处理 SeleniumBase 框架验证测试或为测试编写 Case Plans 用例计划时使用此 Skill。这些测试用于验证 pytest 插件、`BaseCase`、`sb` fixture、浏览器启动器、框架辅助工具、dashboard 输出和 rerun 行为。

## 项目背景

- 单元测试目录是 `examples/unit_tests`。
- 当前验证入口是 `examples/unit_tests/verify_framework.py`。
- 该目录的 README 将这些测试描述为 SeleniumBase 的 pytest 专用基础验证测试。
- 根目录 pytest 默认配置定义在 `pytest.ini` 中，并同步体现在 `pyproject.toml`。
- 在 Windows 上，验证文件使用 `--chs`；在其它平台上使用 `--headless`。

## 运行命令

在仓库根目录运行：

```bash
python examples/unit_tests/verify_framework.py
```

等价的直接 pytest 运行方式：

```bash
pytest examples/unit_tests/verify_framework.py -v -s
```

运行单个验证测试：

```bash
pytest examples/unit_tests/verify_framework.py::test_basecase -v -s
```

预览 pytest 可发现的测试：

```bash
pytest examples/unit_tests/verify_framework.py --co -q
```

## 测试报告

测试执行结束后，应根据本次运行范围生成可查看的测试报告。优先使用 pytest-html 输出独立 HTML 报告：

```bash
pytest <test_path_or_node> -v -s --html=reports/<report_name>.html --self-contained-html
```

报告生成规则：

1. 在仓库根目录下使用 `reports/` 存放测试报告；目录不存在时先创建。
2. `<report_name>` 使用测试对象或功能名命名，例如 `svip_points_mall_sort.html`。
3. 如果需要 SeleniumBase dashboard 视图，再追加 `--dashboard`；dashboard 仅在需要查看 SeleniumBase 聚合面板时使用。
4. 测试失败时保留 `latest_logs/`，并在回复中说明 HTML 报告和失败日志目录。
5. 测试通过时，在最终回复中说明执行命令、通过结果和报告路径。

## 测试编写模式

新增框架验证测试时：

1. 优先使用 `pytester.makepyfile()` 创建小型、隔离的测试模块。
2. 当需要通过 `result.matchreport("test_name")` 断言单个测试报告时，使用 `pytester.inline_run(...)`。
3. 当需要验证 `--reruns` 等 CLI 结果时，使用 `pytester.runpytest(...)`。
4. 将平台相关的 `headless` 变量传入嵌套 pytest 运行。
5. 明确断言结果：passed、failed、skipped、xfailed、xpassed，以及需要时的 rerun 计数。
6. 保持生成的测试自包含；使用 `data:text/html,...` 页面，避免依赖外部网络页面。

## SeleniumBase 模式

沿用现有验证风格：

- `from seleniumbase import BaseCase` 用于基于类的 SeleniumBase 测试。
- `def test_name(sb): ...` 用于 `sb` pytest fixture。
- 仅在测试需要动态获取 fixture 时使用 `request.getfixturevalue("sb")`；手动获取后需要调用 `sb.tearDown()`。
- `from seleniumbase import get_driver` 用于原始浏览器启动器检查。
- `from seleniumbase import js_utils, page_actions` 用于底层框架辅助工具检查。

对于原始 driver 测试，始终在 `finally` 代码块中退出 driver。

## 预期断言

使用以下结果检查：

```python
assert result.matchreport("test_name").passed
assert result.matchreport("test_name").failed
assert result.matchreport("test_name").skipped
```

对于聚合结果检查，使用 `verify_framework.py` 中的本地 `assert_outcomes()` 辅助函数；如果需要新的结果类型，再扩展该函数。

## 用例计划

为测试编写 Case Plan 时，在测试文件同级或测试目录下创建 `case_plans/` 目录。单个用例计划文件使用这个命名模式：

```text
<test_file>.<ClassName>.<test_method>.md
```

文件内容使用 Markdown 表格，开头写完整 pytest 节点：

```markdown
``test_file.py::ClassName::test_method``
---
| # | 步骤描述 | 预期结果 |
| - | ---------------- | --------------- |
| 1 | 执行操作 1 | 验证操作 1 |
| 2 | 执行操作 2 | 验证操作 2 |
```

编写规则：

1. 每一行只描述一个清晰的用户动作或验证动作。
2. 步骤描述写“做什么”，预期结果写“看到什么/断言什么”。
3. 同一步内需要换行时使用 `<br />`。
4. 需要留空的单元格写一个空格，例如 `| |`。
5. 保持 `|`、`-` 和空格格式正确，确保 Markdown 表格能渲染。
6. 用例计划应和自动化测试覆盖的真实流程一致，不写尚未实现或不准备验证的步骤。

已有 Case Plans 可通过 `case_summary.md` 汇总；汇总来源是各测试目录下的 `case_plans/` 文件夹。使用 `sbase caseplans` 时，可以像 pytest 一样用路径、`-k` 或 `-m` 限定要显示的测试。

## 调试指引

- 从失败测试对应的精确 pytest 命令开始。
- 添加 `-s` 以保留控制台输出。
- 当 skip 或 xfail 原因重要时，使用 `--rs`。
- 仅在验证 dashboard 行为时使用 `--dashboard`。
- 仅在验证重试行为时使用 `--reruns=N`。
- 在 Windows 上保留现有 `--chs` 行为，因为浏览器启动器检查依赖它。

## 完成前检查

- 运行本次修改涉及的精确单元测试。
- 生成本次运行对应的 HTML 测试报告，并确认报告文件已写入 `reports/`。
- 如果改动影响共享辅助函数或平台行为，运行完整的 `examples/unit_tests/verify_framework.py`。
- 适用时检查已编辑测试或 Skill 文件的 lint。
