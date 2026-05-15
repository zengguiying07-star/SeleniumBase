---
name: seleniumbase-unit-tests
description: 遵循 SeleniumBase 和 pytest 的 Web 自动化测试流程，完成测试编写、运行、稳定性诊断、Case Plans 用例计划编写和 pytest-html 报告生成。用于新增、编辑、运行或调试 Web UI 自动化测试，尤其适用于 BaseCase、sb fixture、浏览器会话、登录态复用、截图证据、报告附件、dashboard、rerun 和稳定性排查场景。
---

# SeleniumBase

## 用途

当处理 SeleniumBase Web UI 自动化测试或为测试编写 Case Plans 用例计划时使用此 Skill。目标是让测试具备清晰的业务验证步骤、稳定的定位和等待策略、可复现的执行命令，以及包含截图和诊断信息的 HTML 报告。

## 适用范围

- 基于 `seleniumbase.BaseCase` 的类测试。
- 基于 `sb` pytest fixture 的函数测试。
- 需要真实浏览器交互、登录态复用、页面操作、表单提交、表格/列表/开关/拖拽等 UI 行为验证的测试。
- 需要生成 pytest-html 报告、Case Plan、失败截图、当前 URL、浏览器日志或业务上下文的测试。
- 需要验证 SeleniumBase 框架行为时，也可使用 `pytester`、`get_driver`、`js_utils`、`page_actions` 等框架级能力。

## 执行命令

在仓库根目录运行测试文件：

```bash
python -m pytest <test_path> --headed -s
```

运行单个测试节点：

```bash
python -m pytest <test_path>::<ClassName>::<test_method> --headed -s
```

预览 pytest 可发现的测试：

```bash
python -m pytest <test_path> --co -q
```

生成独立 HTML 报告：

```bash
python -m pytest <test_path_or_node> -v -s --html=reports/<report_name>.html --self-contained-html
```

执行模式建议：

1. 调试、验收和真实业务流程验证默认使用 `--headed -s`，便于观察页面行为。
2. 稳定回归可补充 headless 命令，但涉及登录、验证码、拖拽、弹窗、上传下载或复杂前端交互时优先保留 headed 排查入口。
3. 仅在验证 SeleniumBase dashboard 行为时追加 `--dashboard`。
4. 仅在验证重试行为或临时缓解外部环境波动时使用 `--reruns=N`。

## 测试报告

测试执行结束后，应根据本次运行范围生成可查看的 pytest-html 报告。报告规则：

1. 在仓库根目录下使用 `reports/` 存放测试报告；目录不存在时先创建。
2. `<report_name>` 使用测试对象、业务功能或测试范围命名，例如 `checkout_flow.html`。
3. 报告应尽量使用 `--self-contained-html`，便于单文件分享和归档。
4. 每条业务 UI 用例应包含结果截图；失败时应自动附加失败现场截图。
5. 报告应尽量附加当前页面 URL、业务验证上下文、关键数据摘要和可读取的浏览器控制台日志。
6. 如项目有报告后处理能力，可为截图增加点击放大功能；生成报告后确认相关标记或脚本已写入 HTML。
7. 测试失败时保留 `latest_logs/`，并在最终回复中说明 HTML 报告路径和失败日志目录。
8. 测试通过时，在最终回复中说明执行命令、通过结果和报告路径。

## 测试设计流程

新增或改动 Web UI 自动化测试时：

1. 先明确测试目标、业务入口、前置数据、预期结果和是否会修改持久化数据。
2. 将一个用户可理解的业务流程优先设计成一个完整用例；只有当操作之间相互独立、需要独立报告或独立失败定位时，才拆成多个 pytest 节点。
3. 登录、导航和公共准备步骤应复用 helper，避免每个操作重复登录或重复进入页面。
4. 对会修改数据的操作，优先准备专用测试数据、接口级 reset/cleanup 或可恢复策略；没有 reset 能力时，不要虚构接口，应在报告上下文中明确已验证、跳过和当前数据状态。
5. 对列表、表格、排序、开关等动态 UI，断言应绑定稳定业务标识，而不是只绑定当前行号或 DOM 顺序。
6. 每条用例结束前采集可证明结果的页面截图和业务上下文。

## SeleniumBase 编写模式

沿用以下模式：

- `from seleniumbase import BaseCase` 用于基于类的 SeleniumBase 测试。
- `def test_name(sb): ...` 用于 `sb` pytest fixture。
- 仅在测试需要动态获取 fixture 时使用 `request.getfixturevalue("sb")`；手动获取后需要调用 `sb.tearDown()`。
- `from seleniumbase import get_driver` 用于原始浏览器启动器检查。
- `from seleniumbase import js_utils, page_actions` 用于底层框架辅助工具检查。

对于原始 driver 测试，始终在 `finally` 代码块中退出 driver。

## 稳定性约定

优先处理以下 Web 自动化稳定性问题：

1. 登录和会话：优先复用已登录会话；如页面停在首页、功能页或登录页之间，应先探测登录态标记，再决定是否重新登录。验证码登录不稳定时，建议改造为 API 登录、预置 cookie 或测试环境免验证码；UI 登录只保留专项验证。
2. 元素定位：优先使用稳定属性，例如 `data-testid`、`data-test`、`aria-label`、唯一业务 ID；没有稳定属性时，允许结合表头、可见文本、状态和相邻上下文定位，但要输出定位上下文。
3. 等待策略：页面跳转、列表加载、保存提交、开关状态变化、拖拽排序和弹窗关闭应等待明确状态变化、接口结果、成功/错误提示或 loading 结束；避免只依赖固定 sleep。
4. 数据隔离：对会修改真实数据的测试，优先使用专用账号、专用数据、幂等操作或恢复步骤。无法恢复时，应控制执行范围并在报告中标注影响。
5. 证据采集：失败时至少采集截图、URL、页面文本摘要、浏览器日志；通过时采集能证明业务结果的截图和关键上下文。
6. 断言质量：断言应验证业务结果，而不仅是“按钮可点击”或“没有报错”。例如排序应验证前后签名变化，开关应验证状态变化，提交应验证保存结果。

## 框架级验证

新增 SeleniumBase 框架验证测试时：

1. 优先使用 `pytester.makepyfile()` 创建小型、隔离的测试模块。
2. 当需要通过 `result.matchreport("test_name")` 断言单个测试报告时，使用 `pytester.inline_run(...)`。
3. 当需要验证 `--reruns` 等 CLI 结果时，使用 `pytester.runpytest(...)`。
4. 将平台相关的 `headless` 变量传入嵌套 pytest 运行。
5. 明确断言结果：passed、failed、skipped、xfailed、xpassed，以及需要时的 rerun 计数。
6. 保持生成的测试自包含；优先使用 `data:text/html,...` 页面，避免依赖外部网络页面。

示例断言：

```python
assert result.matchreport("test_name").passed
assert result.matchreport("test_name").failed
assert result.matchreport("test_name").skipped
```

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
- 添加 `-s` 保留控制台输出。
- 当 skip 或 xfail 原因重要时，使用 `--rs`。
- 首先查看 HTML 报告、截图、当前 URL、业务上下文和 `latest_logs/`。
- 区分测试脚本问题、测试数据问题、环境/登录问题和真实产品缺陷，不要用宽松断言掩盖失败。
- 修复后至少运行受影响的精确节点；如果改动公共 helper、登录、报告或等待策略，再运行相关完整流程。

## 完成前检查

- 运行本次修改涉及的精确测试或收集命令。
- 生成本次运行对应的 HTML 测试报告，并确认报告文件已写入 `reports/`。
- 对业务 UI 测试，确认报告包含截图证据和必要诊断信息。
- 对涉及真实数据变更的测试，确认报告中有已验证/跳过/影响范围说明。
- 适用时检查已编辑测试、conftest、Case Plan 或 Skill 文件的 lint。
