"""Kiti 审计后台 - 登录流程脚本.

运行示例:
python -m pytest Kiti_Audit_backend/script/login_flow.py --headed -s
"""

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


class KitiAuditLoginFlowTest(BaseCase):
    BACKEND_KIND = "audit"
    BACKEND_BASE_URL = settings.audit_base_url
    URL = settings.audit_login_url()
    USERNAME = settings.username
    PASSWORD = settings.audit_password
    MAX_RETRY = 6

    # 子类可 override；persist 之前会等待这些 cookie 全部到位
    REQUIRED_SESSION_COOKIES: tuple[str, ...] = ("authorized-token",)

    USERNAME_SELECTORS = (
        'input[placeholder="账号"]',
        'input[placeholder="用户名"]',
        'input[placeholder*="账号"]',
        'input[placeholder*="用户名"]',
        'input[name="username"]',
        'input[name="account"]',
    )
    PASSWORD_SELECTORS = (
        'input[placeholder="密码"]',
        'input[placeholder*="密码"]',
        'input[type="password"]',
        'input[name="password"]',
    )
    CAPTCHA_SELECTORS = (
        'input[placeholder="请输入验证码"]',
        'input[placeholder*="验证码"]',
        'input[name="captcha"]',
        'input[name="code"]',
    )
    CAPTCHA_IMAGE_SELECTORS = (
        "div.captcha-area img",
        'img[src^="data:image"]',
        'img[src*="captcha"]',
        'img[alt*="验证码"]',
    )

    def _first_present(self, selectors, timeout=10):
        deadline = time.time() + timeout
        while time.time() < deadline:
            for selector in selectors:
                if self.is_element_present(selector):
                    return selector
            time.sleep(0.3)
        return None

    def _ocr_captcha(self, data_url):
        import ddddocr  # type: ignore

        if not hasattr(self, "_ocr"):
            self._ocr = ddddocr.DdddOcr(show_ad=False)
        match = re.match(r"data:image/[^;]+;base64,(.*)", data_url or "")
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
                    for element in self.find_elements(selector):
                        text = element.text.strip()
                        if text:
                            texts.append(text)
            except Exception:
                pass
        return texts

    def _is_logged_in_session(self):
        app_markers = (
            ".sidebar-container",
            ".app-wrapper",
            ".navbar",
            ".layout-container",
        )
        login_inputs = self._first_present(self.USERNAME_SELECTORS, timeout=1)
        try:
            url = self.get_current_url() or ""
        except Exception:
            url = ""
        on_login_page = "/login" in url
        return (
            any(self.is_element_present(marker) for marker in app_markers)
            and not login_inputs
            and not on_login_page
        )

    def _is_logged_in_for_session_restore(self, timeout=8.0):
        """cookie 复用专用回调：自带轮询，复用 _is_logged_in_session 已有的多 marker 判定."""

        deadline = time.time() + timeout
        while time.time() < deadline:
            if self._is_logged_in_session():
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
                # 审计后台同样可能挂在 SSO 入口，注入后访问 self.URL（登录页）让前端走鉴权
                probe_url=self.URL,
                is_logged_in=self._is_logged_in_for_session_restore,
            )
        except Exception as exc:
            print(f"[WARN] 审计后台会话复用尝试异常，回退到 UI 登录: {exc!r}")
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
            print(f"[WARN] 持久化审计后台 cookie 失败（忽略）: {exc!r}")

    def _wait_login_result(self, timeout=8):
        deadline = time.time() + timeout
        messages = []
        while time.time() < deadline:
            current_url = self.get_current_url()
            current_messages = self._read_message_text()
            if current_messages:
                messages.extend(current_messages)

            for message in current_messages:
                lower_message = message.lower()
                if "验证码" in message or "captcha" in lower_message:
                    return "captcha", message
                if any(
                    keyword in message
                    for keyword in (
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
                    return "account", message

            if self._is_logged_in_session():
                return "success", current_url
            if "/login" not in current_url and not self._first_present(
                self.USERNAME_SELECTORS,
                timeout=1,
            ):
                return "success", current_url
            time.sleep(0.4)
        return "unknown", "; ".join(messages) or "无明确提示"

    def _click_login_button(self):
        button_selectors = (
            "button.el-button--primary",
            'button[type="submit"]',
            ".login-btn",
        )
        for selector in button_selectors:
            if self.is_element_visible(selector):
                self.click(selector)
                return

        clicked = self.execute_script(
            r"""
            const buttons = [...document.querySelectorAll('button, .el-button')];
            const loginButton = buttons.find((button) => {
                const rect = button.getBoundingClientRect();
                const style = window.getComputedStyle(button);
                if (rect.width === 0 || rect.height === 0) return false;
                if (style.display === 'none' || style.visibility === 'hidden') return false;
                if (button.disabled || button.getAttribute('aria-disabled') === 'true') return false;
                const text = (button.innerText || button.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                const compactText = text.replace(/\s+/g, '');
                return text.includes('登录')
                    || compactText.includes('登录')
                    || text.includes('确 定')
                    || text.includes('确定')
                    || text.toLowerCase().includes('login')
                    || button.getAttribute('type') === 'submit'
                    || button.classList.contains('el-button--primary');
            });
            if (loginButton) {
                loginButton.scrollIntoView({block: 'center'});
                for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                    loginButton.dispatchEvent(new MouseEvent(type, {
                        bubbles: true,
                        cancelable: true,
                        view: window,
                    }));
                }
                return true;
            }
            const inputs = [...document.querySelectorAll('input')]
                .filter(input => {
                    const rect = input.getBoundingClientRect();
                    return rect.width > 0 && rect.height > 0;
                });
            const lastInput = inputs[inputs.length - 1];
            if (lastInput) {
                lastInput.focus();
                lastInput.dispatchEvent(new KeyboardEvent('keydown', {
                    key: 'Enter',
                    code: 'Enter',
                    bubbles: true,
                    cancelable: true,
                }));
                return true;
            }
            const form = document.querySelector('form');
            if (form) {
                form.dispatchEvent(new Event('submit', {bubbles:true, cancelable:true}));
                return true;
            }
            return false;
            """
        )
        return bool(clicked)

    def _refresh_captcha(self):
        if self._is_logged_in_session():
            return
        self.execute_script(
            r"""
            const selectors = [
                'div.captcha-area img',
                'img[src^="data:image"]',
                'img[src*="captcha"]',
                'img[alt*="验证码"]',
            ];
            for (const selector of selectors) {
                const img = document.querySelector(selector);
                if (img) {
                    img.click();
                    return true;
                }
            }
            return false;
            """
        )

    def _login(self):
        # 优先尝试持久化 cookie 恢复会话，命中直接跳过 UI 登录与 OCR
        if self._attempt_session_restore():
            return

        self.open(self.URL)
        self.sleep(1.0)

        if self._is_logged_in_session():
            print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
            self._persist_session_safely()
            return

        username_sel = self._first_present(self.USERNAME_SELECTORS, timeout=45)
        password_sel = self._first_present(self.PASSWORD_SELECTORS, timeout=15)
        if not username_sel or not password_sel:
            self.fail("登录页未找到账号或密码输入框。")

        # 审计后台登录页有 Vue 入场动画：input 父容器初始
        # `transform: translate3d(0, ~100px, 0); opacity: 0` 被推到视口外，
        # selenium 判定 not visible。先等动画结束（opacity 接近 1）再 type，
        # 避免 wait_for_element_clickable 10s 超时。
        self._wait_login_form_animation_done(username_sel, timeout=20)

        try:
            self.type(username_sel, self.USERNAME)
            self.type(password_sel, self.PASSWORD)
        except Exception as exc:
            print(f"[WARN] type 失败 ({exc!r})，回退到 JS 直填账号/密码。")
            self.execute_script(
                r"""
                const u = document.querySelector(arguments[0]);
                const p = document.querySelector(arguments[1]);
                const setVal = (el, v) => {
                    if (!el) return;
                    const proto = Object.getPrototypeOf(el);
                    const setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
                    setter.call(el, v);
                    el.dispatchEvent(new Event('input', {bubbles: true}));
                    el.dispatchEvent(new Event('change', {bubbles: true}));
                };
                setVal(u, arguments[2]);
                setVal(p, arguments[3]);
                """,
                username_sel,
                password_sel,
                self.USERNAME,
                self.PASSWORD,
            )
        print(
            f"[INFO] 已填写账号 [{self.USERNAME}] / 密码 [{masked_password(self.PASSWORD)}]"
        )

        for attempt in range(1, self.MAX_RETRY + 1):
            if self._is_logged_in_session():
                print(f"[PASS] 已登录（重试前检测）: {self.get_current_url()}")
                self._persist_session_safely()
                return

            # 审计后台验证码 input/img 可能还在入场动画末尾，timeout 给宽一些。
            captcha_sel = self._first_present(self.CAPTCHA_SELECTORS, timeout=10)
            captcha_img_sel = self._first_present(self.CAPTCHA_IMAGE_SELECTORS, timeout=10)
            print(
                f"[INFO] attempt={attempt} captcha_sel={captcha_sel!r} "
                f"captcha_img_sel={captcha_img_sel!r}"
            )
            if captcha_sel and captcha_img_sel:
                captcha_src = self.get_attribute(captcha_img_sel, "src")
                if not captcha_src:
                    # 兜底：用 JS 直接读 src
                    captcha_src = self.execute_script(
                        "return (document.querySelector(arguments[0]) || {}).src || '';",
                        captcha_img_sel,
                    )
                code = self._ocr_captcha(captcha_src)
                print(f"[INFO] 第 {attempt} 次识别验证码: {code!r}")
                if not code or len(code) < 4:
                    self._refresh_captcha()
                    self.sleep(1.0)
                    continue
                try:
                    self.clear(captcha_sel)
                    self.type(captcha_sel, code)
                except Exception as exc:
                    print(f"[WARN] type 验证码失败 ({exc!r})，回退到 JS 直填。")
                    self.execute_script(
                        r"""
                        const el = document.querySelector(arguments[0]);
                        if (!el) return;
                        const setter = Object.getOwnPropertyDescriptor(
                            Object.getPrototypeOf(el), 'value'
                        ).set;
                        setter.call(el, arguments[1]);
                        el.dispatchEvent(new Event('input', {bubbles: true}));
                        el.dispatchEvent(new Event('change', {bubbles: true}));
                        """,
                        captcha_sel,
                        code,
                    )
            else:
                print(
                    "[WARN] 未找到验证码 input/img，刷新页面后重试本轮。"
                )
                self.sleep(1.5)

            if not self._click_login_button():
                if self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    self._persist_session_safely()
                    return
                print("[WARN] 未找到登录按钮，等待页面状态后重试。")
                status, info = self._wait_login_result(timeout=5)
                print(
                    "[INFO] 登录按钮缺失后的页面状态: "
                    f"status={status}, info={info!r}"
                )
                if status == "success" or self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    self._persist_session_safely()
                    return
                self.sleep(1.0)
                continue
            status, info = self._wait_login_result(timeout=8)
            print(f"[INFO] 第 {attempt} 次提交结果: status={status}, info={info!r}")

            if status == "success" or self._is_logged_in_session():
                print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                self._persist_session_safely()
                return
            if status == "account":
                self.fail(f"登录失败（账号/密码相关）：{info}")
            if status == "captcha" and captcha_img_sel:
                captcha_img_sel = self._first_present(self.CAPTCHA_IMAGE_SELECTORS, timeout=2)
                if self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    self._persist_session_safely()
                    return
                if captcha_img_sel:
                    self._refresh_captcha()
                self.sleep(1.0)
                continue
            self.sleep(1.0)

        self.fail(f"重试 {self.MAX_RETRY} 次后仍未登录成功。")

    def _wait_login_form_animation_done(self, anchor_selector, timeout=20):
        """等待登录表单的入场动画播完（opacity → 1, translateY → 0）。

        审计后台登录页 input 父容器初始
        ``transform: translate3d(0, ~100px, 0); opacity: 0`` 被推到视口外，
        selenium 判定 not visible，导致 self.type 10s 超时。
        """
        import time as _time

        deadline = _time.time() + timeout
        while _time.time() < deadline:
            ready = self.execute_script(
                r"""
                const el = document.querySelector(arguments[0]);
                if (!el) return false;
                let node = el;
                for (let i = 0; i < 8 && node; i++) {
                    const style = window.getComputedStyle(node);
                    const opacity = parseFloat(style.opacity);
                    const transform = style.transform || '';
                    if (opacity < 0.9) return false;
                    const m = transform.match(/matrix\\(([^\\)]+)\\)/);
                    if (m) {
                        const parts = m[1].split(',').map(parseFloat);
                        if (Math.abs(parts[5]) > 2) return false;
                    }
                    const m3d = transform.match(/matrix3d\\(([^\\)]+)\\)/);
                    if (m3d) {
                        const parts = m3d[1].split(',').map(parseFloat);
                        if (Math.abs(parts[13]) > 2) return false;
                    }
                    node = node.parentElement;
                }
                const rect = el.getBoundingClientRect();
                return rect.width > 0 && rect.height > 0
                    && rect.top >= 0 && rect.top <= window.innerHeight;
                """,
                anchor_selector,
            )
            if ready:
                return
            _time.sleep(0.3)
        print(
            f"[WARN] 登录表单入场动画 {timeout}s 未达稳态，仍尝试继续填写"
            "（type 会用 JS 兜底）。"
        )

    @allure.epic("Kiti Audit Backend")
    @allure.feature("登录")
    @allure.story("审计后台登录流程")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_only(self):
        with allure.step(f"打开审计后台登录页并完成登录（账号 {self.USERNAME}）"):
            self._login()
        with allure.step("采集登录成功截图"):
            self.save_screenshot_to_logs("audit_login_success.png")
            try:
                self._kiti_report_screenshot = self.driver.get_screenshot_as_base64()
                self._kiti_report_screenshot_name = "审计后台登录成功截图"
                self._kiti_report_url = self.driver.current_url
            except Exception as exc:
                print(f"[WARN] 采集登录报告证据失败: {exc!r}")
            self._kiti_report_context = "\n".join(
                [
                    "操作类型: 审计后台登录验证",
                    f"账号: {self.USERNAME}",
                    f"当前 URL: {self.get_current_url()}",
                ]
            )
        print("[PASS] 审计后台登录流程执行完成")
