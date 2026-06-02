# Kiti 后台 Web 自动化测试

本仓库基于 SeleniumBase + pytest，为 Kiti 运营后台与审计后台提供 Web UI 自动化测试、Allure 报告、pytest-html 报告、登录态复用和业务流程验证能力。

当前重点不是维护一份上游 SeleniumBase 说明书，而是沉淀 Kiti 后台自动化的项目规范：如何配置环境、如何运行用例、如何生成报告、如何控制真实提交、如何扩展新脚本，以及如何排查不稳定的 Web UI 场景。

## 项目能力

- 覆盖 Kiti 运营后台与审计后台的核心 Web 流程。
- 支持 SeleniumBase `BaseCase` 风格用例。
- 支持 Allure 步骤树、业务标签、截图、URL、控制台日志和业务上下文附件。
- 支持 pytest-html 单文件报告，方便本地归档和 IM 分享。
- 支持 `.env` / 环境变量集中配置 URL、账号、密码、会话缓存和真实提交开关。
- 支持 cookie + localStorage + sessionStorage 登录态持久化，减少 UI 登录和验证码 OCR 带来的 flaky。
- 支持 `--data="id=...,amount=..."` 形式的数据驱动参数，主要用于单笔货币发放类脚本。

## 目录结构

```text
kiti_common/
├── settings.py              # URL / 凭据 / 会话缓存配置集中读取
├── session_cache.py         # 会话缓存保存、读取、过期和清理
└── auth.py                  # 会话恢复、持久化，预留 api_login stub

Kiti_Operation_backend/
├── script/
│   ├── conftest.py          # Allure + pytest-html 报告 hooks
│   ├── allure_shim.py       # Allure 可选依赖降级封装
│   ├── login_flow.py        # 运营后台登录基类，已接入会话复用
│   ├── issue_params.py      # --data 参数解析
│   ├── issue_gold.py        # 单笔发放金币
│   ├── issue_points.py      # 单笔发放积分
│   ├── issue_merchant_gold.py
│   ├── issue_svip_points.py
│   ├── issue_game_coin.py
│   ├── test_send_push_non_crowd.py
│   ├── test_send_push_crowd.py
│   ├── test_anchor_join_guild.py
│   ├── test_game_white_list.py
│   └── test_svip_points_mall_sort.py
└── test_data/               # 业务附件、模板、图片等测试数据

Kiti_Audit_backend/
└── script/
    ├── conftest.py
    ├── allure_shim.py
    ├── login_flow.py        # 审计后台登录基类
    └── test_report_management.py

reports/
├── allure-results/          # Allure 原始结果
└── allure-report/           # Allure HTML 报告

.env.example                 # 本地环境变量模板
.env                         # 本地真实配置，不提交
.cache/                      # 会话缓存和临时诊断文件，不提交
latest_logs/                 # SeleniumBase 失败现场日志，不提交
```

## 环境准备

建议使用 Python 3.11+。当前项目在 Python 3.13 环境下可运行。

安装 Python 依赖：

```powershell
python -m pip install -U pip
python -m pip install -e .
python -m pip install allure-pytest pytest-html python-dotenv ddddocr
```

安装 Allure 命令行：

```powershell
npm install -g allure-commandline
```

Allure 命令行需要本机具备 Java 运行环境。若只需要运行测试、不生成 HTML 报告，可以暂时不安装 Allure CLI。

## 本地配置

复制环境变量模板：

```powershell
Copy-Item .env.example .env
```

`.env` 已加入 `.gitignore`，用于保存本地 URL、账号、密码和执行开关。所有字段都有默认值，不配置也能跑，但推荐用 `.env` 显式管理。

常用配置：

```dotenv
KITI_OPERATION_BASE_URL=https://operation-manage.test.4dim.ai
KITI_AUDIT_BASE_URL=https://audit-manage.test.4dim.ai

KITI_OPERATION_LOGIN_PATH=/#/welcome?disable_sso=true
KITI_AUDIT_LOGIN_PATH=/#/login

KITI_USERNAME=<your_username>
KITI_OPERATION_PASSWORD=<your_operation_password>
KITI_AUDIT_PASSWORD=<your_audit_password>

KITI_SESSION_CACHE_DIR=.cache
KITI_SESSION_CACHE_TTL_HOURS=12
KITI_SESSION_REUSE=1
```

真实提交开关：

```dotenv
KITI_PUSH_SEND_SUBMIT=1
KITI_ANCHOR_JOIN_SUBMIT=1
KITI_GAME_WHITE_LIST_SUBMIT=1
KITI_AUDIT_SUBMIT=1
KITI_AUDIT_RESULT=已通过
```

涉及真实数据变更的用例，运行前必须确认提交开关、测试账号、测试数据和回滚方式。

## 会话复用

登录是本项目最大的稳定性成本，主要来自验证码 OCR、SSO 跳转和 SPA 首屏加载。项目已在登录基类中接入会话复用：

1. 首次运行走 UI 登录，成功后保存 cookie、localStorage、sessionStorage。
2. 后续运行优先从 `.cache/kiti_session_<kind>.json` 恢复会话。
3. 会话未过期且账号、URL 匹配时，直接跳过 UI 登录。
4. 会话失效时自动清理缓存，并回退 UI 登录。

调试登录时可以临时禁用复用：

```powershell
$env:KITI_SESSION_REUSE="0"
python -m pytest Kiti_Operation_backend/script/login_flow.py --headed -s
```

手动清理运营后台缓存：

```powershell
Remove-Item .cache/kiti_session_operation.json -ErrorAction SilentlyContinue
```

手动清理审计后台缓存：

```powershell
Remove-Item .cache/kiti_session_audit.json -ErrorAction SilentlyContinue
```

## 运行用例

在仓库根目录执行命令。

查看 pytest 是否能发现用例：

```powershell
python -m pytest Kiti_Operation_backend/script/issue_gold.py --collect-only -q
```

运行单个脚本：

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s
```

运行单个测试节点：

```powershell
python -m pytest Kiti_Operation_backend/script/issue_gold.py::KitiIssueGoldTest::test_issue_gold_single --headed -s --data="id=100019417,amount=1000"
```

headless 模式：

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headless2 -s
```

调试、验收、真实提交建议优先使用 `--headed -s`，便于观察页面行为。稳定回归可以使用 `--headless2`。

### 货币发放类

货币发放脚本统一通过 `--data` 传入对象和金额：

```powershell
python -m pytest Kiti_Operation_backend/script/issue_gold.py --headed -s --data="id=100019417,amount=1000"
python -m pytest Kiti_Operation_backend/script/issue_points.py --headed -s --data="id=100019417,amount=1000"
python -m pytest Kiti_Operation_backend/script/issue_svip_points.py --headed -s --data="id=100019417,amount=1000"
python -m pytest Kiti_Operation_backend/script/issue_game_coin.py --headed -s --data="id=100019417,amount=1000"
python -m pytest Kiti_Operation_backend/script/issue_merchant_gold.py --headed -s --data="id=100019417,amount=1000"
```

注意：货币类型、对象钱包、可用币种依赖后端接口和测试数据。如果弹窗中“货币类型”显示“无数据”，优先按环境或数据问题排查，不要用宽松断言绕过。

### Push 类

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_non_crowd.py --headed -s
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s
```

关闭真实提交：

```powershell
$env:KITI_PUSH_SEND_SUBMIT="0"
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s
```

### 白名单和主播入会

```powershell
python -m pytest Kiti_Operation_backend/script/test_game_white_list.py --headed -s
python -m pytest Kiti_Operation_backend/script/test_anchor_join_guild.py --headed -s
```

关闭真实提交：

```powershell
$env:KITI_GAME_WHITE_LIST_SUBMIT="0"
$env:KITI_ANCHOR_JOIN_SUBMIT="0"
```

### SVIP 积分商城排序

```powershell
python -m pytest Kiti_Operation_backend/script/test_svip_points_mall_sort.py --headed -s
```

该用例对 Element Plus 菜单、sidebar 折叠态、列表加载和排序交互比较敏感。失败时优先查看 `latest_logs/` 截图和控制台日志。

### 审计后台举报管理

```powershell
python -m pytest Kiti_Audit_backend/script/test_report_management.py --headed -s
```

关闭真实审核提交：

```powershell
$env:KITI_AUDIT_SUBMIT="0"
python -m pytest Kiti_Audit_backend/script/test_report_management.py --headed -s
```

指定审核结果：

```powershell
$env:KITI_AUDIT_RESULT="已通过"
```

## 报告生成

### Allure

运行测试并生成 Allure 原始结果：

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py `
  --headed -s `
  --alluredir=reports/allure-results
```

生成 HTML 报告：

```powershell
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

直接启动临时服务：

```powershell
allure serve reports/allure-results
```

按 Allure 标签筛选：

```powershell
python -m pytest Kiti_Operation_backend/script --allure-features="货币管理"
python -m pytest Kiti_Operation_backend/script --allure-stories="单笔发放金币"
python -m pytest Kiti_Operation_backend/script --allure-severities=blocker,critical
```

### pytest-html

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py `
  --headed -s `
  --html=reports/send_push_crowd.html --self-contained-html
```

### 同时生成两类报告

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py `
  --headed -s `
  --alluredir=reports/allure-results `
  --html=reports/send_push_crowd.html --self-contained-html
```

报告约定：

- `reports/allure-results/` 保存 Allure 原始结果。
- `reports/allure-report/` 保存 Allure HTML 站点。
- `reports/*.html` 保存 pytest-html 单文件报告。
- `latest_logs/` 保存 SeleniumBase 失败现场截图、页面源码和基础信息。
- 上述运行产物默认不提交到仓库。

## Allure 规范

业务用例应包含以下标签：

```python
@allure.epic("Kiti Operation Backend")
@allure.feature("货币管理")
@allure.story("单笔发放金币")
@allure.severity(allure.severity_level.CRITICAL)
```

约定：

- `epic` 使用 `Kiti Operation Backend` 或 `Kiti Audit Backend`。
- `feature` 使用业务模块，例如 `货币管理`、`Push 管理`、`游戏管理`、`举报管理`。
- `story` 使用具体业务动作，例如 `单笔发放金币`、`人群包发送 push`。
- 登录、阻塞主流程使用 `BLOCKER`。
- 真实写数据主流程使用 `CRITICAL`。
- 只读校验使用 `NORMAL`。
- 辅助清理、兜底流程使用 `MINOR`。

步骤使用业务语言：

```python
with allure.step("登录运营后台并进入货币发放页"):
    ...

with allure.step("填写单笔发放表单"):
    ...

with allure.step("提交并验证成功提示"):
    ...
```

失败前应先采集截图和上下文，再调用 `self.fail(...)`，确保 Allure 失败步骤中能直接看到证据。

## 编写新用例

新增运营后台用例时，优先继承 `KitiLoginFlowTest`：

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
    @allure.feature("业务模块")
    @allure.story("业务动作")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_xxx(self):
        allure.attach(
            json.dumps({"key": "value"}, ensure_ascii=False, indent=2),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )
```

新增审计后台用例时，继承 `KitiAuditLoginFlowTest`。

编写规则：

- URL、账号、密码从 `kiti_common.settings` 读取，不要硬编码。
- 需要被继承的基类或中间类，不要在类上打 Allure 标签，避免子类标签叠加。
- 子类写 `__test__ = True` 和 `test_login_only = None`，避免重复收集基类登录用例。
- Element Plus 组件优先封装公共 helper，不要在每个脚本重复写复杂 JS。
- 等待策略要等待明确状态，例如 loading 消失、选项非空、toast 出现、弹窗关闭、URL 变化、表格行数变化。
- 真实提交类用例必须支持关闭提交或清楚说明影响范围。

## 稳定性策略

优先级从高到低：

1. 登录优先使用会话复用，UI 登录只作为兜底。
2. 复杂前端交互优先等待业务状态，不依赖固定 `sleep`。
3. 对列表、排序、审核、发放等流程，断言业务结果，不只断言按钮可点击。
4. 失败时保留截图、URL、页面源码、控制台日志和业务上下文。
5. 区分脚本问题、测试数据问题、环境问题和产品缺陷，不用宽松断言掩盖真实失败。

常见不稳定点：

- 验证码 OCR 识别失败。
- 运营后台 SPA 卡在 loading。
- Sidebar 菜单异步加载或处于折叠态。
- Element Plus 下拉选项依赖后端接口，接口慢或返回空时会显示“无数据”。
- 真实数据已被其他测试或人工操作修改。

## 目录收集注意事项

不要直接同时收集两个 backend 的 `script/` 父目录：

```powershell
# 不推荐
python -m pytest Kiti_Operation_backend/script Kiti_Audit_backend/script
```

两个目录中都存在 `login_flow.py`，同时按父目录收集可能触发模块名冲突。推荐分别运行，或显式指定具体测试文件：

```powershell
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py
python -m pytest Kiti_Audit_backend/script/test_report_management.py
```

## 排障清单

登录失败：

- 确认 `.env` 中账号密码正确。
- 清理 `.cache/kiti_session_operation.json` 或 `.cache/kiti_session_audit.json` 后重试。
- 临时设置 `KITI_SESSION_REUSE=0` 强制走 UI 登录。
- 查看 `latest_logs/` 截图，判断是登录页、SSO 页、loading 页还是已登录首页。

菜单找不到：

- 确认账号权限。
- 等待 sidebar 菜单加载完成。
- 检查 sidebar 是否折叠。
- 优先查看失败截图和页面源码。

下拉显示“无数据”：

- 确认后端接口是否正常。
- 确认测试对象是否存在、是否具备对应钱包或业务权限。
- 手工在浏览器验证同账号同数据是否可见。
- 不要把“无数据”误改成通过。

真实提交失败：

- 查看页面 toast、弹窗错误和后端业务限制。
- 确认数据是否被限流、重复提交、状态不允许或权限不足。
- 报告中记录实际提交状态和影响范围。

## Git 与产物约定

不要提交以下本地运行产物：

- `.env`
- `.env.local`
- `.cache/`
- `latest_logs/`
- `reports/allure-results/`
- `reports/allure-report/`
- `reports/*.html`
- `__pycache__/`

如果需要保存某次报告快照，应提前明确说明，并单独提交报告产物，避免和脚本改动混在一起。

## 后续改进方向

- 接入真正的 API 登录或测试环境免验证码能力，彻底降低 OCR flaky。
- 补充环境健康检查，在业务用例前判断登录页、菜单和关键接口是否可用。
- 封装 Element Plus 组件操作层，例如 select、dialog、table、autocomplete、loading。
- 建立专用测试数据池和 reset/cleanup 能力。
- 在 CI 中拆分 smoke、只读回归、真实提交回归。
- 使用 Allure history / retries / categories 持续治理 flaky。

## 参考资料

- SeleniumBase 官方文档：[https://seleniumbase.io/](https://seleniumbase.io/)
- SeleniumBase GitHub：[https://github.com/seleniumbase/SeleniumBase](https://github.com/seleniumbase/SeleniumBase)
- Allure Framework：[https://allurereport.org/](https://allurereport.org/)
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)
