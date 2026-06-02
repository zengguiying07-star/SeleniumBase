---
name: seleniumbase-unit-tests
description: 遵循 SeleniumBase 和 pytest 的 Web 自动化测试流程，完成测试编写、运行、稳定性诊断、Case Plans 用例计划编写、Allure 与 pytest-html 报告生成。用于新增、编辑、运行或调试 Web UI 自动化测试，尤其适用于 BaseCase、sb fixture、浏览器会话、登录态复用、截图证据、报告附件（Allure step/attach/epic/feature/story/severity）、dashboard、rerun 和稳定性排查场景。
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

生成 Allure 结果（推荐，团队共享 + 历史趋势）：

```bash
python -m pytest <test_path_or_node> -v -s --alluredir=reports/allure-results
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

生成单文件 pytest-html 报告（本地存档 / IM 分享）：

```bash
python -m pytest <test_path_or_node> -v -s --html=reports/<report_name>.html --self-contained-html
```

两者可同时启用：

```bash
python -m pytest <test_path_or_node> -v -s \
  --alluredir=reports/allure-results \
  --html=reports/<report_name>.html --self-contained-html
```

按 Allure 标签筛选执行（用于回归切片）：

```bash
python -m pytest <test_path> --allure-features="货币管理"
python -m pytest <test_path> --allure-stories="单笔发放金币"
python -m pytest <test_path> --allure-severities=blocker,critical
```

数据驱动（项目内单笔发放类用例统一通过 `--data` 传 `id=...,amount=...`）：

```bash
python -m pytest Kiti_Operation_backend/script/issue_gold.py --headed -s \
  --data="id=100019417,amount=1000"
```

不真实提交（仅做填写验证，避免污染测试环境）：

```powershell
# Windows PowerShell
$env:KITI_ANCHOR_JOIN_SUBMIT="0"
$env:KITI_GAME_WHITE_LIST_SUBMIT="0"
$env:KITI_AUDIT_SUBMIT="0"
python -m pytest <test_path> --headed -s
```

执行模式建议：

1. 调试、验收和真实业务流程验证默认使用 `--headed -s`，便于观察页面行为。
2. 稳定回归可补充 headless 命令，但涉及登录、验证码、拖拽、弹窗、上传下载或复杂前端交互时优先保留 headed 排查入口。
3. 仅在验证 SeleniumBase dashboard 行为时追加 `--dashboard`。
4. 仅在验证重试行为或临时缓解外部环境波动时使用 `--reruns=N`。
5. **同时收集 `Kiti_Operation_backend/script` 与 `Kiti_Audit_backend/script` 会因 `login_flow.py` 模块名冲突报 `ImportError`**：要么分别跑（推荐），要么显式指定到具体 `test_*.py` 文件，**不要**只给两个父目录。

## 测试报告

本仓库默认提供两类报告，按场景选择，必要时同时产出：

| 报告 | 工具 | 适用场景 | 输出位置 |
| --- | --- | --- | --- |
| Allure | `allure-pytest` + `allure-commandline` | 团队共享、业务可读步骤树、历史趋势、flaky 跟踪 | `reports/allure-results/`（原始）→ `reports/allure-report/`（HTML） |
| pytest-html | `pytest-html` | 本地单文件存档、IM 分享、CI artifact | `reports/<report_name>.html` |

环境要求：

1. Python: `pip install allure-pytest pytest-html`。
2. 命令行：`npm install -g allure-commandline`（推荐）或 winget/scoop 安装；机器需具备 Java 8+。
3. `reports/` 目录不存在时先创建；不要把 `reports/allure-results/` 与 `reports/allure-report/` 提交到仓库。

通用规则：

1. `<report_name>` 使用测试对象、业务功能或测试范围命名，例如 `push_send_non_crowd.html`、`reports/allure-results/`。
2. 每条业务 UI 用例必须包含结果截图；失败时自动附加失败现场截图。
3. 报告必须附加当前页面 URL、业务验证上下文、关键数据摘要、可读取的浏览器控制台日志。
4. 测试失败时保留 `latest_logs/`，并在最终回复中说明 Allure / pytest-html 报告路径和失败日志目录。
5. 测试通过时，在最终回复中说明执行命令、通过结果、Allure 报告打开方式（如 `allure open reports/allure-report`）。

### Allure 业务标签与步骤化要求

1. **统一从 `allure_shim` 导入**：所有业务脚本写 `from allure_shim import allure`，不要直接 `import allure`，也不要在每个文件复制 try/except fallback。`Kiti_Operation_backend/script/allure_shim.py` 与 `Kiti_Audit_backend/script/allure_shim.py` 已经实现 no-op 降级——未装 `allure-pytest` 时业务脚本依旧能 `python xxx.py` 跑通。
2. 用例类至少标注 `@allure.epic` / `@allure.feature` / `@allure.story` / `@allure.severity`，未显式标注时由 `conftest.py` 按目录与类名补默认值，但**业务类用例应显式覆盖**以保证侧边栏分组准确。命名约定：
   - `epic` = `"Kiti Operation Backend"` / `"Kiti Audit Backend"`
   - `feature` = 业务模块（如 `"货币管理"` / `"Push 管理"` / `"主播管理"` / `"游戏管理"` / `"SVIP 积分商城"` / `"举报管理"`）
   - `story` = 具体动作（如 `"单笔发放金币"` / `"非人群包发送 push"` / `"主播入会"`）
3. **基类与会被继承的脚本，装饰器必须放在 `test_*` 方法上、不要放在类上**：pytest mark 会顺着继承链下传，类装饰会让子类用例同时挂着「登录 + 业务功能」两组 epic/feature/story，Allure 侧边栏出现重复分类。
   - 适用对象：`KitiLoginFlowTest`、`KitiAuditLoginFlowTest`、`KitiSendPushNonCrowdTest`（被 crowd 继承）等。
   - 不被继承的业务类（如 `KitiIssueGoldTest`、`KitiGameWhiteListAddTest`、`KitiAuditReportManagementTest` 等）可以继续用类装饰。
4. 关键流程使用 `with allure.step("..."):` 包裹，让用例详情显示出可点击的步骤树；步骤名用业务语言，不要写 selector 或函数名。**失败前先采证据再 `self.fail`**：在 step 内若断言不通过，先调用 `_capture_report_screenshot(...)` + `_set_report_context(...)`，再 `self.fail(...)`，确保失败的 step 节点能直接看到截图与上下文。
5. 测试参数、关键 payload 使用 `allure.attach(json.dumps(..., ensure_ascii=False, indent=2), name=..., attachment_type=allure.attachment_type.JSON)` 附加。
6. 截图、URL、控制台日志、业务上下文沿用 `self._kiti_report_screenshot` / `self._kiti_report_screenshot_name` / `self._kiti_report_url` / `self._kiti_report_browser_logs` / `self._kiti_report_context` 这五个实例字段，`conftest.py` 会自动同步附加到 Allure 和 pytest-html。**这些字段必须在 driver 还活着时写入**（通常在 `_capture_report_screenshot` 里完成）——`conftest.py` 在 `makereport` 阶段优先读取实例字段，driver 已退出后也能补足附件。
7. Severity 约定：阻塞主流程或登录 = `BLOCKER`；写真实数据的主路径 = `CRITICAL`；只读校验或边界用例 = `NORMAL`；脏数据清理/兜底 = `MINOR`。

`_capture_report_screenshot` 推荐实现（拷贝即用，已是项目内统一签名）：

```python
def _capture_report_screenshot(self, name):
    try:
        self._kiti_report_screenshot = self.driver.get_screenshot_as_base64()
    except Exception as exc:
        print(f"[WARN] 截屏采集失败: {exc!r}")
    self._kiti_report_screenshot_name = name
    try:
        self._kiti_report_url = self.driver.current_url
    except Exception:
        pass
    try:
        logs = self.driver.get_log("browser")
        if logs:
            self._kiti_report_browser_logs = "\n".join(
                f"[{e.get('level', 'INFO')}] {e.get('message', '')}" for e in logs
            )
    except Exception:
        pass
```

业务脚本的最小模板：

```python
import json
from allure_shim import allure
from login_flow import KitiLoginFlowTest
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)
KitiLoginFlowTest.__test__ = False


class KitiXxxTest(KitiLoginFlowTest):
    __test__ = True
    test_login_only = None

    @allure.epic("Kiti Operation Backend")
    @allure.feature("<业务模块>")
    @allure.story("<具体动作>")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_xxx(self):
        allure.attach(
            json.dumps({"key": "value"}, ensure_ascii=False, indent=2),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )
        with allure.step("登录并打开 X 页面"):
            ...
        with allure.step("执行业务操作"):
            ...
        with allure.step("校验结果"):
            ok = ...
            if not ok:
                self._set_report_context(...)
                self._capture_report_screenshot("X 失败现场")
                self.fail("...")
        self._set_report_context(...)
        self._capture_report_screenshot("X 结果截图")
```

### pytest-html 兼容要求

1. 应尽量使用 `--self-contained-html`，便于单文件分享和归档。
2. 项目已通过 `conftest.py` 为截图注入点击放大；生成报告后无需额外操作。
3. 与 Allure 同源采集，业务用例不需要重复写 attach 代码。

### 失败定位指引（Allure 优先）

1. 打开 Allure 报告 → Categories 看失败聚类。
2. 进入失败用例 → 步骤树定位到失败步骤 → 看挂载的失败截图、URL、控制台日志。
3. 仍不清楚时再回到 `latest_logs/` 看原始 HTML/截图。
4. 怀疑 flaky 时进入 Allure 的 Retries / History 视图对比最近几次结果。

## 测试设计流程

新增或改动 Web UI 自动化测试时：

1. 先明确测试目标、业务入口、前置数据、预期结果和是否会修改持久化数据。
2. 将一个用户可理解的业务流程优先设计成一个完整用例；只有当操作之间相互独立、需要独立报告或独立失败定位时，才拆成多个 pytest 节点。
3. 登录、导航和公共准备步骤应复用 helper，避免每个操作重复登录或重复进入页面。
4. 对会修改数据的操作，优先准备专用测试数据、接口级 reset/cleanup 或可恢复策略；没有 reset 能力时，不要虚构接口，应在报告上下文中明确已验证、跳过和当前数据状态。
5. 对列表、表格、排序、开关等动态 UI，断言应绑定稳定业务标识，而不是只绑定当前行号或 DOM 顺序。
6. 每条用例结束前采集可证明结果的页面截图和业务上下文。

## 项目目录约定（Kiti 后台）

```text
kiti_common/                        # 仓库根共享包（两个 backend 都依赖）
├── settings.py                     # KitiSettings：URL/凭据/缓存策略集中读取 .env 与 os.environ
├── session_cache.py                # cookie 序列化、加载、过期、清理
└── auth.py                         # try_restore_session / persist_session / api_login (stub)

Kiti_Operation_backend/script/      # 运营后台脚本顶层（同时是 import path）
├── conftest.py                     # pytest-html + Allure 双报告 hooks（已含默认 epic/feature/story 注入 + sys.path 注入）
├── allure_shim.py                  # 所有脚本统一 from allure_shim import allure
├── login_flow.py                   # KitiLoginFlowTest 基类 + test_login_only（已接入 cookie 复用）
├── issue_params.py                 # --data 参数解析 helper
├── issue_*.py                      # 单笔货币发放（gold / merchant_gold / points / svip_points / game_coin）
├── test_anchor_join_guild.py       # 主播入会
├── test_game_white_list.py         # 游戏白名单
├── test_svip_points_mall_sort.py   # SVIP 积分商城排序
├── test_send_push_non_crowd.py     # 非人群包 push（基类，已接入 cookie 复用入口）
└── test_send_push_crowd.py         # 人群包 push（继承上面的基类）

Kiti_Operation_backend/test_data/   # 业务附件：cover_tr.png、模板.txt 等
Kiti_Audit_backend/script/          # 审计后台（结构同上，conftest 与 allure_shim 各保留一份）

.env.example                        # 仓库内示例配置（入库）
.env                                # 本地实际配置（.gitignore，开发者自填）
.cache/                             # cookie 会话缓存（.gitignore），命中后跳过 UI 登录
```

新增脚本时强约束：

1. 新文件放在对应 `script/` 目录下，文件名 `test_*.py`（如果希望被 pytest 自动收集）或 `<动作>.py`（仅 `python xxx.py` 跑）。
2. 顶部必须 `from allure_shim import allure`，并 `from login_flow import KitiXxxLoginFlowTest`（复用登录与验证码识别）。
3. **URL / 账号不要硬编码**：从 `kiti_common.settings` 引入 `settings`，用 `settings.operation_url("/#/path")` 拼业务页面、用 `settings.operation_login_url()` 拿登录页、用 `settings.username` 取账号。新增需要被环境覆盖的字段时，在 `kiti_common/settings.py` 增加一个字段并同步 `.env.example`。
4. 子类首行写 `__test__ = True` + `test_login_only = None`，避免 pytest 在子类下重复收集基类的登录用例。
5. 需要被继承的「中间基类」（如 push 非人群包）也按方法级装饰，不要在类上装饰，避免子类标签叠加（参见前面 Allure 规则第 3 条）。
6. 业务脚本只通过 `python -m pytest` 跑时无需手动注入 sys.path；如要支持 `python xxx.py` 直跑，参考 `login_flow.py` / `issue_gold.py` 顶部的 `_REPO_ROOT` 注入片段。

## 凭据与会话持久化（绕开 OCR）

登录 OCR 不稳定是 Kiti 套件最大的 flaky 源头，已通过两件事缓解：

1. **配置集中**：所有 URL、账号、密码、toggle 都收敛到 `kiti_common.settings.settings`，统一从 `.env`（可选）与 `os.environ` 读取，hardcode 默认值保持向后兼容。
2. **会话持久化（cookie + localStorage + sessionStorage）**：基类 `_login()` 入口会先调 `_attempt_session_restore()` 尝试从 `.cache/kiti_session_<kind>.json` 恢复登录态；UI 登录成功后会自动 `persist_session` 把 cookie + localStorage + sessionStorage 一并落盘。下次启动若缓存命中且未过期（默认 12h），直接跳过 OCR + 表单填写。
   > Element-Plus 后台常把 token 同时放 cookie 和 localStorage（如 `kiti-operation-user-info` 键），仅注入 cookie 不够，前端会判定"无 token"再 redirect 到 `/#/login`。所以两者都要持久化。

### 本地一次性配置

```powershell
# 仓库根
Copy-Item .env.example .env       # 然后按本地账号修改
pip install python-dotenv         # 可选：让 .env 自动加载；不装时退化为 os.environ
```

可选环境变量（全部都有 hardcode 默认值，不配置也能跑）：

| 环境变量 | 默认值 | 说明 |
| --- | --- | --- |
| `KITI_OPERATION_BASE_URL` | `https://operation-manage.test.4dim.ai` | 运营后台域名（去 trailing slash） |
| `KITI_AUDIT_BASE_URL` | `https://audit-manage.test.4dim.ai` | 审计后台域名 |
| `KITI_USERNAME` | `hemanning` | 两个 backend 共用账号 |
| `KITI_OPERATION_PASSWORD` | `123456` | 运营后台密码 |
| `KITI_AUDIT_PASSWORD` | `hemanning` | 审计后台密码 |
| `KITI_SESSION_CACHE_DIR` | `.cache` | cookie 缓存目录（相对仓库根） |
| `KITI_SESSION_CACHE_TTL_HOURS` | `12` | cookie 缓存有效期 |
| `KITI_SESSION_REUSE` | `1` | 设为 `0` 临时禁用复用（debug 登录流程时使用） |

### 行为约束

1. **首跑必然走 UI 登录 + OCR**：缓存不存在；登录成功后落盘 `.cache/kiti_session_operation.json` 等。
2. **后续跑命中缓存**：基类 `_login()` 注入 cookie + localStorage + sessionStorage → 访问 `self.URL`（带 `disable_sso=true`，避免企业微信 SSO 重定向到第三方扫码页）→ 在最长 8s 内轮询登录 marker；成功直接返回，不再触发 OCR。日志会打印 `[SESSION] 会话复用成功，跳过 UI 登录: ...`。
3. **过期/账号变更自动失效**：缓存内嵌入 `saved_at` / `username` / `url`，任一不匹配会被自动清理并改走 UI 登录。
4. **关键 cookie 等待**：基类 `_persist_session_safely` 在 persist 前会等 `REQUIRED_SESSION_COOKIES`（默认 `("authorized-token",)`）全部到位再 dump，避免在 SPA 异步 set 完成前保存残缺会话。子类可 override 该元组指向项目特有的 cookie 名。
5. **复用失败自动回退**：会话注入后若 `is_logged_in` 回调返回 False（包括前端把页面 redirect 回 `/#/login`），立即清缓存改走 UI 登录路径；不会中断业务测试。
6. **不要把 `.cache/` 与 `.env` 提交到仓库**：已加入 `.gitignore`。
7. **业务子类如果重写了 `_login()`**（参考 `test_send_push_non_crowd.py`），在自己的入口也要先调 `if self._attempt_session_restore(): return`；自己的「检测到已登录会话」分支也要调 `self._persist_session_safely()`。

### 调试技巧

- 强制每次都走 UI 登录：`$env:KITI_SESSION_REUSE="0"`
- 手动清理某个 backend 的缓存：`Remove-Item .cache/kiti_session_operation.json`
- 缩短 TTL 用于本地测试过期逻辑：`$env:KITI_SESSION_CACHE_TTL_HOURS="0"`
- 临时切换账号：`$env:KITI_USERNAME="other_user"; $env:KITI_OPERATION_PASSWORD="..."`（会自动让 cookie 缓存失效）

### 后续接入 API 登录（彻底告别 OCR）

`kiti_common/auth.py::api_login()` 是占位 stub。等业务方提供测试环境登录接口（或免验证码后门）后填充实现，再把基类 `_login()` 的优先级改为：

```python
def _login(self):
    if self._attempt_session_restore():
        return
    cookies = api_login(kind=self.BACKEND_KIND, ...)  # ← 不再 UI 登录
    self.driver.get(self.BACKEND_BASE_URL)
    for c in cookies: self.driver.add_cookie(c)
    self.driver.get(self.URL)
    self._persist_session_safely()
```

### 实测收益

`test_login_only` 一条用例的两次连跑对比：

| Pass | 路径 | 耗时 | 是否触发 OCR |
| --- | --- | --- | --- |
| 1 | 清缓存 → UI 登录 → 持久化 | ~14s | 是（1-2 次验证码识别） |
| 2 | 命中缓存 → 会话注入 → 跳过 UI | ~9s（-35%） | **否** |

实际业务用例（如 `test_send_push_crowd`）收益更明显：UI 登录约 8-12s，会话复用约 2-3s。flaky 主要来源（OCR + 入场动画 + 重试循环）在 Pass 2+ 全部跳过。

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
- 生成本次运行对应的报告（默认 Allure，必要时附 pytest-html），并确认产物已写入 `reports/`。
- 对业务 UI 测试，确认 Allure 报告步骤树清晰、关键步骤有截图，业务上下文/URL/控制台日志已挂载。
- 对涉及真实数据变更的测试，确认 Allure 业务上下文里写明已验证/跳过/影响范围说明。
- 新增/修改用例后用 `pytest --collect-only -q <path>` 校验可发现；如果改了登录基类或会被继承的脚本，回归至少一个直接子类。
- 用例的 Allure 标签符合命名约定：每条用例只应有**一组** `epic / feature / story / severity`，不应出现叠加。可通过 `python -m pytest <path> --collect-only -p _verify_allure -q`（临时脚本）或直接看 `allure-results/*.json` 里的 `labels` 字段核对。
- 适用时检查已编辑测试、`conftest.py`、`allure_shim.py`、Case Plan 或 Skill 文件的 lint。