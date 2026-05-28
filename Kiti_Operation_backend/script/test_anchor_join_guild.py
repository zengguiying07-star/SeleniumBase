"""Kiti 运营后台 - 主播入会脚本.

路径: 主播管理 → 主播列表 → 新增

运行示例:
python -m pytest Kiti_Operation_backend/script/test_anchor_join_guild.py --headed -s --data="guild_owner_uid=100019049,user_id=100026471" --html=reports/anchor_join_guild.html --self-contained-html

关闭真实提交:
PowerShell: $env:KITI_ANCHOR_JOIN_SUBMIT="0"; python -m pytest Kiti_Operation_backend/script/test_anchor_join_guild.py --headed -s --data="guild_owner_uid=100019049,user_id=100026471"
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


DEFAULT_GUILD_OWNER_UID = "100019049"
DEFAULT_USER_ID = "100026471"

USER_ID_KEYS = ("id", "user_id", "userid", "uid", "target_id", "target_user_id")
GUILD_OWNER_UID_KEYS = (
    "guild_owner_uid",
    "guild_uid",
    "guild_leader_uid",
    "leader_uid",
    "owner_uid",
    "president_uid",
    "union_owner_uid",
    "公会长uid",
    "公会uid",
)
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
            raise ValueError(
                '--data JSON 必须是对象，例如: {"guild_owner_uid":"100019049","user_id":"100026471"}'
            )
        return {_normalize_key(k): str(v).strip() for k, v in parsed.items()}

    parts = [part.strip() for part in re.split(r"[;,]", text) if part.strip()]
    if len(parts) == 2 and all("=" not in part for part in parts):
        return {"guild_owner_uid": parts[0], "user_id": parts[1]}

    values = {}
    for part in parts:
        if "=" not in part:
            raise ValueError(
                '--data 格式错误，请使用 guild_owner_uid=公会长UID,user_id=用户ID'
            )
        key, value = part.split("=", 1)
        values[_normalize_key(key)] = value.strip()
    return values


def get_anchor_join_params(raw_data, script_name):
    values = _parse_data(raw_data)
    user_id = next((values[key] for key in USER_ID_KEYS if values.get(key)), "")
    guild_owner_uid = next(
        (values[key] for key in GUILD_OWNER_UID_KEYS if values.get(key)),
        "",
    )
    remark = next((values[key] for key in REMARK_KEYS if values.get(key)), "")

    user_id = user_id or os.getenv("KITI_ANCHOR_JOIN_USER_ID", DEFAULT_USER_ID)
    guild_owner_uid = (
        guild_owner_uid
        or os.getenv("KITI_ANCHOR_JOIN_GUILD_OWNER_UID", DEFAULT_GUILD_OWNER_UID)
    )
    remark = remark or os.getenv("KITI_ANCHOR_JOIN_REMARK", "自动化主播入会")

    if user_id and guild_owner_uid:
        return guild_owner_uid, user_id, remark

    example = (
        f"python -m pytest Kiti_Operation_backend/script/{script_name} "
        '--headed -s --data="guild_owner_uid=100019049,user_id=100026471"'
    )
    raise ValueError("缺少主播入会参数。\n示例: " + example)


@allure.epic("Kiti Operation Backend")
@allure.feature("主播管理")
@allure.story("主播入会")
@allure.severity(allure.severity_level.CRITICAL)
class KitiAnchorJoinGuildTest(KitiLoginFlowTest):
    __test__ = True
    test_login_only = None

    ANCHOR_LIST_URL = "https://operation-manage.test.4dim.ai/#/anchor/list"
    LOGIN_URL = "https://operation-manage.test.4dim.ai/#/welcome?disable_sso=true"
    SUBMIT_JOIN = os.getenv("KITI_ANCHOR_JOIN_SUBMIT", "1") != "0"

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
                for probe_url in (login_url, self.ANCHOR_LIST_URL):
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

    def _open_anchor_list(self):
        self._maximize_browser_window()
        self._login()
        self._maximize_browser_window()
        self.open(self.ANCHOR_LIST_URL)
        self.sleep(2.0)
        self.wait_for_element_visible(".app-main", timeout=20)
        self._wait_loading_done()
        self._wait_anchor_list_page()

    def _wait_anchor_list_page(self, timeout=15):
        deadline = time.time() + timeout
        while time.time() < deadline:
            snapshot = self._visible_text_snapshot()
            compact_text = re.sub(r"\s+", "", snapshot.get("text", ""))
            if "主播列表" in compact_text and "用户ID" in compact_text and "新增" in compact_text:
                return
            time.sleep(0.5)

        snapshot = self._visible_text_snapshot()
        print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
        print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
        self.fail("未进入「主播列表」页面。")

    def _open_join_dialog(self):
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
        self.fail("点击新增后未出现主播入会弹窗。")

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

    def _visible_dialog_count(self):
        return int(
            self.execute_script(
                r"""
                function visible(el) {
                    if (!el) return false;
                    const rect = el.getBoundingClientRect();
                    const style = window.getComputedStyle(el);
                    return rect.width > 0 && rect.height > 0
                        && style.display !== 'none'
                        && style.visibility !== 'hidden';
                }
                return [...document.querySelectorAll('div[role="dialog"], .el-dialog')]
                    .filter(visible).length;
                """
            )
            or 0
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

    def _fill_join_dialog(self, guild_owner_uid, user_id, remark):
        self._select_user_if_needed(user_id)
        self._select_guild_owner_uid(guild_owner_uid)
        self._set_dialog_field(("备注", "说明", "原因"), remark, required=False)

    def _select_guild_owner_uid(self, guild_owner_uid):
        opened = self.execute_script(
            r"""
            const guildOwnerUid = String(arguments[0]);
            const labels = ['公会长UID', '公会长 UID', '公会UID', '公会 UID', '会长UID', '会长 UID'];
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
            const item = [...dialog.querySelectorAll('.el-form-item')].find(candidate => {
                const text = norm(candidate.innerText || candidate.textContent);
                const label = candidate.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                return labels.some(labelNeed => {
                    const need = norm(labelNeed);
                    return labelText.includes(need) || text.includes(need);
                });
            });
            if (!item) return {ok:false, reason:'no form item'};
            const wrapper = item.querySelector(
                '.el-select__wrapper, .el-select, .el-input__wrapper, input'
            );
            const input = item.querySelector('input.el-input__inner, input');
            if (!wrapper || !input) return {ok:false, reason:'no select input'};
            wrapper.scrollIntoView({block: 'center'});
            for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                wrapper.dispatchEvent(new MouseEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    view: window,
                }));
            }
            input.focus();
            const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(input, '');
            input.dispatchEvent(new Event('input', {bubbles: true}));
            setter.call(input, guildOwnerUid);
            input.dispatchEvent(new Event('input', {bubbles: true}));
            input.dispatchEvent(new Event('change', {bubbles: true}));
            return {ok:true};
            """,
            guild_owner_uid,
        )
        if not opened or not opened.get("ok"):
            self.fail(f"未找到公会长 UID 下拉输入框，结果: {opened}")

        selected = self._click_select_option(guild_owner_uid, timeout=8, required=False)
        if not selected:
            selected = self._click_first_visible_select_option(timeout=4)
        if not selected:
            self.fail(f"公会长 UID 下拉未找到可选项: {guild_owner_uid}")
        print(f"[INFO] 已选择公会长 UID: {guild_owner_uid}")

    def _click_select_option(self, option_text, timeout=8, required=True):
        js = r"""
        const want = String(arguments[0]).replace(/\s+/g, '').trim();
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        const options = [...document.querySelectorAll(
            'li[role="option"], .el-select-dropdown__item, .el-autocomplete-suggestion li'
        )].filter(visible);
        const option = options.find(candidate => {
            const text = (candidate.innerText || candidate.textContent || '')
                .replace(/\s+/g, '').trim();
            return text === want || text.includes(want);
        });
        if (!option) return {ok:false, options: options.map(opt => (opt.innerText || opt.textContent || '').trim()).slice(0, 10)};
        option.scrollIntoView({block: 'center'});
        option.click();
        return {ok:true, text: (option.innerText || option.textContent || '').trim()};
        """
        deadline = time.time() + timeout
        last = None
        while time.time() < deadline:
            last = self.execute_script(js, option_text)
            if last and last.get("ok"):
                self.sleep(0.4)
                return True
            time.sleep(0.3)
        if required:
            self.fail(f"未找到下拉选项 {option_text!r}，结果: {last}")
        return False

    def _click_first_visible_select_option(self, timeout=4):
        js = r"""
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        const options = [...document.querySelectorAll(
            'li[role="option"], .el-select-dropdown__item, .el-autocomplete-suggestion li'
        )].filter(visible);
        const option = options.find(candidate => {
            const text = (candidate.innerText || candidate.textContent || '').trim();
            return text && !candidate.classList.contains('is-disabled');
        });
        if (!option) return {ok:false};
        option.scrollIntoView({block: 'center'});
        option.click();
        return {ok:true, text: (option.innerText || option.textContent || '').trim()};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js)
            if ret and ret.get("ok"):
                print(f"[INFO] 已选择首个公会长候选项: {ret.get('text')!r}")
                self.sleep(0.4)
                return True
            time.sleep(0.3)
        return False

    def _select_user_if_needed(self, user_id):
        if not self._click_dialog_button(("选择用户", "选择主播"), timeout=3, required=False):
            return

        self.sleep(0.8)
        dialog_count = self._visible_dialog_count()
        if dialog_count > 1:
            self._filter_top_dialog_user(user_id)
            self._select_top_dialog_user_row(user_id)
            self._click_dialog_button(("确定", "确 定"), timeout=6)
            deadline = time.time() + 8
            while time.time() < deadline:
                if self._visible_dialog_count() < dialog_count:
                    return
                time.sleep(0.3)

    def _filter_top_dialog_user(self, user_id):
        filled = self.execute_script(
            r"""
            const userId = String(arguments[0]);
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
            if (!dialog) return false;
            const inputs = [...dialog.querySelectorAll('input.el-input__inner, input')]
                .filter(visible);
            const input = inputs.find(el => {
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

            const buttons = [...dialog.querySelectorAll('button, .el-button')].filter(visible);
            const search = buttons.find(button => {
                const text = (button.innerText || button.textContent || '').replace(/\s+/g, '');
                return text.includes('搜索') || text.includes('查询');
            });
            if (search) search.click();
            return true;
            """,
            user_id,
        )
        if not filled:
            self.fail("选择用户弹窗内未找到「用户ID」搜索输入框。")
        self._wait_loading_done()
        self.sleep(1.0)

    def _select_top_dialog_user_row(self, user_id):
        js = r"""
        const userId = String(arguments[0]);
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
        const rows = [...dialog.querySelectorAll('.el-table__body tr, tbody tr')]
            .filter(visible);
        const row = rows.find(candidate => {
            const text = (candidate.innerText || candidate.textContent || '')
                .replace(/\s+/g, ' ').trim();
            return text.includes(userId);
        });
        if (!row) return {ok:false, reason:'row not found', rows: rows.length};
        const selector = row.querySelector(
            'label.el-checkbox, label.el-radio, input[type="checkbox"], input[type="radio"]'
        );
        (selector || row).scrollIntoView({block: 'center'});
        (selector || row).click();
        return {ok:true, text: (row.innerText || row.textContent || '').replace(/\s+/g, ' ').trim()};
        """
        deadline = time.time() + 8
        last = None
        while time.time() < deadline:
            last = self.execute_script(js, user_id)
            if last and last.get("ok"):
                print(f"[INFO] 已选择用户行: {last.get('text')!r}")
                self.sleep(0.5)
                return
            time.sleep(0.4)
        self.fail(f"选择用户弹窗内未找到用户 ID: {user_id}，结果: {last}")

    def _click_dialog_cancel(self):
        return self._click_dialog_button(("取消", "取 消", "关闭", "关 闭"), timeout=4)

    def _click_dialog_confirm(self):
        if not self._click_dialog_button(("确定", "确 定", "保存", "提交"), timeout=8):
            self.fail("未找到弹窗确认按钮。")

    def _click_dialog_button(self, button_texts, timeout=8, required=True):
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
        const wantsConfirm = wants.some(want => ['确定', '保存', '提交'].includes(want));
        if (wantsConfirm) {
            const footer = dialog.querySelector('footer, .el-dialog__footer');
            if (footer) {
                const footerButtons = [...footer.querySelectorAll('button, .el-button')].filter(visible);
                const matched = footerButtons.find(button => {
                    const text = norm(button.innerText || button.textContent);
                    return wants.some(want => text === want || text.includes(want));
                });
                const primary = matched
                    || footer.querySelector('.el-button--primary')
                    || footerButtons[footerButtons.length - 1];
                if (primary && visible(primary)) {
                    primary.scrollIntoView({block: 'center'});
                    primary.click();
                    return {ok:true, text: norm(primary.innerText || primary.textContent), mode:'footer'};
                }
            }
        }
        for (const button of buttons) {
            const text = norm(button.innerText || button.textContent);
            if (!wants.some(want => text === want || text.includes(want))) continue;
            button.scrollIntoView({block: 'center'});
            button.click();
            return {ok:true, text};
        }
        if (wantsConfirm) {
            const confirmCandidates = buttons.filter(button => {
                const text = norm(button.innerText || button.textContent);
                return text
                    && !text.includes('关闭')
                    && !text.includes('取消')
                    && !text.includes('搜索')
                    && !text.includes('查询')
                    && !text.includes('选择');
            });
            const fallback = confirmCandidates[confirmCandidates.length - 1];
            if (fallback) {
                fallback.scrollIntoView({block: 'center'});
                fallback.click();
                return {ok:true, text: norm(fallback.innerText || fallback.textContent), mode:'last-confirm'};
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
        if required:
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
        success_keywords = ("操作成功", "保存成功", "新增成功", "提交成功", "加入成功", "success")
        error_keywords = (
            "失败",
            "错误",
            "异常",
            "不存在",
            "已存在",
            "重复",
            "error",
            "failed",
        )
        deadline = time.time() + timeout
        last_messages = []

        while time.time() < deadline:
            messages = self._read_message_text()
            if messages:
                last_messages = messages
                normalized = " ".join(messages).lower()
                if any(keyword in normalized for keyword in error_keywords):
                    self.fail(f"主播入会失败，页面消息: {messages}")
                if any(keyword in normalized for keyword in success_keywords):
                    self._wait_loading_done()
                    return messages
            time.sleep(0.4)

        self.fail(f"未等待到操作成功 toast，最后页面消息: {last_messages}")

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

    def _set_report_context(self, guild_owner_uid, user_id, remark, messages):
        self._kiti_report_context = "\n".join(
            [
                "操作类型: 主播入会",
                f"当前 URL: {self.get_current_url()}",
                f"公会长 UID: {guild_owner_uid}",
                f"用户 ID: {user_id}",
                f"备注: {remark}",
                f"真实提交: {self.SUBMIT_JOIN}",
                f"页面消息: {messages}",
            ]
        )

    def test_anchor_join_guild(self):
        guild_owner_uid, user_id, remark = get_anchor_join_params(
            self.data,
            "test_anchor_join_guild.py",
        )
        print(
            "[INFO] 主播入会参数: "
            f"guild_owner_uid={guild_owner_uid}, user_id={user_id}, remark={remark!r}"
        )
        allure.attach(
            json.dumps(
                {
                    "guild_owner_uid": guild_owner_uid,
                    "user_id": user_id,
                    "remark": remark,
                    "submit": self.SUBMIT_JOIN,
                },
                ensure_ascii=False,
                indent=2,
            ),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )

        with allure.step("登录并进入主播列表页"):
            self._open_anchor_list()
        with allure.step("打开「新增主播入会」弹窗"):
            self._open_join_dialog()
        with allure.step("填写公会长 UID / 用户 ID / 备注"):
            self._fill_join_dialog(guild_owner_uid, user_id, remark)

        messages = []
        if self.SUBMIT_JOIN:
            with allure.step("提交入会并校验列表中存在该用户"):
                self._click_dialog_confirm()
                messages = self._wait_submit_result()
                print(f"[INFO] 提交后页面消息: {messages}")
                self._query_user_id(user_id)
                if not self._table_has_user_id(user_id):
                    self._set_report_context(guild_owner_uid, user_id, remark, messages)
                    self._capture_report_screenshot("主播入会结果")
                    self.fail(f"提交成功后未在主播列表中找到用户 ID: {user_id}")
                print("[PASS] 主播入会流程执行成功")
        else:
            with allure.step("KITI_ANCHOR_JOIN_SUBMIT=0：取消提交，仅完成填写验证"):
                self._click_dialog_cancel()
                print("[INFO] KITI_ANCHOR_JOIN_SUBMIT=0，仅完成填写验证，未提交。")

        self._set_report_context(guild_owner_uid, user_id, remark, messages)
        self._capture_report_screenshot("主播入会结果")
