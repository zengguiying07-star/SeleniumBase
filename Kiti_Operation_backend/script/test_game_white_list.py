"""Kiti 运营后台 - 新增游戏白名单脚本.

路径: 游戏管理 → 游戏白名单 → 新增

运行示例:
python -m pytest Kiti_Operation_backend/script/test_game_white_list.py --headed -s --data="id=100006571,remark=自动化新增游戏白名单" --html=reports/game_white_list_add.html --self-contained-html

关闭真实提交:
PowerShell: $env:KITI_GAME_WHITE_LIST_SUBMIT="0"; python -m pytest Kiti_Operation_backend/script/test_game_white_list.py --headed -s --data="id=100006571"
"""

import json
import os
import re
import time

from allure_shim import allure
from login_flow import KitiLoginFlowTest
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)
KitiLoginFlowTest.__test__ = False


ID_KEYS = ("id", "user_id", "userid", "uid", "target_id", "target_user_id")
REMARK_KEYS = ("remark", "note", "memo", "comment", "备注")


def _normalize_key(key):
    return re.sub(r"[\s-]+", "_", str(key).strip().lower())


def _parse_data(raw_data):
    text = str(raw_data or "").strip()
    if not text:
        return {}

    if text.startswith("{"):
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            raise ValueError('--data JSON 必须是对象，例如: {"id":"100006571"}')
        return {_normalize_key(k): str(v).strip() for k, v in parsed.items()}

    parts = [part.strip() for part in re.split(r"[;,]", text) if part.strip()]
    if len(parts) == 1 and "=" not in parts[0]:
        return {"id": parts[0]}

    values = {}
    for part in parts:
        if "=" not in part:
            raise ValueError(
                '--data 格式错误，请使用 id=用户ID,remark=备注，例如: --data="id=100006571"'
            )
        key, value = part.split("=", 1)
        values[_normalize_key(key)] = value.strip()
    return values


def get_game_white_list_params(raw_data, script_name):
    values = _parse_data(raw_data)
    user_id = next((values[key] for key in ID_KEYS if values.get(key)), "")
    remark = next((values[key] for key in REMARK_KEYS if values.get(key)), "")
    remark = remark or os.getenv("KITI_GAME_WHITE_LIST_REMARK", "自动化新增游戏白名单")

    if user_id:
        return user_id, remark

    example = (
        f"python -m pytest Kiti_Operation_backend/script/{script_name} "
        '--headed -s --data="id=100006571,remark=自动化新增游戏白名单"'
    )
    raise ValueError("缺少游戏白名单用户 ID。\n示例: " + example)


@allure.epic("Kiti Operation Backend")
@allure.feature("游戏管理")
@allure.story("新增游戏白名单")
@allure.severity(allure.severity_level.CRITICAL)
class KitiGameWhiteListAddTest(KitiLoginFlowTest):
    __test__ = True
    test_login_only = None

    WHITE_LIST_URL = (
        "https://operation-manage.test.4dim.ai/"
        "#/game/game-white-list"
    )
    LOGIN_URL = "https://operation-manage.test.4dim.ai/#/welcome?disable_sso=true"
    SUBMIT_ADD = os.getenv("KITI_GAME_WHITE_LIST_SUBMIT", "1") != "0"
    _DIALOG_SELECTOR = 'div[role="dialog"], .el-dialog'

    def _is_logged_in_session(self, timeout=6):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if (
                (
                    self.is_element_present(".sidebar-container")
                    or self.is_element_present(".app-main")
                    or self.is_element_present(".navbar")
                )
                and not self.is_element_present('input[placeholder="账号"]')
            ):
                return True
            time.sleep(0.4)
        return False

    def _login(self):
        last_error = None
        original_url = self.URL
        login_urls = (original_url, self.LOGIN_URL, original_url)
        for attempt, login_url in enumerate(login_urls, start=1):
            try:
                self.URL = login_url
                for probe_url in (login_url, self.WHITE_LIST_URL):
                    self.open(probe_url)
                    self.sleep(1.0)
                    if self._is_logged_in_session(timeout=5):
                        print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
                        return
                    if self.is_element_present('input[placeholder="账号"]'):
                        break
                if not self.is_element_present('input[placeholder="账号"]'):
                    self.URL = login_url
                super()._login()
                return
            except Exception as exc:
                if self._is_logged_in_session(timeout=3):
                    print(f"[INFO] 登录重试后检测到已登录会话: {self.get_current_url()}")
                    return
                last_error = exc
                print(f"[WARN] 登录流程第 {attempt} 次失败，准备重试: {exc!r}")
                self.open(self.LOGIN_URL)
                self.sleep(3.0)
            finally:
                self.URL = original_url
        raise last_error

    def _maximize_browser_window(self):
        try:
            self.maximize_window()
        except Exception as exc:
            print(f"[WARN] SeleniumBase 全屏失败，改用 driver 全屏: {exc!r}")
            self.driver.maximize_window()
        self.sleep(0.5)

    def _wait_loading_done(self, timeout=12):
        deadline = time.time() + timeout
        while time.time() < deadline:
            loading = self.execute_script(
                """
                const masks = [...document.querySelectorAll('.el-loading-mask')];
                return masks.some(mask => {
                    const style = window.getComputedStyle(mask);
                    const rect = mask.getBoundingClientRect();
                    return style.display !== 'none'
                        && style.visibility !== 'hidden'
                        && rect.width > 0
                        && rect.height > 0;
                });
                """
            )
            if not loading:
                return
            time.sleep(0.3)

    def _visible_text_snapshot(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const text = (root.innerText || '').replace(/\s+/g, ' ').trim();
            const buttons = [...root.querySelectorAll('button, a, .el-button')]
                .filter(node => node.offsetParent !== null)
                .map(node => (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim())
                .filter(Boolean);
            return {text, buttons};
            """
        )

    def _click_sidebar_text(self, text, timeout=8):
        js = r"""
        const target = arguments[0].replace(/\s+/g, ' ').trim();
        const norm = s => (s || '').replace(/\s+/g, ' ').trim();
        const compact = s => norm(s).replace(/\s+/g, '');
        const root = document.querySelector('.sidebar-container, aside, .el-menu');
        if (!root) return {ok:false, reason:'no sidebar'};
        const nodes = root.querySelectorAll('span, a, li, .el-menu-item, .el-sub-menu__title');
        const candidates = [];
        for (const node of nodes) {
            if (node.offsetParent === null) continue;
            const txt = norm(node.textContent);
            const cTxt = compact(txt).toLowerCase();
            const cTarget = compact(target).toLowerCase();
            if (txt === target || cTxt === cTarget || cTxt.includes(cTarget)) {
                candidates.push({node, text: txt});
            }
        }
        candidates.sort((a, b) => a.text.length - b.text.length);
        const hit = candidates.length ? candidates[0].node : null;
        if (!hit) return {ok:false, reason:'no match', target};
        const click = hit.closest('a[href], .el-menu-item, .el-sub-menu__title') || hit;
        click.scrollIntoView({block: 'center'});
        click.click();
        return {ok:true, text: norm(hit.textContent)};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js, text)
            if ret and ret.get("ok"):
                print(f"[CLICK] sidebar -> {ret.get('text')!r}")
                self.sleep(0.5)
                return True
            time.sleep(0.3)
        return False

    def _click_visible_text(self, text, timeout=8, root_selector=".app-main"):
        js = r"""
        const rootSelector = arguments[0];
        const want = arguments[1].replace(/\s+/g, ' ').trim();
        const root = document.querySelector(rootSelector) || document.body;
        const nodes = root.querySelectorAll('button, span, a, div[role="button"], .el-button');
        for (const node of nodes) {
            if (node.offsetParent === null) continue;
            const txt = (node.innerText || node.textContent || '')
                .replace(/\s+/g, ' ').trim();
            if (txt !== want && !txt.includes(want)) continue;
            const clickable = node.closest('button,a,[role="button"], .el-button') || node;
            clickable.scrollIntoView({block: 'center'});
            clickable.click();
            return {ok:true, text: txt};
        }
        return {ok:false};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js, root_selector, text)
            if ret and ret.get("ok"):
                print(f"[CLICK] {text}: {ret.get('text')!r}")
                self.sleep(0.5)
                return True
            time.sleep(0.3)
        return False

    def _open_game_white_list(self):
        self._maximize_browser_window()
        self._login()
        self._maximize_browser_window()
        self.open(self.WHITE_LIST_URL)
        self.sleep(2.0)

        if "game-white-list" not in self.get_current_url():
            self._click_sidebar_text("游戏管理", timeout=4)
            self._click_sidebar_text("游戏白名单", timeout=6)
            self.sleep(1.5)
            if "game-white-list" not in self.get_current_url():
                self.open(self.WHITE_LIST_URL)
                self.sleep(2.0)

        self.wait_for_element_visible(".app-main", timeout=20)
        self._wait_loading_done()
        self._wait_game_white_list_page()

    def _wait_game_white_list_page(self, timeout=15):
        deadline = time.time() + timeout
        while time.time() < deadline:
            snapshot = self._visible_text_snapshot()
            text = snapshot.get("text", "")
            compact_text = re.sub(r"\s+", "", text)
            if "游戏白名单" in compact_text and "用户ID" in compact_text and "新增" in compact_text:
                return
            time.sleep(0.5)

        snapshot = self._visible_text_snapshot()
        print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
        print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
        self.fail("未进入「游戏白名单」页面。")

    def _open_add_dialog(self):
        if not self._click_visible_text("新增", timeout=10):
            snapshot = self._visible_text_snapshot()
            print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
            print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
            self.fail("未找到「新增」按钮。")
        self._wait_dialog_visible()

    def _wait_dialog_visible(self, timeout=10):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self._visible_dialog_text():
                return
            time.sleep(0.3)
        self.fail("点击新增后未出现弹窗。")

    def _visible_dialog_text(self):
        return self.execute_script(
            r"""
            const dialogs = [...document.querySelectorAll('div[role="dialog"], .el-dialog')];
            for (const dialog of dialogs) {
                if (dialog.offsetParent === null) continue;
                const text = (dialog.innerText || dialog.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                if (text) return text;
            }
            return '';
            """
        )

    def _set_dialog_field(self, label_texts, value, required=True):
        labels = list(label_texts) if isinstance(label_texts, (list, tuple)) else [label_texts]
        js = r"""
        const labels = arguments[0];
        const value = String(arguments[1]);
        const norm = s => (s || '').replace(/\s+/g, '').trim();
        const nativeInputSetter = Object.getOwnPropertyDescriptor(
            window.HTMLInputElement.prototype, 'value'
        ).set;
        const nativeTextAreaSetter = Object.getOwnPropertyDescriptor(
            window.HTMLTextAreaElement.prototype, 'value'
        ).set;
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        function fill(control) {
            if (!control) return false;
            control.scrollIntoView({block: 'center'});
            control.focus();
            if (control.tagName === 'TEXTAREA') {
                nativeTextAreaSetter.call(control, '');
                control.dispatchEvent(new Event('input', {bubbles: true}));
                nativeTextAreaSetter.call(control, value);
            } else {
                nativeInputSetter.call(control, '');
                control.dispatchEvent(new Event('input', {bubbles: true}));
                nativeInputSetter.call(control, value);
            }
            control.dispatchEvent(new Event('input', {bubbles: true}));
            control.dispatchEvent(new Event('change', {bubbles: true}));
            control.blur();
            return true;
        }
        const dialogs = [...document.querySelectorAll('div[role="dialog"], .el-dialog')]
            .filter(visible);
        const dialog = dialogs[dialogs.length - 1];
        if (!dialog) return {ok:false, reason:'no dialog'};

        for (const item of dialog.querySelectorAll('.el-form-item')) {
            const itemText = norm(item.innerText || item.textContent);
            const label = item.querySelector('.el-form-item__label, label');
            const labelText = norm(label && label.textContent);
            const placeholders = [...item.querySelectorAll('input, textarea')]
                .map(control => norm(control.getAttribute('placeholder')))
                .filter(Boolean);
            const matched = labels.some(labelNeed => {
                const need = norm(labelNeed);
                return labelText.includes(need)
                    || itemText.includes(need)
                    || placeholders.some(placeholder => placeholder.includes(need));
            });
            if (!matched) continue;
            const control = item.querySelector('textarea')
                || item.querySelector('input.el-input__inner')
                || item.querySelector('input');
            if (fill(control)) return {ok:true, label: labelText || itemText};
        }

        for (const selector of ['textarea', 'input.el-input__inner', 'input']) {
            const control = [...dialog.querySelectorAll(selector)]
                .find(el => visible(el) && labels.some(labelNeed => {
                    const need = norm(labelNeed);
                    return norm(el.getAttribute('placeholder')).includes(need);
                }));
            if (fill(control)) return {ok:true, label:'placeholder'};
        }
        return {ok:false, reason:'field not found'};
        """
        ret = self.execute_script(js, labels, value)
        if ret and ret.get("ok"):
            print(f"[INFO] 已填写弹窗字段 {labels}: {value}")
            return True
        if required:
            self.fail(f"弹窗内未找到字段 {labels}，结果: {ret}")
        return False

    def _fill_add_dialog(self, user_id, remark):
        self._set_dialog_field(("用户ID", "用户 ID", "用户id", "UID"), user_id)
        self._set_dialog_field(("备注", "说明", "原因"), remark, required=False)

    def _click_dialog_cancel(self):
        return self._click_dialog_button(("取消", "取 消", "关闭", "关 闭"), timeout=4)

    def _click_dialog_confirm(self):
        if not self._click_dialog_button(("确定", "确 定", "保存", "提交"), timeout=8):
            self.fail("未找到弹窗确认按钮。")

    def _click_dialog_button(self, button_texts, timeout=8):
        js = r"""
        const wants = arguments[0].map(text => text.replace(/\s+/g, '').trim());
        const norm = s => (s || '').replace(/\s+/g, '').trim();
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        const dialogs = [...document.querySelectorAll('div[role="dialog"], .el-dialog')]
            .filter(visible);
        const dialog = dialogs[dialogs.length - 1];
        if (!dialog) return {ok:false, reason:'no dialog'};
        const buttons = [...dialog.querySelectorAll('button, .el-button')].filter(visible);
        for (const button of buttons) {
            const text = norm(button.innerText || button.textContent);
            if (!wants.some(want => text === want || text.includes(want))) continue;
            button.scrollIntoView({block: 'center'});
            button.click();
            return {ok:true, text};
        }
        const wantsConfirm = wants.some(want => ['确定', '保存', '提交'].includes(want));
        if (wantsConfirm) {
            const primary = [...dialog.querySelectorAll(
                'footer .el-button--primary, .el-dialog__footer .el-button--primary, button.el-button--primary'
            )].find(visible);
            if (primary) {
                primary.scrollIntoView({block: 'center'});
                primary.click();
                return {ok:true, text: norm(primary.innerText || primary.textContent), mode:'primary'};
            }
        }
        return {ok:false, buttons: buttons.map(btn => norm(btn.innerText || btn.textContent))};
        """
        deadline = time.time() + timeout
        last = None
        while time.time() < deadline:
            last = self.execute_script(js, list(button_texts))
            if last and last.get("ok"):
                print(f"[CLICK] 弹窗按钮: {last.get('text')!r}")
                self.sleep(0.6)
                return True
            time.sleep(0.3)
        print(f"[INFO] 未点击到弹窗按钮 {button_texts}: {last}")
        return False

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

    def _wait_submit_result(self, timeout=12):
        success_keywords = ("成功", "已添加", "已新增", "success")
        error_keywords = ("失败", "错误", "异常", "不存在", "已存在", "重复", "error", "failed")
        deadline = time.time() + timeout
        last_messages = []

        while time.time() < deadline:
            messages = self._read_message_text()
            if messages:
                last_messages = messages
                normalized = " ".join(messages).lower()
                if any(keyword in normalized for keyword in error_keywords):
                    self.fail(f"新增游戏白名单失败，页面消息: {messages}")
                if any(keyword in normalized for keyword in success_keywords):
                    self._wait_loading_done()
                    return messages
            if not self._is_confirm_button_loading() and not self._visible_dialog_text():
                self._wait_loading_done()
                return last_messages
            time.sleep(0.4)

        return last_messages

    def _is_confirm_button_loading(self):
        return bool(
            self.execute_script(
                r"""
                const dialogs = [...document.querySelectorAll('div[role="dialog"], .el-dialog')]
                    .filter(dialog => dialog.offsetParent !== null);
                const dialog = dialogs[dialogs.length - 1];
                if (!dialog) return false;
                const buttons = [...dialog.querySelectorAll('button, .el-button')];
                return buttons.some(button => {
                    const text = (button.innerText || button.textContent || '').replace(/\s+/g, '');
                    return ['确定', '保存', '提交'].some(want => text.includes(want))
                        && (button.classList.contains('is-loading')
                            || button.disabled
                            || button.getAttribute('aria-disabled') === 'true');
                });
                """
            )
        )

    def _query_user_id(self, user_id):
        filled = self.execute_script(
            r"""
            const userId = String(arguments[0]);
            const root = document.querySelector('.app-main') || document.body;
            const inputs = [...root.querySelectorAll('input.el-input__inner, input')];
            const input = inputs.find(el => {
                if (el.offsetParent === null) return false;
                const placeholder = (el.getAttribute('placeholder') || '').replace(/\s+/g, '');
                return placeholder.includes('用户ID') || placeholder.includes('用户id');
            }) || inputs[0];
            if (!input) return false;
            const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            input.scrollIntoView({block: 'center'});
            input.focus();
            setter.call(input, '');
            input.dispatchEvent(new Event('input', {bubbles: true}));
            setter.call(input, userId);
            input.dispatchEvent(new Event('input', {bubbles: true}));
            input.dispatchEvent(new Event('change', {bubbles: true}));
            input.blur();
            return true;
            """,
            user_id,
        )
        if not filled:
            self.fail("未找到列表「用户ID」查询输入框。")

        if not (
            self._click_visible_text("查询", timeout=3)
            or self._click_visible_text("搜索", timeout=3)
        ):
            self.fail("未找到「查询/搜索」按钮。")
        self._wait_loading_done()
        self.sleep(1.0)

    def _table_has_user_id(self, user_id):
        return bool(
            self.execute_script(
                r"""
                const userId = String(arguments[0]);
                const root = document.querySelector('.app-main') || document.body;
                const rows = root.querySelectorAll('.el-table__body tr, tbody tr');
                for (const row of rows) {
                    const text = (row.innerText || row.textContent || '').replace(/\s+/g, ' ').trim();
                    if (text.includes(userId)) return true;
                }
                const text = (root.innerText || root.textContent || '').replace(/\s+/g, ' ').trim();
                return text.includes(userId);
                """,
                user_id,
            )
        )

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
        print(f"[INFO] 已采集测试报告截图: {name}")

    def _set_report_context(self, user_id, remark, messages):
        self._kiti_report_context = "\n".join(
            [
                "操作类型: 新增游戏白名单",
                f"当前 URL: {self.get_current_url()}",
                f"用户 ID: {user_id}",
                f"备注: {remark}",
                f"真实提交: {self.SUBMIT_ADD}",
                f"页面消息: {messages}",
            ]
        )

    def test_add_game_white_list_user(self):
        user_id, remark = get_game_white_list_params(
            self.data,
            "test_game_white_list.py",
        )
        print(f"[INFO] 待新增游戏白名单用户: {user_id}, remark={remark!r}")
        allure.attach(
            json.dumps(
                {"user_id": user_id, "remark": remark, "submit": self.SUBMIT_ADD},
                ensure_ascii=False,
                indent=2,
            ),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )

        with allure.step("登录并进入游戏白名单页"):
            self._open_game_white_list()
        with allure.step("打开「新增白名单」弹窗"):
            self._open_add_dialog()
        with allure.step("填写用户 ID / 备注"):
            self._fill_add_dialog(user_id, remark)

        messages = []
        if self.SUBMIT_ADD:
            with allure.step("提交新增并校验列表中存在该用户"):
                self._click_dialog_confirm()
                messages = self._wait_submit_result()
                print(f"[INFO] 提交后页面消息: {messages}")
                self._query_user_id(user_id)
                if not self._table_has_user_id(user_id):
                    self._set_report_context(user_id, remark, messages)
                    self._capture_report_screenshot("游戏白名单新增结果")
                    self.fail(f"提交成功后未在游戏白名单列表中找到用户 ID: {user_id}")
                print("[PASS] 新增游戏白名单流程执行成功")
        else:
            with allure.step("KITI_GAME_WHITE_LIST_SUBMIT=0：取消提交，仅完成填写验证"):
                self._click_dialog_cancel()
                print("[INFO] KITI_GAME_WHITE_LIST_SUBMIT=0，仅完成填写验证，未提交。")

        self._set_report_context(user_id, remark, messages)
        self._capture_report_screenshot("游戏白名单新增结果")
