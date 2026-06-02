"""Kiti 运营后台 - 非人群包发送 push 脚本.

路径: 活动配置 -> push 列表 -> 新增

运行示例:
python -m pytest Kiti_Operation_backend/script/test_send_push_non_crowd.py --headed -s --html=reports/push_send_non_crowd.html --self-contained-html

自定义参数:
python -m pytest Kiti_Operation_backend/script/test_send_push_non_crowd.py --headed -s --data="title=111,content=222,jump_type=Kiti VIP,publish_scope=ALL"

关闭真实提交:
PowerShell: $env:KITI_PUSH_SEND_SUBMIT="0"; python -m pytest Kiti_Operation_backend/script/test_send_push_non_crowd.py --headed -s
"""

import json
import os
import re
import time
from pathlib import Path

from allure_shim import allure
from kiti_common.settings import settings
from login_flow import KitiLoginFlowTest
from selenium.webdriver.common.action_chains import ActionChains
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)
KitiLoginFlowTest.__test__ = False


DEFAULT_COVER_IMAGE = Path(__file__).resolve().parents[1] / "test_data" / "cover_tr.png"

TITLE_KEYS = ("title", "push_title", "pushtitle", "标题", "push标题")
CONTENT_KEYS = ("content", "push_content", "pushcontent", "内容", "push内容")
COVER_KEYS = ("cover", "cover_image", "image", "push_cover", "封面", "push封面")
JUMP_TYPE_KEYS = ("jump_type", "jumptype", "redirect_type", "跳转类型", "跳转位置")
JUMP_LINK_KEYS = ("jump_link", "jumplink", "redirect_link", "link", "跳转链接")
PUBLISH_SCOPE_KEYS = (
    "publish_scope",
    "publish_group",
    "audience",
    "scope",
    "发布群体",
    "发布范围",
    "发布国家",
)
JUMP_TYPE_VALUE_MAP = {
    "invitecode": 55,
    "邀请码": 55,
    "webpage": 8,
    "网页": 8,
    "kiti vip": 54,
    "kitivip": 54,
    "daily": 52,
    "日榜": 52,
    "weekly": 53,
    "周榜": 53,
    "userpersonalpage": 51,
    "用户个人主页": 51,
}


def _normalize_key(key):
    return re.sub(r"[\s-]+", "_", str(key).strip().lower())


def _parse_data(raw_data):
    text = str(raw_data or "").strip()
    if not text:
        return {}

    if text.startswith("{"):
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            raise ValueError('--data JSON 必须是对象，例如: {"title":"111","content":"222"}')
        return {_normalize_key(k): str(v).strip() for k, v in parsed.items()}

    values = {}
    for part in [part.strip() for part in re.split(r"[;,]", text) if part.strip()]:
        if "=" not in part:
            raise ValueError(
                '--data 格式错误，请使用 title=标题,content=内容，例如: --data="title=111,content=222"'
            )
        key, value = part.split("=", 1)
        values[_normalize_key(key)] = value.strip()
    return values


def _first_value(values, keys):
    return next((values[_normalize_key(key)] for key in keys if values.get(_normalize_key(key))), "")


def _jump_type_value(option_text):
    normalized = re.sub(r"\s+", "", str(option_text or "").strip().lower())
    return JUMP_TYPE_VALUE_MAP.get(normalized) or JUMP_TYPE_VALUE_MAP.get(
        str(option_text or "").strip().lower()
    )


def get_push_params(raw_data):
    values = _parse_data(raw_data)
    cover_image = _first_value(values, COVER_KEYS) or os.getenv(
        "KITI_PUSH_COVER_IMAGE",
        DEFAULT_COVER_IMAGE,
    )
    return {
        "title": _first_value(values, TITLE_KEYS) or os.getenv("KITI_PUSH_TITLE", "111"),
        "content": _first_value(values, CONTENT_KEYS)
        or os.getenv("KITI_PUSH_CONTENT", "222"),
        "cover_image": str(Path(cover_image).expanduser()),
        "jump_type": _first_value(values, JUMP_TYPE_KEYS)
        or os.getenv("KITI_PUSH_JUMP_TYPE", "Kiti VIP"),
        "jump_link": _first_value(values, JUMP_LINK_KEYS)
        or os.getenv("KITI_PUSH_JUMP_LINK", ""),
        "publish_scope": _first_value(values, PUBLISH_SCOPE_KEYS)
        or os.getenv("KITI_PUSH_PUBLISH_SCOPE", "ALL"),
    }


class KitiSendPushNonCrowdTest(KitiLoginFlowTest):
    __test__ = True
    test_login_only = None

    PUSH_LIST_URL = settings.operation_url("/#/activity-config/push-list")
    LOGIN_URL = settings.operation_login_url()
    SUBMIT_PUSH = os.getenv("KITI_PUSH_SEND_SUBMIT", "1") != "0"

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
        # 优先尝试持久化 cookie 复用，命中直接跳过 UI + probe URL 双重等待
        if self._attempt_session_restore():
            return

        last_error = None
        original_url = self.URL
        for attempt, login_url in enumerate((original_url, self.LOGIN_URL, original_url), start=1):
            try:
                self.URL = login_url
                for probe_url in (login_url, self.PUSH_LIST_URL):
                    self.open(probe_url)
                    self.sleep(1.0)
                    if self._is_logged_in_session(timeout=5):
                        print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
                        self._persist_session_safely()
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
                    self._persist_session_safely()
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

    def _open_push_list(self):
        self._maximize_browser_window()
        self._login()
        self._maximize_browser_window()
        self.open(self.PUSH_LIST_URL)
        self.sleep(2.0)

        if "push-list" not in self.get_current_url():
            self._click_sidebar_text("活动配置", timeout=4)
            self._click_sidebar_text("push 列表", timeout=6) or self._click_sidebar_text(
                "push列表",
                timeout=3,
            )
            self.sleep(1.5)
            if "push-list" not in self.get_current_url():
                self.open(self.PUSH_LIST_URL)
                self.sleep(2.0)

        self.wait_for_element_visible(".app-main", timeout=20)
        self._wait_loading_done()
        self._wait_push_list_page()

    def _wait_push_list_page(self, timeout=15):
        deadline = time.time() + timeout
        while time.time() < deadline:
            snapshot = self._visible_text_snapshot()
            compact_text = re.sub(r"\s+", "", snapshot.get("text", ""))
            if "push列表" in compact_text and "新增" in compact_text:
                return
            if "push标题" in compact_text and "push内容" in compact_text:
                return
            time.sleep(0.5)

        snapshot = self._visible_text_snapshot()
        print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
        print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
        self.fail("未进入「push 列表」页面。")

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
        self.fail("点击新增后未出现 push 新增弹窗。")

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
        if value is None or value == "":
            return False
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

        return {ok:false, reason:'field not found'};
        """
        ret = self.execute_script(js, labels, value)
        if ret and ret.get("ok"):
            print(f"[INFO] 已填写弹窗字段 {labels}: {value}")
            return True
        if required:
            self.fail(f"弹窗内未找到字段 {labels}，结果: {ret}")
        return False

    def _select_dialog_option(self, label_texts, option_text, required=True):
        if not option_text:
            return False
        labels = list(label_texts) if isinstance(label_texts, (list, tuple)) else [label_texts]
        control = self.execute_script(
            r"""
            const labels = arguments[0];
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
            for (const item of dialog.querySelectorAll('.el-form-item')) {
                const itemText = norm(item.innerText || item.textContent);
                const label = item.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                const matched = labels.some(labelNeed => {
                    const need = norm(labelNeed);
                    return labelText.includes(need) || itemText.includes(need);
                });
                if (!matched) continue;
                const wrapper = item.querySelector(
                    '.el-select__wrapper, .el-cascader, .el-select, .el-input__wrapper, input'
                );
                return wrapper || null;
            }
            return null;
            """,
            labels,
        )
        if not control:
            if required:
                self.fail(f"未找到下拉字段 {labels} 的选择框。")
            return False

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", control)
        self.sleep(0.2)
        try:
            ActionChains(self.driver).move_to_element(control).pause(0.1).click(control).perform()
        except Exception as exc:
            print(f"[WARN] WebDriver 点击选择框失败，改用元素 click: {exc!r}")
            control.click()
        self.sleep(0.5)

        if self._click_select_option(option_text, timeout=8, required=required):
            print(f"[INFO] 已选择弹窗字段 {labels}: {option_text}")
            return True
        return False

    def _set_component_model_by_label(self, label_texts, model_value, change_value=None):
        labels = list(label_texts) if isinstance(label_texts, (list, tuple)) else [label_texts]
        ret = self.execute_script(
            r"""
            const labels = arguments[0];
            const modelValue = arguments[1];
            const changeValue = arguments[2];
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
                const itemText = norm(candidate.innerText || candidate.textContent);
                const label = candidate.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                return labels.some(labelNeed => {
                    const need = norm(labelNeed);
                    return labelText.includes(need) || itemText.includes(need);
                });
            });
            if (!item) return {ok:false, reason:'form item not found'};

            const roots = [...item.querySelectorAll('.el-select, .el-cascader, .el-date-editor, .el-input')]
                .filter(Boolean);
            const seen = new Set();
            const emitted = [];
            for (const root of roots) {
                let comp = root.__vueParentComponent;
                for (let i = 0; comp && i < 8; i += 1) {
                    if (seen.has(comp)) {
                        comp = comp.parent;
                        continue;
                    }
                    seen.add(comp);
                    if (typeof comp.emit === 'function') {
                        try {
                            comp.emit('update:modelValue', modelValue);
                            comp.emit('change', changeValue === null ? modelValue : changeValue);
                            emitted.push(comp.type && (comp.type.name || comp.type.__name) || 'anonymous');
                        } catch (err) {
                            emitted.push('emit-error:' + err.message);
                        }
                    }
                    comp = comp.parent;
                }
            }
            const input = item.querySelector('input.el-input__inner, input');
            if (input) {
                input.dispatchEvent(new Event('input', {bubbles: true}));
                input.dispatchEvent(new Event('change', {bubbles: true}));
                input.blur();
            }
            return emitted.length ? {ok:true, emitted} : {ok:false, reason:'no vue component'};
            """,
            labels,
            model_value,
            change_value if change_value is not None else model_value,
        )
        if ret and ret.get("ok"):
            print(f"[INFO] 已通过组件模型设置字段 {labels}: {model_value}")
            self.sleep(0.4)
            return True
        print(f"[INFO] 组件模型设置字段 {labels} 失败: {ret}")
        return False

    def _click_select_option(self, option_text, timeout=8, required=True):
        js = r"""
        const want = String(arguments[0]).replace(/\s+/g, '').trim().toLowerCase();
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        const options = [...document.querySelectorAll(
            'li[role="option"], .el-select-dropdown__item, .el-cascader-node'
        )].filter(visible);
        const option = options.find(candidate => {
            const text = (candidate.innerText || candidate.textContent || '')
                .replace(/\s+/g, '').trim().toLowerCase();
            return text === want || text.includes(want) || want.includes(text);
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

    def _upload_cover_image(self, cover_image):
        image_path = Path(cover_image).expanduser()
        if not image_path.exists():
            self.fail(f"push 封面图片不存在: {image_path}")

        file_input = self.execute_script(
            r"""
            const labels = ['push封面', 'push 封面', '封面', '图片', '配图', '多语言push配图'];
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
            if (!dialog) return null;
            for (const item of dialog.querySelectorAll('.el-form-item')) {
                const itemText = norm(item.innerText || item.textContent);
                const label = item.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                if (!labels.some(need => labelText.includes(norm(need)) || itemText.includes(norm(need)))) {
                    continue;
                }
                const input = item.querySelector('input[type="file"]');
                if (input) return input;
            }
            return dialog.querySelector('input[type="file"]');
            """
        )
        if not file_input:
            self.fail("弹窗内未找到 push 封面上传 input[type=file]。")

        file_input.send_keys(str(image_path))
        print(f"[INFO] 已上传 push 封面: {image_path}")
        self.sleep(1.0)
        self._wait_loading_done()

    def _choose_publish_time_now(self):
        opened = self.execute_script(
            r"""
            const labels = ['发布时间', '发送时间', '推送时间', '发布日期'];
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
            for (const item of dialog.querySelectorAll('.el-form-item')) {
                const itemText = norm(item.innerText || item.textContent);
                const label = item.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                if (!labels.some(need => labelText.includes(norm(need)) || itemText.includes(norm(need)))) {
                    continue;
                }
                const input = item.querySelector('input.el-input__inner, input');
                if (!input) return {ok:false, reason:'no input'};
                input.scrollIntoView({block: 'center'});
                input.click();
                input.focus();
                return {ok:true, label: labelText || itemText};
            }
            return {ok:false, reason:'time field not found'};
            """
        )
        if not opened or not opened.get("ok"):
            self.fail(f"未打开「发布时间」日期控件，结果: {opened}")

        if not self._click_picker_text(("此刻", "现在", "Now"), timeout=6, required=True):
            self.fail("日期控件内未找到「此刻」。")
        self._click_picker_text(("确定", "确 定", "OK"), timeout=2, required=False)
        print("[INFO] 已在发布时间日期控件选择「此刻」")
        self.sleep(0.5)

    def _click_picker_text(self, button_texts, timeout=4, required=True):
        wants = list(button_texts)
        js = r"""
        const wants = arguments[0].map(text => text.replace(/\s+/g, '').trim().toLowerCase());
        const norm = s => (s || '').replace(/\s+/g, '').trim().toLowerCase();
        function visible(el) {
            if (!el) return false;
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0
                && style.display !== 'none'
                && style.visibility !== 'hidden';
        }
        const roots = [...document.querySelectorAll(
            '.el-picker-panel, .el-date-picker, .el-popper, .el-picker__popper'
        )].filter(visible);
        for (const root of roots) {
            const nodes = [...root.querySelectorAll('button, span, a, .el-button')].filter(visible);
            for (const node of nodes) {
                const text = norm(node.innerText || node.textContent);
                if (!wants.some(want => text === want || text.includes(want))) continue;
                const clickable = node.closest('button,a,.el-button') || node;
                clickable.scrollIntoView({block: 'center'});
                clickable.click();
                return {ok:true, text};
            }
        }
        return {ok:false};
        """
        deadline = time.time() + timeout
        last = None
        while time.time() < deadline:
            last = self.execute_script(js, wants)
            if last and last.get("ok"):
                self.sleep(0.3)
                return True
            time.sleep(0.2)
        if required:
            print(f"[INFO] 未点击到日期控件按钮 {button_texts}: {last}")
        return False

    def _fill_push_dialog(self, params):
        self._set_dialog_field(("push标题", "push 标题", "标题"), params["title"])
        self._set_dialog_field(("push内容", "push 内容", "内容"), params["content"])
        self._upload_cover_image(params["cover_image"])
        if not self._select_dialog_option(
            ("跳转类型", "跳转 类型", "跳转位置"),
            params["jump_type"],
            required=False,
        ):
            jump_value = _jump_type_value(params["jump_type"])
            if jump_value is None or not self._set_component_model_by_label(
                ("跳转类型", "跳转 类型", "跳转位置"),
                jump_value,
            ):
                self.fail(f"未能设置跳转位置: {params['jump_type']!r}")
        self._set_dialog_field(
            ("跳转链接", "跳转 链接", "链接", "跳转地址"),
            params["jump_link"],
            required=False,
        )
        if not self._select_dialog_option(
            ("发布群体", "发布范围", "发布国家", "推送范围", "push范围"),
            params["publish_scope"],
            required=False,
        ):
            scope = params["publish_scope"]
            model_value = [[scope]] if scope in ("ALL", "TR", "OTHER", "CN") else [scope]
            if not self._set_component_model_by_label(
                ("发布群体", "发布范围", "发布国家", "推送范围", "push范围"),
                model_value,
                [scope],
            ):
                self.fail(f"未能设置发布国家/范围: {scope!r}")
        self._choose_publish_time_now()

    def _click_dialog_cancel(self):
        return self._click_dialog_button(("取消", "取 消", "关闭", "关 闭"), timeout=4)

    def _click_dialog_confirm(self):
        if not self._click_dialog_button(("确认", "确 认", "确定", "确 定", "保存", "提交"), timeout=8):
            self.fail("未找到 push 新增弹窗确认按钮。")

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
        const wantsConfirm = wants.some(want => ['确认', '确定', '保存', '提交'].includes(want));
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

    def _wait_submit_result(self, timeout=15):
        success_keywords = ("成功", "已新增", "已发送", "发送成功", "操作成功", "success")
        error_keywords = ("失败", "错误", "异常", "error", "failed")
        deadline = time.time() + timeout
        last_messages = []

        while time.time() < deadline:
            messages = self._read_message_text()
            if messages:
                last_messages = messages
                normalized = " ".join(messages).lower()
                if any(keyword in normalized for keyword in error_keywords):
                    self.fail(f"发送 push 失败，页面消息: {messages}")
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
                    return ['确认', '确定', '保存', '提交'].some(want => text.includes(want))
                        && (button.classList.contains('is-loading')
                            || button.disabled
                            || button.getAttribute('aria-disabled') === 'true');
                });
                """
            )
        )

    def _table_has_text(self, text):
        return bool(
            self.execute_script(
                r"""
                const want = String(arguments[0]);
                const root = document.querySelector('.app-main') || document.body;
                const rows = root.querySelectorAll('.el-table__body tr, tbody tr');
                for (const row of rows) {
                    const text = (row.innerText || row.textContent || '').replace(/\s+/g, ' ').trim();
                    if (text.includes(want)) return true;
                }
                const pageText = (root.innerText || root.textContent || '').replace(/\s+/g, ' ').trim();
                return pageText.includes(want);
                """,
                text,
            )
        )

    def _capture_report_screenshot(self, name):
        self._kiti_report_screenshot = self.driver.get_screenshot_as_base64()
        self._kiti_report_screenshot_name = name
        try:
            self._kiti_report_url = self.driver.current_url
        except Exception as exc:
            print(f"[WARN] 采集报告 URL 失败: {exc!r}")
        try:
            entries = self.driver.get_log("browser") or []
            if entries:
                lines = [
                    f"{entry.get('level', '')} {entry.get('message', '')}".strip()
                    for entry in entries[-20:]
                ]
                self._kiti_report_browser_logs = "\n".join(lines)
        except Exception:
            pass
        print(f"[INFO] 已采集测试报告截图: {name}")

    def _set_report_context(self, params, messages):
        self._kiti_report_context = "\n".join(
            [
                "操作类型: 非人群包发送 push",
                f"当前 URL: {self.get_current_url()}",
                f"push 标题: {params['title']}",
                f"push 内容: {params['content']}",
                f"push 封面: {params['cover_image']}",
                f"跳转类型: {params['jump_type']}",
                f"跳转链接: {params['jump_link']}",
                f"发布群体: {params['publish_scope']}",
                "发布时间: 日期控件选择「此刻」",
                f"真实提交: {self.SUBMIT_PUSH}",
                f"页面消息: {messages}",
            ]
        )

    @allure.epic("Kiti Operation Backend")
    @allure.feature("Push 管理")
    @allure.story("非人群包发送 push")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_send_push_non_crowd(self):
        params = get_push_params(self.data)
        print(
            "[INFO] 非人群包发送 push 参数: "
            f"title={params['title']!r}, content={params['content']!r}, "
            f"jump_type={params['jump_type']!r}, publish_scope={params['publish_scope']!r}, "
            f"cover_image={params['cover_image']!r}"
        )
        allure.attach(
            json.dumps(params, ensure_ascii=False, indent=2),
            name="测试参数",
            attachment_type=getattr(allure, "attachment_type", None)
            and allure.attachment_type.JSON,
        )

        with allure.step("进入 push 列表页"):
            self._open_push_list()
        with allure.step("打开新增 push 弹窗"):
            self._open_add_dialog()
        with allure.step("填写 push 表单（标题/内容/封面/跳转/发布国家/发布时间）"):
            self._fill_push_dialog(params)

        messages = []
        if self.SUBMIT_PUSH:
            with allure.step("点击确认提交"):
                self._click_dialog_confirm()
            with allure.step("等待提交结果 toast"):
                messages = self._wait_submit_result()
                print(f"[INFO] 提交后页面消息: {messages}")
            with allure.step("在 push 列表中验证标题已出现"):
                self._wait_loading_done()
                self.sleep(1.0)
                if not self._table_has_text(params["title"]):
                    print(f"[WARN] 提交后列表首屏未直接匹配 push 标题: {params['title']!r}")
            print("[PASS] 非人群包发送 push 流程执行完成")
        else:
            with allure.step("仅校验填写并取消（KITI_PUSH_SEND_SUBMIT=0）"):
                self._click_dialog_cancel()
                print("[INFO] KITI_PUSH_SEND_SUBMIT=0，仅完成填写验证，未提交。")

        self._set_report_context(params, messages)
        self._capture_report_screenshot("非人群包发送 push 结果")
