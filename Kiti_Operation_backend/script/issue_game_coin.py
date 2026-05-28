"""Kiti 运营后台 - 单笔发放游戏币脚本.

路径: 支付 & 货币相关 → 货币管理 → 货币发放 → 单笔发放
变动数额: 可用余额、有效期、是否弹窗

运行示例:
python -m pytest examples/Kiti_Operation_backend/issue_game_coin.py --headed -s --data="id=100019417,amount=1000"
"""

import base64
import json
import re
import time

from allure_shim import allure
from issue_params import get_issue_params
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)


@allure.epic("Kiti Operation Backend")
@allure.feature("货币管理")
@allure.story("单笔发放游戏币")
@allure.severity(allure.severity_level.CRITICAL)
class KitiIssueGameCoinTest(BaseCase):
    URL = "https://operation-manage.test.4dim.ai/#/welcome?disable_sso=true"
    USERNAME = "hemanning"
    PASSWORD = "123456"
    MAX_RETRY = 6

    # 游戏币「变动数额」内为单选框：有效期选永久 (value=1)，是否弹窗选否 (value=false)
    FROZEN_BALANCE = "0"
    REASON = "测试"
    OP_TITLE = "后台发放"
    CURRENCY_TYPE = "游戏币"
    CHANGE_TYPE = "增加"
    CURRENCY_ISSUE_URL = (
        "https://operation-manage.test.4dim.ai/"
        "#/wallet/recharge-and-coin/gold-transaction-task"
    )

    _DLG_CSS = 'div[role="dialog"][aria-label="单笔发放"]'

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

    def _click_sidebar_text(self, text, timeout=10):
        js = r"""
        const target = arguments[0].replace(/\s+/g, ' ').trim();
        const norm = s => (s || '').replace(/\s+/g, ' ').trim();
        const root = document.querySelector('.sidebar-container');
        if (!root) return {ok:false, reason:'no sidebar'};
        const spans = root.querySelectorAll('span');
        let hit = null;
        for (const sp of spans) {
            if (norm(sp.textContent) === target) { hit = sp; break; }
        }
        if (!hit) return {ok:false, reason:'no exact match', target};
        let cur = hit, click = hit;
        for (let i = 0; i < 6 && cur; i++) {
            if (cur.classList && (
                cur.classList.contains('el-sub-menu__title') ||
                cur.classList.contains('el-menu-item'))) { click = cur; break; }
            if (cur.tagName === 'A') { click = cur; break; }
            cur = cur.parentElement;
        }
        click.scrollIntoView({block: 'center'});
        click.click();
        return {ok: true, text: norm(hit.textContent)};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js, text)
            if ret and ret.get("ok"):
                print(f"[CLICK] sidebar -> {ret.get('text')!r}")
                return
            time.sleep(0.4)
        self.fail(f"sidebar 未找到精确匹配 {text!r} 的菜单")

    def _wait_single_issue_dialog(self, timeout=25):
        self.wait_for_element_present(self._DLG_CSS, timeout=timeout)

    def _click_el_select_by_label_in_dialog(self, label):
        js = """
        const labelNeed = arguments[0];
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return {ok:false, reason:'no dialog'};
        const items = dlg.querySelectorAll('.el-form-item');
        for (const item of items) {
            const lab = item.querySelector('label.el-form-item__label');
            if (!lab) continue;
            const lt = (lab.textContent || '').replace(/\\s+/g, '').trim();
            const need = labelNeed.replace(/\\s+/g, '');
            if (!lt.includes(need) && !need.includes(lt)) continue;
            const wrap = item.querySelector('.el-select .el-select__wrapper')
                || item.querySelector('.el-select');
            if (wrap) { wrap.scrollIntoView({block: 'center'}); wrap.click(); return {ok: true}; }
        }
        return {ok: false};
        """
        ret = self.execute_script(js, label)
        if not ret or not ret.get("ok"):
            self.fail(f"弹窗内未找到「{label}」下拉")

    def _click_select_option(self, option_text, timeout=10, required=True):
        js = """
        const want = arguments[0];
        const items = document.querySelectorAll('li[role="option"], .el-select-dropdown__item');
        for (const li of items) {
            if (li.offsetParent === null) continue;
            const t = (li.innerText || '').replace(/\\s+/g, ' ').trim();
            if (t === want || t.includes(want)) { li.click(); return {ok: true}; }
        }
        return {ok: false};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js, option_text)
            if ret and ret.get("ok"):
                self.sleep(0.35)
                return True
            time.sleep(0.2)
        if required:
            self.fail(f"未找到下拉选项: {option_text!r}")
        return False

    def _pick_el_select_in_dialog(self, label, option_text):
        self._click_el_select_by_label_in_dialog(label)
        self._click_select_option(option_text)
        print(f"[INFO] 已选择 {label}: {option_text}")

    def _set_dialog_input_by_label(self, label_substr, value):
        js = """
        const need = arguments[0];
        const val = String(arguments[1]);
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return {ok:false};
        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const lab = item.querySelector('label.el-form-item__label');
            if (!lab) continue;
            if (!(lab.textContent || '').includes(need)) continue;
            const inp = item.querySelector('.el-input-number input')
                || item.querySelector('input.el-input__inner')
                || item.querySelector('input');
            if (!inp) return {ok:false};
            inp.focus();
            inp.value = '';
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.value = val;
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.dispatchEvent(new Event('change', {bubbles: true}));
            inp.blur();
            return {ok:true};
        }
        return {ok:false};
        """
        ret = self.execute_script(js, label_substr, value)
        return bool(ret and ret.get("ok"))

    def _scroll_dialog_body(self):
        self.execute_script(
            """
            const b = document.querySelector(
                'div[role="dialog"][aria-label="单笔发放"] .el-dialog__body'
            );
            if (b) b.scrollTop = b.scrollHeight;
            """
        )

    def _fill_game_coin_avail_balance(self, amount):
        """游戏币：可用余额（兼容独立 label 或「变动数额」内首个数字框）。"""
        self.sleep(0.6)
        self._scroll_dialog_body()
        self.sleep(0.3)

        js = """
        const avail = String(arguments[0]);
        function fillInp(inp, val) {
            if (!inp) return false;
            inp.focus();
            inp.value = '';
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.value = val;
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.dispatchEvent(new Event('change', {bubbles: true}));
            inp.blur();
            return true;
        }
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return {ok:false, mode:'no-dialog'};

        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const lab = item.querySelector('label.el-form-item__label');
            if (!lab) continue;
            const lt = (lab.textContent || '').trim();
            if (!lt.includes('可用余额')) continue;
            const inp = item.querySelector('.el-input-number input')
                || item.querySelector('input.el-input__inner')
                || item.querySelector('input');
            if (inp && fillInp(inp, avail)) return {ok:true, mode:'avail-label'};
        }

        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const lab = item.querySelector('label.el-form-item__label');
            if (!lab || !(lab.textContent || '').includes('变动数额')) continue;
            const inps = item.querySelectorAll(
                '.el-input-number input, input.el-input__inner'
            );
            if (inps.length >= 1) {
                fillInp(inps[0], avail);
                return {ok:true, mode:'变动数额-first'};
            }
        }

        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const text = (item.innerText || '').replace(/\\s+/g, '');
            if (!text.includes('可用余额')) continue;
            const inps = item.querySelectorAll(
                '.el-input-number input, input.el-input__inner'
            );
            if (inps.length >= 1) {
                fillInp(inps[0], avail);
                return {ok:true, mode:'inline-avail'};
            }
        }

        return {ok:false, mode:'not-found'};
        """
        ret = self.execute_script(js, amount)
        print(f"[INFO] 填写可用余额结果: {ret}")
        if ret and ret.get("ok"):
            return
        if self._set_dialog_input_by_label("可用余额", amount):
            return
        if self._set_dialog_input_by_label("变动数额", amount):
            return
        self.fail(
            "未能填写「可用余额」。请检查选择「游戏币」后表单是否展示对应字段。"
        )

    def _fill_game_coin_frozen_if_present(self):
        """变动数额内「冻结余额」若存在则填写（后台常要求非空）。"""
        js = """
        const frz = String(arguments[0]);
        function fillInp(inp, val) {
            if (!inp) return false;
            inp.focus();
            inp.value = '';
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.value = val;
            inp.dispatchEvent(new Event('input', {bubbles: true}));
            inp.dispatchEvent(new Event('change', {bubbles: true}));
            inp.blur();
            return true;
        }
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return {ok:false};
        const amt = dlg.querySelector('.el-form-item.amount-label');
        const root = amt || dlg;
        for (const row of root.querySelectorAll('.el-row')) {
            if (!(row.innerText || '').replace(/\\s+/g, '').includes('冻结')) continue;
            const inp = row.querySelector('input.el-input__inner');
            if (inp && fillInp(inp, frz)) return {ok:true, mode:'frozen-row'};
        }
        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const lab = item.querySelector('label.el-form-item__label, .el-form-item__label');
            if (!lab || !(lab.textContent || '').includes('冻结')) continue;
            const inp = item.querySelector('input.el-input__inner');
            if (inp && fillInp(inp, frz)) return {ok:true, mode:'frozen-label'};
        }
        return {ok:false, mode:'skip'};
        """
        ret = self.execute_script(js, self.FROZEN_BALANCE)
        if ret and ret.get("ok"):
            print(f"[INFO] 已填写冻结余额: {self.FROZEN_BALANCE} ({ret.get('mode')})")

    def _fill_game_coin_radios(self):
        """变动数额内多组单选：偶数下标选永久(1)，奇数下标选否(false)；含冻结区块各一组。"""
        js = """
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return {ok:false, reason:'no-dlg'};
        function clickRadio(inp) {
            if (!inp) return false;
            const lb = inp.closest('label.el-radio');
            (lb || inp).click();
            return true;
        }
        const body = dlg.querySelector('.el-dialog__body') || dlg;
        const all = body.querySelectorAll('.el-radio-group');
        const groups = [];
        for (const g of all) {
            const item = g.closest('.el-form-item');
            if (!item) continue;
            const lab = item.querySelector('label.el-form-item__label');
            const lt = (lab && lab.textContent) || '';
            if (lt.includes('定时') && lt.includes('发放')) continue;
            groups.push(g);
        }
        for (let i = 0; i < groups.length; i++) {
            const g = groups[i];
            if (i % 2 === 0) {
                clickRadio(g.querySelector('input.el-radio__original[value="1"]'));
            } else {
                clickRadio(g.querySelector(
                    'input.el-radio__original[value="false"]'));
            }
        }
        if (groups.length >= 4) {
            return {ok: true, mode: 'dialog-radio-scan', groupCount: groups.length};
        }
        if (groups.length >= 2) {
            return {ok: false, mode: 'partial', groupCount: groups.length};
        }
        let okExp = false, okPop = false;
        for (const item of dlg.querySelectorAll('.el-form-item')) {
            if (!item.querySelector('.el-radio-group')) continue;
            const blob = (item.innerText || '').replace(/\\s+/g, '');
            if (!okExp && blob.includes('有效期')) {
                const i1 = item.querySelector('input.el-radio__original[value="1"]');
                okExp = clickRadio(i1);
            }
            if (!okPop && blob.includes('是否弹窗')) {
                const iNo = item.querySelector(
                    'input.el-radio__original[value="false"]');
                okPop = clickRadio(iNo);
            }
        }
        return {ok: okExp && okPop, okExp, okPop, mode:'scan-items'};
        """
        last = None
        for attempt in range(12):
            self._scroll_dialog_body()
            self.sleep(0.35 if attempt else 0.2)
            last = self.execute_script(js)
            print(f"[INFO] 游戏币单选 try {attempt + 1}: {last}")
            if last and last.get("ok"):
                return
        self.fail(
            "未能完成游戏币变动数额内全部单选（需可用+冻结共 4 组）。"
            f" 最后一次: {last!r}"
        )

    def _fill_or_pick_in_dialog(self, label, value):
        js_has_select = """
        const labelNeed = arguments[0];
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return false;
        for (const item of dlg.querySelectorAll('.el-form-item')) {
            const lab = item.querySelector('label.el-form-item__label');
            if (!lab) continue;
            if (!(lab.textContent || '').includes(labelNeed)) continue;
            return !!item.querySelector('.el-select');
        }
        return false;
        """
        if self.execute_script(js_has_select, label):
            self._click_el_select_by_label_in_dialog(label)
            self._click_select_option(value)
            return
        if not self._set_dialog_input_by_label(label, value):
            self.fail(f"弹窗内无「{label}」输入项")

    def _switch_to_single_issue_tab(self):
        self.wait_for_element_visible(".app-main", timeout=20)
        self.sleep(1.0)
        js = r"""
        const want = '单笔发放';
        const roots = document.querySelectorAll('.app-main, .main-container, main');
        const pool = roots.length ? [...roots] : [document.body];
        for (const root of pool) {
            const btns = root.querySelectorAll('button, span.el-button, .el-button');
            for (const b of btns) {
                const t = (b.innerText || '').replace(/\s+/g, ' ').trim();
                if (t !== want && !t.includes(want)) continue;
                let el = b;
                if (b.tagName === 'SPAN' && b.closest('button')) el = b.closest('button');
                if (el.offsetParent === null) continue;
                el.click();
                return {ok: true};
            }
        }
        return {ok: false};
        """
        for _ in range(5):
            ret = self.execute_script(js)
            if ret and ret.get("ok"):
                self.sleep(2.0)
                if self.is_element_present(self._DLG_CSS):
                    return
            self.sleep(1.0)
        self.fail("未找到「单笔发放」入口按钮或弹窗未打开")

    def _fill_single_issue_form(self, target_user_id, amount):
        self._wait_single_issue_dialog()
        obj_sel = (
            f'{self._DLG_CSS} input.el-input__inner[placeholder*="用户/币商/团队"]'
        )
        self.wait_for_element_visible(obj_sel, timeout=10)
        self.clear(obj_sel)
        self.type(obj_sel, target_user_id)
        self._click_select_option(target_user_id, timeout=3, required=False)

        self._pick_el_select_in_dialog("货币类型", self.CURRENCY_TYPE)
        self._pick_el_select_in_dialog("货币增减", self.CHANGE_TYPE)
        self._fill_or_pick_in_dialog("操作原因", self.REASON)
        self._fill_game_coin_avail_balance(amount)
        self._fill_game_coin_frozen_if_present()
        self.sleep(1.0)
        self._fill_game_coin_radios()
        if not self._set_dialog_input_by_label("操作标题", self.OP_TITLE):
            self.fail("未能填写「操作标题」")

    def _click_confirm(self):
        btn_css = f"{self._DLG_CSS} footer button.el-button--primary"
        if self.is_element_present(btn_css):
            self.js_click(btn_css)
            return
        js = """
        const dlg = document.querySelector('div[role="dialog"][aria-label="单笔发放"]');
        if (!dlg) return false;
        const btn = dlg.querySelector('footer .el-button--primary')
            || dlg.querySelector('.el-dialog__footer .el-button--primary');
        if (btn) { btn.click(); return true; }
        return false;
        """
        if self.execute_script(js):
            return
        self.fail("未找到弹窗「确认」按钮")

    def test_issue_game_coin_single(self):
        target_user_id, amount = get_issue_params(
            self.data, "issue_game_coin.py"
        )
        allure.attach(
            json.dumps(
                {"user_id": target_user_id, "amount": amount, "currency": self.CURRENCY_TYPE},
                ensure_ascii=False,
                indent=2,
            ),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )

        with allure.step("登录运营后台并进入「货币发放」页"):
            self._login()
            self.wait_for_element_visible(".sidebar-container", timeout=15)
            self._click_sidebar_text("支付 & 货币相关")
            self._click_sidebar_text("货币管理")

            href_sel = 'a[href="#/wallet/recharge-and-coin/gold-transaction-task"]'
            if self.is_element_visible(href_sel):
                self.js_click(href_sel)
            else:
                self._click_sidebar_text("货币发放")
            self.sleep(2.0)
            if "gold-transaction-task" not in self.get_current_url():
                self.open(self.CURRENCY_ISSUE_URL)
                self.sleep(2.0)

        with allure.step(f"打开「单笔发放」弹窗并填写 {self.CURRENCY_TYPE} 发放表单"):
            self._switch_to_single_issue_tab()
            self._wait_single_issue_dialog()
            print(f"[INFO] 发放对象: {target_user_id}，变动数额={amount}")
            self._fill_single_issue_form(target_user_id, amount)

        with allure.step("提交并验证发放成功提示"):
            self._click_confirm()
            self.sleep(2.0)
            msgs = self._read_message_text()
            print(f"[INFO] 提交后页面消息: {msgs}")
            success = any(
                ("成功" in m)
                or ("提交" in m)
                or ("已发放" in m)
                or (m.strip().lower() == "success")
                or ("success" in m.lower() and len(m) < 24)
                for m in msgs
            )
            try:
                self._kiti_report_screenshot = self.driver.get_screenshot_as_base64()
                self._kiti_report_screenshot_name = "发放游戏币结果"
                self._kiti_report_url = self.driver.current_url
            except Exception as exc:
                print(f"[WARN] 采集报告证据失败: {exc!r}")
            self._kiti_report_context = "\n".join(
                [
                    f"操作类型: 单笔发放 {self.CURRENCY_TYPE}",
                    f"用户 ID: {target_user_id}",
                    f"变动数额: {amount}",
                    f"页面消息: {msgs}",
                ]
            )
            if not success:
                self.fail(f"未识别到发放成功提示，当前消息: {msgs}")
        print("[PASS] 发放游戏币流程执行成功")
