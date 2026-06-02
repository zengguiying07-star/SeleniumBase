"""Kiti 运营后台 - 登录流程脚本."""

import base64
import re
import sys
import time
from pathlib import Path

# 仓库根注入 sys.path，支持 ``python login_flow.py`` 直跑场景（pytest 通过 conftest 已注入）
_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from allure_shim import allure
from seleniumbase import BaseCase

from kiti_common.auth import persist_session, try_restore_session
from kiti_common.settings import masked_password, settings

BaseCase.main(__name__, __file__)


class KitiLoginFlowTest(BaseCase):
    BACKEND_KIND = "operation"
    BACKEND_BASE_URL = settings.operation_base_url
    URL = settings.operation_login_url()
    USERNAME = settings.username
    PASSWORD = settings.operation_password
    MAX_RETRY = 6

    # 子类可 override；persist 之前会等待这些 cookie 全部到位
    # （Vue 后台是异步 set，登录"DOM 已切到侧栏"时 JWT cookie 可能还没落到 document）
    REQUIRED_SESSION_COOKIES: tuple[str, ...] = ("authorized-token",)

    def _is_logged_in_for_session_restore(self, timeout=10.0):
        """cookie 注入后判定是否进入登录态；自带轮询，等 SPA 路由稳定（最长 ``timeout`` 秒）.

        额外等待至少 1 个真正的业务菜单 item 渲染出来：SPA 在 cookie 注入后会异步
        调菜单 API 再渲染 sidebar，仅判 ``.sidebar-container`` 容器存在容易在子类
        立即 click 菜单时拿到空侧栏。

        子类可 override 用更具体的 marker；override 时建议保留 polling 风格。
        """

        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                current_url = self.get_current_url() or ""
            except Exception:
                current_url = ""
            if (
                "/login" not in current_url
                and self.is_element_present(".sidebar-container")
                and not self.is_element_present('input[placeholder="账号"]')
            ):
                if self._wait_for_sidebar_menu_ready(timeout=2.0):
                    return True
            time.sleep(0.4)
        return False

    def _attempt_session_restore(self):
        if not settings.session_reuse_enabled:
            return False
        try:
            return try_restore_session(
                self.driver,
                kind=self.BACKEND_KIND,
                base_url=self.BACKEND_BASE_URL,
                # 注入 cookie 后访问 self.URL（含 ``disable_sso=true``），
                # 否则会被企业微信 SSO 重定向到第三方扫码登录页
                probe_url=self.URL,
                is_logged_in=self._is_logged_in_for_session_restore,
            )
        except Exception as exc:
            print(f"[WARN] 会话复用尝试异常，回退到 UI 登录: {exc!r}")
            return False

    def _wait_for_session_cookies(self, timeout=5.0):
        """等待关键鉴权 cookie 全部出现，避免在 SPA 异步 set 完成前 persist 残缺会话."""

        required = set(self.REQUIRED_SESSION_COOKIES or ())
        if not required:
            return
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                names = {c.get("name") for c in self.driver.get_cookies()}
            except Exception:
                return
            if required.issubset(names):
                return
            time.sleep(0.3)
        print(
            f"[WARN] 关键鉴权 cookie {sorted(required)} 在 {timeout}s 内未全部到位，"
            "本次 persist 的 cookie 可能不足以复用会话。"
        )

    def _persist_session_safely(self):
        if not settings.session_reuse_enabled:
            return
        try:
            self._wait_for_session_cookies()
            persist_session(self.driver, kind=self.BACKEND_KIND)
        except Exception as exc:
            print(f"[WARN] 持久化会话 cookie 失败（忽略）: {exc!r}")

    def _ensure_sidebar_expanded(self):
        """如果 sidebar 处于 element-plus 折叠态（``collapses`` class），尝试 click
        ``.hamburger-container`` 展开。折叠时 sub-menu 文本走 popover，
        ``textContent`` 为空，``_click_sidebar_text`` 找不到目标会假性失败.
        """

        info = self.execute_script(
            r"""
            const collapsed = !!document.querySelector(
                '.sidebar-logo-container.collapses, .sidebar-container.collapses, '
                + '.sidebar-container .is-collapse, .el-menu--collapse'
            );

            const tryClick = (sel) => {
                for (const n of document.querySelectorAll(sel)) {
                    if (n.offsetParent === null) continue;
                    n.click();
                    return (typeof n.className === 'string' ? n.className : (n.getAttribute('class') || sel));
                }
                return null;
            };

            let clicked = null;
            if (collapsed) {
                const selectors = [
                    '.center-collapse', '.left-collapse', '.right-collapse',
                    '.hamburger-container', '.hamburger', '[class*="hamburger"]',
                    '.sidebar-toggle', '.menu-toggle',
                    '[class*="fold"]', '[class*="collapse-icon"]',
                    '.navbar .right-menu-item', '.navbar .left-menu',
                ];
                for (const s of selectors) {
                    clicked = tryClick(s);
                    if (clicked) break;
                }
            }

            // dump 候选 trigger 类名，便于后续诊断 / 加 selector
            const debugCands = [];
            document.querySelectorAll('*').forEach(n => {
                const c = (typeof n.className === 'string') ? n.className : (n.getAttribute && n.getAttribute('class')) || '';
                if (c && /fold|collapse|hamburger|toggle/i.test(c)) {
                    debugCands.push(c.toString().slice(0, 80));
                }
            });
            const uniqueCands = [...new Set(debugCands)].slice(0, 15);
            return {collapsed, clicked, debugCands: uniqueCands};
            """
        )
        if info and info.get("collapsed"):
            print(f"[SIDEBAR] 检测到折叠态，clicked={info.get('clicked')!r}")
            if not info.get("clicked"):
                print(f"[SIDEBAR-DEBUG] fold/collapse 候选类名: {info.get('debugCands')}")
            self.sleep(0.8)

    def _wait_for_sidebar_menu_ready(self, timeout=12.0, stable_polls=4):
        """等待 sidebar 业务折叠菜单（``.el-sub-menu__title``）持续渲染稳定.

        SPA 登录成功后会异步调菜单 API 再渲染 sidebar，仅判 ``.sidebar-container``
        容器存在不足以保证后续菜单点击安全（容器先到、菜单 items 后到）。
        阈值只看 sub-menu 而非 menu-item：``Kiti 运营后台`` 和 ``Metabase 报表``
        这种静态 menu-item 在菜单 API 未回时就存在，会让阈值假性通过。
        要求 sub-menu count 连续 ``stable_polls`` 次都 >= 1 才返回 True，
        过滤 SPA 短暂渲染 → 重新挂载导致菜单瞬时消失的 transient 状态。
        超时只 warn 不 raise，避免误伤不依赖侧栏的用例（如 push 直接 open 业务 URL）。
        """

        deadline = time.time() + timeout
        last_count = -1
        polls = 0
        stable = 0
        max_seen = 0
        while time.time() < deadline:
            polls += 1
            try:
                count = self.execute_script(
                    "return (document.querySelectorAll("
                    "'.sidebar-container .el-sub-menu__title'"
                    ") || []).length"
                ) or 0
            except Exception:
                count = 0
            max_seen = max(max_seen, count)
            if count != last_count:
                print(f"[SIDEBAR-WAIT] poll #{polls} sub-menu count = {count}")
                last_count = count
            if count >= 1:
                stable += 1
                if stable >= stable_polls:
                    print(
                        f"[SIDEBAR-WAIT] stable after {polls} polls, count={count}"
                    )
                    return True
            else:
                stable = 0
            time.sleep(0.3)
        print(
            f"[WARN] sidebar 业务菜单未在 {timeout}s 内稳定（max_seen={max_seen}, "
            f"polls={polls}，要求连续 {stable_polls} 次 >=1），后续 click 菜单可能失败"
        )
        return False

    def _ocr_captcha(self, data_url):
        import ddddocr  # type: ignore

        if not hasattr(self, "_ocr"):
            self._ocr = ddddocr.DdddOcr(show_ad=False)
        match = re.match(r"data:image/[^;]+;base64,(.*)", data_url)
        if not match:
            return ""
        text = self._ocr.classification(base64.b64decode(match.group(1)))
        return re.sub(r"[^A-Za-z0-9]", "", text or "")

    def _read_message_text(self):
        selectors = [
            ".el-message__content",
            ".el-message-box__content",
            ".el-form-item__error",
            ".el-notification__content",
        ]
        texts = []
        for selector in selectors:
            try:
                if self.is_element_present(selector):
                    for el in self.find_elements(selector):
                        txt = el.text.strip()
                        if txt:
                            texts.append(txt)
            except Exception:
                pass
        return texts

    def _wait_login_result(self, timeout=8):
        markers = [".sidebar-container", ".app-wrapper", ".app-main", ".navbar"]
        deadline = time.time() + timeout
        messages = []
        while time.time() < deadline:
            url = self.get_current_url()
            current_messages = self._read_message_text()
            if current_messages:
                messages.extend(current_messages)

            for msg in current_messages:
                if "验证码" in msg or "captcha" in msg.lower():
                    return "captcha", msg
                if any(
                    key in msg
                    for key in (
                        "账号或密码",
                        "用户名或密码",
                        "密码错误",
                        "账号不存在",
                        "用户不存在",
                        "禁用",
                        "锁定",
                        "无权",
                    )
                ):
                    return "account", msg

            for marker in markers:
                if self.is_element_present(marker):
                    return "success", url
            if "/login" not in url and "welcome" not in url:
                return "success", url
            time.sleep(0.4)
        return "unknown", "; ".join(messages) or "无明确提示"

    def _login(self):
        # 1) 优先尝试从持久化的 cookie 恢复会话，命中直接跳过 UI 登录与 OCR
        if self._attempt_session_restore():
            return

        self.open(self.URL)
        self.sleep(1.0)

        if self.is_element_present(".sidebar-container") and not self.is_element_present(
            'input[placeholder="账号"]'
        ):
            print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
            self._wait_for_sidebar_menu_ready()
            self._persist_session_safely()
            return

        self.wait_for_element_present('input[placeholder="账号"]', timeout=45)
        self.wait_for_element_visible('input[placeholder="账号"]', timeout=15)

        username_sel = 'input[placeholder="账号"]'
        password_sel = 'input[placeholder="密码"]'
        captcha_sel = 'input[placeholder="请输入验证码"]'
        captcha_img_sel = "div.captcha-area img"
        login_btn_sel = "button.el-button--primary"

        self.type(username_sel, self.USERNAME)
        self.type(password_sel, self.PASSWORD)
        print(
            f"[INFO] 已填写账号 [{self.USERNAME}] / 密码 [{masked_password(self.PASSWORD)}]"
        )

        for attempt in range(1, self.MAX_RETRY + 1):
            if self.is_element_present(".sidebar-container") and not self.is_element_present(
                username_sel
            ):
                print(f"[PASS] 已登录（重试前检测）: {self.get_current_url()}")
                self._wait_for_sidebar_menu_ready()
                self._persist_session_safely()
                return

            if not self.is_element_present(captcha_img_sel):
                self.wait_for_element_visible(username_sel, timeout=10)
                self.wait_for_element_visible(captcha_img_sel, timeout=10)

            code = self._ocr_captcha(self.get_attribute(captcha_img_sel, "src"))
            print(f"[INFO] 第 {attempt} 次识别验证码: {code!r}")

            if not code or len(code) < 4:
                self.click(captcha_img_sel)
                self.sleep(1.0)
                continue

            self.clear(captcha_sel)
            self.type(captcha_sel, code)
            self.click(login_btn_sel)
            status, info = self._wait_login_result(timeout=8)
            print(f"[INFO] 第 {attempt} 次提交结果: status={status}, info={info!r}")

            if self.is_element_present(".sidebar-container") and not self.is_element_present(
                username_sel
            ):
                print(f"[PASS] 登录成功（DOM 侧栏）: {self.get_current_url()}")
                self._wait_for_sidebar_menu_ready()
                self._persist_session_safely()
                return
            if status == "success":
                print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                self._wait_for_sidebar_menu_ready()
                self._persist_session_safely()
                return
            if status == "captcha":
                if self.is_element_present(captcha_img_sel):
                    self.click(captcha_img_sel)
                self.sleep(1.0)
                continue
            if status == "account":
                self.fail(f"登录失败（账号/密码相关）：{info}")

            if self.is_element_present(captcha_img_sel):
                self.click(captcha_img_sel)
            self.sleep(1.0)

        self.fail(f"重试 {self.MAX_RETRY} 次后仍未登录成功。")

    @allure.epic("Kiti Operation Backend")
    @allure.feature("登录")
    @allure.story("运营后台登录流程")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_only(self):
        with allure.step(f"打开登录页并完成登录（账号 {self.USERNAME}）"):
            self._login()
        with allure.step("采集登录成功截图"):
            self.save_screenshot_to_logs("login_flow_success.png")
            try:
                self._kiti_report_screenshot = self.driver.get_screenshot_as_base64()
                self._kiti_report_screenshot_name = "登录成功截图"
                self._kiti_report_url = self.driver.current_url
            except Exception as exc:
                print(f"[WARN] 采集登录报告证据失败: {exc!r}")
            self._kiti_report_context = "\n".join(
                [
                    "操作类型: 运营后台登录验证",
                    f"账号: {self.USERNAME}",
                    f"当前 URL: {self.get_current_url()}",
                ]
            )
        print("[PASS] 登录流程执行完成")
