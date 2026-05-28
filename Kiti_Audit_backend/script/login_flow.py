"""Kiti 审计后台 - 登录流程脚本.

运行示例:
python -m pytest Kiti_Audit_backend/script/login_flow.py --headed -s
"""

import base64
import re
import time

from allure_shim import allure
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)


class KitiAuditLoginFlowTest(BaseCase):
    URL = "https://audit-manage.test.4dim.ai/#/login"
    USERNAME = "hemanning"
    PASSWORD = "hemanning"
    MAX_RETRY = 6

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
            ".app-main",
            ".navbar",
            ".layout-container",
        )
        login_inputs = self._first_present(self.USERNAME_SELECTORS, timeout=1)
        return any(self.is_element_present(marker) for marker in app_markers) and not login_inputs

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
        self.open(self.URL)
        self.sleep(1.0)

        if self._is_logged_in_session():
            print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
            return

        username_sel = self._first_present(self.USERNAME_SELECTORS, timeout=45)
        password_sel = self._first_present(self.PASSWORD_SELECTORS, timeout=15)
        if not username_sel or not password_sel:
            self.fail("登录页未找到账号或密码输入框。")

        self.type(username_sel, self.USERNAME)
        self.type(password_sel, self.PASSWORD)
        print(f"[INFO] 已填写账号 [{self.USERNAME}] / 密码 [{'*' * len(self.PASSWORD)}]")

        for attempt in range(1, self.MAX_RETRY + 1):
            if self._is_logged_in_session():
                print(f"[PASS] 已登录（重试前检测）: {self.get_current_url()}")
                return

            captcha_sel = self._first_present(self.CAPTCHA_SELECTORS, timeout=2)
            captcha_img_sel = self._first_present(self.CAPTCHA_IMAGE_SELECTORS, timeout=2)
            if captcha_sel and captcha_img_sel:
                captcha_src = self.get_attribute(captcha_img_sel, "src")
                code = self._ocr_captcha(captcha_src)
                print(f"[INFO] 第 {attempt} 次识别验证码: {code!r}")
                if not code or len(code) < 4:
                    self._refresh_captcha()
                    self.sleep(1.0)
                    continue
                self.clear(captcha_sel)
                self.type(captcha_sel, code)

            if not self._click_login_button():
                if self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    return
                print("[WARN] 未找到登录按钮，等待页面状态后重试。")
                status, info = self._wait_login_result(timeout=5)
                print(
                    "[INFO] 登录按钮缺失后的页面状态: "
                    f"status={status}, info={info!r}"
                )
                if status == "success" or self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    return
                self.sleep(1.0)
                continue
            status, info = self._wait_login_result(timeout=8)
            print(f"[INFO] 第 {attempt} 次提交结果: status={status}, info={info!r}")

            if status == "success" or self._is_logged_in_session():
                print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                return
            if status == "account":
                self.fail(f"登录失败（账号/密码相关）：{info}")
            if status == "captcha" and captcha_img_sel:
                captcha_img_sel = self._first_present(self.CAPTCHA_IMAGE_SELECTORS, timeout=2)
                if self._is_logged_in_session():
                    print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
                    return
                if captcha_img_sel:
                    self._refresh_captcha()
                self.sleep(1.0)
                continue
            self.sleep(1.0)

        self.fail(f"重试 {self.MAX_RETRY} 次后仍未登录成功。")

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
