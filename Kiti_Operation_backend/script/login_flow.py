"""Kiti 运营后台 - 登录流程脚本."""

import base64
import re
import time

from allure_shim import allure
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)


class KitiLoginFlowTest(BaseCase):
    URL = "https://operation-manage.test.4dim.ai/#/welcome?disable_sso=true"
    USERNAME = "hemanning"
    PASSWORD = "123456"
    MAX_RETRY = 6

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
        self.open(self.URL)
        self.sleep(1.0)

        if self.is_element_present(".sidebar-container") and not self.is_element_present(
            'input[placeholder="账号"]'
        ):
            print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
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
        print(f"[INFO] 已填写账号 [{self.USERNAME}] / 密码 [{'*' * len(self.PASSWORD)}]")

        for attempt in range(1, self.MAX_RETRY + 1):
            if self.is_element_present(".sidebar-container") and not self.is_element_present(
                username_sel
            ):
                print(f"[PASS] 已登录（重试前检测）: {self.get_current_url()}")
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
                return
            if status == "success":
                print(f"[PASS] 登录成功！URL: {self.get_current_url()}")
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
