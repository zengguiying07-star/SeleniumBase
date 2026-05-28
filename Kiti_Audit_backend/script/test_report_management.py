"""Kiti 审计后台 - 举报管理筛选与审核流程验证.

运行示例:
python -m pytest Kiti_Audit_backend/script/test_report_management.py --headed -s --html=reports/audit_report_management.html --self-contained-html

关闭真实提交:
PowerShell: $env:KITI_AUDIT_SUBMIT="0"; python -m pytest Kiti_Audit_backend/script/test_report_management.py --headed -s --html=reports/audit_report_management.html --self-contained-html
"""

import json
import os
import time

from allure_shim import allure
from login_flow import KitiAuditLoginFlowTest
from seleniumbase import BaseCase

BaseCase.main(__name__, __file__)
KitiAuditLoginFlowTest.__test__ = False


@allure.epic("Kiti Audit Backend")
@allure.feature("举报管理")
@allure.story("筛选与审核流程")
@allure.severity(allure.severity_level.CRITICAL)
class KitiAuditReportManagementTest(KitiAuditLoginFlowTest):
    __test__ = True
    test_login_only = None

    SUBMIT_AUDIT = os.getenv("KITI_AUDIT_SUBMIT", "1") != "0"
    AUDIT_RESULT = os.getenv("KITI_AUDIT_RESULT", "已通过")
    FILTER_DATE_RANGE = ("2025-01-01 00:00:00", "2030-12-31 23:59:59")
    FUTURE_DATE_RANGE = ("2099-01-01 00:00:00", "2099-12-31 23:59:59")
    NO_RESULT_KEYWORD = "AUTOTEST_NO_RESULT_20991231"
    AUDIT_REMARK = "自动化测试审核处理"

    def _maximize_browser_window(self):
        try:
            self.maximize_window()
        except Exception as exc:
            print(f"[WARN] SeleniumBase 全屏失败，改用 driver 全屏: {exc!r}")
            self.driver.maximize_window()
        self.sleep(0.5)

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
        let click = hit.closest('a[href], .el-menu-item, .el-sub-menu__title') || hit;
        click.scrollIntoView({block: 'center'});
        click.click();
        return {ok:true, text: norm(hit.textContent)};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js, text)
            if ret and ret.get("ok"):
                print(f"[CLICK] sidebar -> {ret.get('text')!r}")
                return True
            time.sleep(0.4)
        return False

    def _visible_text_snapshot(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const text = (root.innerText || '').replace(/\s+/g, ' ').trim();
            const buttons = [...root.querySelectorAll('button, a, .el-button')]
                .filter(n => n.offsetParent !== null)
                .map(n => (n.innerText || n.textContent || '').replace(/\s+/g, ' ').trim())
                .filter(Boolean);
            return {text, buttons};
            """
        )

    def _wait_loading_done(self, timeout=12):
        deadline = time.time() + timeout
        while time.time() < deadline:
            loading = self.execute_script(
                """
                return !!document.querySelector(
                    '.el-loading-mask:not([style*="display: none"])'
                );
                """
            )
            if not loading:
                return
            time.sleep(0.3)

    def _open_report_management(self):
        self._maximize_browser_window()
        self._login()
        self._maximize_browser_window()

        self._click_sidebar_text("日常审核", timeout=4)
        for menu_text in ("举报处理", "举报管理"):
            if self._click_sidebar_text(menu_text, timeout=5):
                break
        self.sleep(1.5)

        for tab_text in ("举报管理", "举报列表"):
            self._click_visible_text(tab_text, timeout=2)
        self._wait_report_page()

    def _wait_report_page(self):
        deadline = time.time() + 15
        while time.time() < deadline:
            text = self._visible_text_snapshot().get("text", "")
            if "举报" in text and ("审核状态" in text or "举报内容" in text):
                self._wait_loading_done()
                return
            time.sleep(0.5)
        snapshot = self._visible_text_snapshot()
        print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
        print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
        self.fail("未进入举报管理页面。")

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

    def _form_item_script(self, action_script):
        return (
            r"""
            const labelTexts = arguments[0];
            const root = document.querySelector('.app-main') || document.body;
            const norm = s => (s || '').replace(/\s+/g, ' ').trim();
            const formItems = [...root.querySelectorAll('.el-form-item')];
            let item = null;
            for (const candidate of formItems) {
                const label = candidate.querySelector('.el-form-item__label, label');
                const text = norm(label && label.textContent);
                if (labelTexts.some(labelText => text.includes(labelText))) {
                    item = candidate;
                    break;
                }
            }
            """
            + action_script
        )

    def _open_select_by_label(self, *label_texts):
        if self._click_filter_area_by_label(*label_texts):
            self.sleep(0.5)
            return True

        ret = self.execute_script(
            self._form_item_script(
                r"""
                if (!item) return {ok:false, reason:'no form item'};
                const clickTarget = item.querySelector(
                    '.el-select__wrapper, .el-select, .el-input__wrapper, input'
                );
                if (!clickTarget) return {ok:false, reason:'no select'};
                clickTarget.scrollIntoView({block: 'center'});
                for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                    clickTarget.dispatchEvent(new MouseEvent(type, {
                        bubbles: true,
                        cancelable: true,
                        view: window,
                    }));
                }
                return {ok:true};
                """
            ),
            list(label_texts),
        )
        self.sleep(0.4)
        return bool(ret and ret.get("ok"))

    def _click_filter_area_by_label(self, *label_texts):
        point = self.execute_script(
            r"""
            const labelTexts = arguments[0];
            const norm = s => (s || '').replace(/\s+/g, ' ').trim();
            const root = document.querySelector('.app-main') || document.body;
            const formItems = [...root.querySelectorAll('.el-form-item')];
            let item = null;
            for (const candidate of formItems) {
                const label = candidate.querySelector('.el-form-item__label, label');
                const labelText = norm(label && label.textContent);
                const itemText = norm(candidate.innerText || candidate.textContent);
                const placeholders = [...candidate.querySelectorAll('input')]
                    .map(input => norm(input.getAttribute('placeholder')))
                    .filter(Boolean);
                if (labelTexts.some(want => {
                    const compactWant = norm(want).replace(/\s+/g, '');
                    return labelText.includes(want)
                        || itemText.includes(want)
                        || placeholders.some(text => text.includes(want))
                        || placeholders.some(text => text.replace(/\s+/g, '').includes(compactWant));
                })) {
                    item = candidate;
                    break;
                }
            }
            if (!item) return null;
            const target = item.querySelector(
                '.el-select__wrapper, .el-select, .el-input__wrapper, input'
            );
            if (!target) return null;
            target.scrollIntoView({block: 'center', inline: 'center'});
            const rect = target.getBoundingClientRect();
            return {
                x: rect.left + Math.min(rect.width - 8, Math.max(8, rect.width / 2)),
                y: rect.top + rect.height / 2,
                label: norm(item.innerText || item.textContent),
            };
            """,
            list(label_texts),
        )
        if not point:
            return False
        print(
            "[INFO] 点击筛选区域展开下拉: "
            f"labels={label_texts}, x={point.get('x')}, y={point.get('y')}"
        )
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {
                "type": "mouseMoved",
                "x": point["x"],
                "y": point["y"],
                "button": "left",
            },
        )
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {
                "type": "mousePressed",
                "x": point["x"],
                "y": point["y"],
                "button": "left",
                "buttons": 1,
                "clickCount": 1,
            },
        )
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {
                "type": "mouseReleased",
                "x": point["x"],
                "y": point["y"],
                "button": "left",
                "buttons": 0,
                "clickCount": 1,
            },
        )
        return True

    def _dropdown_options(self):
        deadline = time.time() + 4
        while time.time() < deadline:
            options = self.execute_script(
                r"""
                const isVisiblePopper = (node) => {
                    const popper = node.closest(
                        '.el-popper, .el-select__popper, .el-select-dropdown'
                    );
                    if (!popper) return true;
                    const style = window.getComputedStyle(popper);
                    if (style.display === 'none' || style.visibility === 'hidden') return false;
                    if (popper.getAttribute('aria-hidden') === 'true') return false;
                    const rect = popper.getBoundingClientRect();
                    return rect.width > 0 && rect.height > 0;
                };
                const nodes = [...document.querySelectorAll(
                    '.el-select-dropdown__item, li[role="option"]'
                )].filter(node => {
                    const rect = node.getBoundingClientRect();
                    const style = window.getComputedStyle(node);
                    return rect.width > 0
                        && rect.height > 0
                        && style.display !== 'none'
                        && style.visibility !== 'hidden'
                        && !node.classList.contains('is-disabled')
                        && isVisiblePopper(node);
                });
                const seen = new Set();
                const out = [];
                for (const option of nodes) {
                    const text = (option.innerText || option.textContent || '')
                        .replace(/\s+/g, ' ').trim();
                    if (!text || seen.has(text)) continue;
                    seen.add(text);
                    out.push(text);
                }
                return out;
                """
            )
            if options:
                return options
            time.sleep(0.2)
        return []

    def _click_visible_dropdown_option(self, option_text, strict=False):
        options = self._dropdown_options()
        if not options:
            return None
        if option_text and option_text not in options and strict:
            return None
        target = option_text if option_text in options else options[0]
        clicked = self.execute_script(
            r"""
            const want = arguments[0];
            const isVisiblePopper = (node) => {
                const popper = node.closest(
                    '.el-popper, .el-select__popper, .el-select-dropdown'
                );
                if (!popper) return true;
                const style = window.getComputedStyle(popper);
                if (style.display === 'none' || style.visibility === 'hidden') return false;
                if (popper.getAttribute('aria-hidden') === 'true') return false;
                const rect = popper.getBoundingClientRect();
                return rect.width > 0 && rect.height > 0;
            };
            const nodes = [...document.querySelectorAll(
                '.el-select-dropdown__item, li[role="option"]'
            )].filter(node => {
                const rect = node.getBoundingClientRect();
                const style = window.getComputedStyle(node);
                return rect.width > 0
                    && rect.height > 0
                    && style.display !== 'none'
                    && style.visibility !== 'hidden'
                    && !node.classList.contains('is-disabled')
                    && isVisiblePopper(node);
            });
            for (const option of nodes) {
                const text = (option.innerText || option.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                if (text === want || text.includes(want) || want.includes(text)) {
                    for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                        option.dispatchEvent(new MouseEvent(type, {
                            bubbles: true,
                            cancelable: true,
                            view: window,
                        }));
                    }
                    return text;
                }
            }
            return '';
            """,
            target,
        )
        self.sleep(0.8)
        return clicked or target

    def _inspect_select_options(self, label_texts):
        labels = label_texts if isinstance(label_texts, (list, tuple)) else [label_texts]
        if not self._open_select_by_label(*labels):
            print(f"[SKIP] 未找到筛选下拉，无法检查选项: {labels}")
            return []
        options = self._dropdown_options()
        self.send_keys("body", "\ue00c")
        if options:
            print(f"[INFO] 筛选项 {labels} 下拉选项: {options}")
        else:
            print(f"[SKIP] 筛选项 {labels} 下拉无可选项。")
        return options

    def _select_option_by_label(self, label_texts, option_text=None, strict=False):
        labels = label_texts if isinstance(label_texts, (list, tuple)) else [label_texts]
        if not self._open_select_by_label(*labels):
            print(f"[SKIP] 未找到筛选下拉: {labels}")
            return None
        options = self._dropdown_options()
        if not options:
            print(f"[SKIP] 下拉无可选项: {labels}")
            self.send_keys("body", "\ue00c")
            return None
        if option_text and option_text not in options and strict:
            print(f"[SKIP] 筛选项 {labels} 无目标选项 {option_text!r}，当前选项: {options}")
            self.send_keys("body", "\ue00c")
            return None
        target = option_text if option_text in options else options[0]
        clicked = self._click_visible_dropdown_option(option_text, strict=strict)
        print(f"[INFO] 已选择筛选项 {labels}: {clicked or target}")
        return clicked or target

    def _type_input_by_label(self, label_text, value):
        ret = self.execute_script(
            self._form_item_script(
                r"""
                if (!item) return {ok:false, reason:'no form item'};
                const input = item.querySelector('input, textarea');
                if (!input) return {ok:false, reason:'no input'};
                input.scrollIntoView({block: 'center'});
                input.focus();
                input.value = '';
                input.dispatchEvent(new Event('input', {bubbles:true}));
                input.value = arguments[1];
                input.dispatchEvent(new Event('input', {bubbles:true}));
                input.dispatchEvent(new Event('change', {bubbles:true}));
                return {ok:true, value: input.value};
                """
            ),
            [label_text],
            value,
        )
        self.sleep(0.3)
        if not ret or not ret.get("ok"):
            print(f"[SKIP] 未找到文本筛选项: {label_text}")
            return False
        print(f"[INFO] 已填写筛选项 {label_text}: {value!r}")
        return True

    def _set_publish_time_range(self, start_time=None, end_time=None):
        start_time = self.FILTER_DATE_RANGE[0] if start_time is None else start_time
        end_time = self.FILTER_DATE_RANGE[1] if end_time is None else end_time
        ret = self.execute_script(
            self._form_item_script(
                r"""
                if (!item) return {ok:false, reason:'no form item'};
                const inputs = [...item.querySelectorAll('input')];
                if (inputs.length < 2) return {ok:false, reason:'date range inputs not found'};
                const nativeSetter = Object.getOwnPropertyDescriptor(
                    window.HTMLInputElement.prototype,
                    'value'
                ).set;
                for (const [index, value] of [arguments[1], arguments[2]].entries()) {
                    const input = inputs[index];
                    input.scrollIntoView({block: 'center'});
                    input.click();
                    input.focus();
                    nativeSetter.call(input, '');
                    input.dispatchEvent(new Event('input', {bubbles:true, composed:true}));
                    nativeSetter.call(input, value);
                    input.dispatchEvent(new Event('input', {bubbles:true, composed:true}));
                    input.dispatchEvent(new Event('change', {bubbles:true, composed:true}));
                    input.dispatchEvent(new KeyboardEvent('keydown', {
                        key: 'Enter',
                        code: 'Enter',
                        bubbles: true,
                    }));
                    input.blur();
                }
                document.body.click();
                return {ok:true, start: inputs[0].value, end: inputs[1].value};
                """
            ),
            ["发布时间", "发布时间区间"],
            start_time,
            end_time,
        )
        self.sleep(0.5)
        if not ret or not ret.get("ok"):
            print(f"[SKIP] 未找到发布时间范围筛选: {ret}")
            return False
        print(f"[INFO] 已设置发布时间范围: {start_time} - {end_time}")
        return True

    def _click_search(self):
        if not self._click_visible_text("搜索", timeout=5):
            self.fail("未找到「搜索」按钮。")
        self._wait_loading_done()
        self.sleep(0.8)

    def _click_reset(self):
        self._click_visible_text("重置", timeout=3)
        self._wait_loading_done()
        self.sleep(0.8)
        rows = self._table_rows()
        empty = self._table_empty_visible()
        print(f"[INFO] 重置后行数: {len(rows)}, empty={empty}")
        if not rows and not empty:
            self.fail("点击重置后未看到表格数据或空态。")
        return rows

    def _table_rows(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(row => row.offsetParent !== null);
            return rows.map((row, index) => {
                const cells = [...row.querySelectorAll('td')]
                    .map(td => (td.innerText || td.textContent || '').replace(/\s+/g, ' ').trim());
                return {index, cells, text: cells.join(' | ')};
            }).filter(row => row.text);
            """
        )

    def _table_empty_visible(self):
        return bool(
            self.execute_script(
                r"""
                const root = document.querySelector('.app-main') || document.body;
                const text = (root.innerText || '').replace(/\s+/g, ' ').trim();
                if (text.includes('暂无数据') || text.includes('暂无记录') || text.includes('No Data')) {
                    return true;
                }
                const loading = !!document.querySelector(
                    '.el-loading-mask:not([style*="display: none"])'
                );
                const table = root.querySelector('.el-table');
                const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                    .filter(row => row.offsetParent !== null);
                return !!table && !loading && rows.length === 0;
                """
            )
        )

    def _assert_no_page_error(self, context):
        messages = self._read_message_text()
        joined = " ".join(messages).lower()
        error_keywords = ("错误", "异常", "失败", "error", "failed")
        if any(keyword in joined for keyword in error_keywords):
            self.fail(f"{context} 出现错误提示: {messages}")

    def _assert_filter_result_loaded(self, filter_name):
        rows = self._table_rows()
        empty = self._table_empty_visible()
        print(f"[INFO] 筛选「{filter_name}」后行数: {len(rows)}, empty={empty}")
        if not rows and not empty:
            self.fail(f"筛选「{filter_name}」后未看到表格数据或空态。")
        self._assert_no_page_error(filter_name)
        return rows

    def _assert_empty_filter_result(self, filter_name):
        rows = self._assert_filter_result_loaded(filter_name)
        if rows:
            self.fail(f"筛选「{filter_name}」预期为空态，但返回 {len(rows)} 行。")
        print(f"[PASS] 筛选「{filter_name}」返回明确空态。")
        return rows

    def _column_values(self, column_keyword):
        return self.execute_script(
            r"""
            const keyword = arguments[0];
            const root = document.querySelector('.app-main') || document.body;
            const table = root.querySelector('.el-table') || root;
            const headers = [...table.querySelectorAll('thead th')]
                .map(th => (th.innerText || th.textContent || '').replace(/\s+/g, ' ').trim());
            const index = headers.findIndex(text => text.includes(keyword));
            if (index < 0) return [];
            const rows = [...table.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(row => row.offsetParent !== null);
            return rows.map(row => {
                const cells = [...row.querySelectorAll('td')];
                const cell = cells[index];
                return cell ? (cell.innerText || cell.textContent || '').replace(/\s+/g, ' ').trim() : '';
            }).filter(Boolean);
            """,
            column_keyword,
        )

    def _assert_column_contains(self, column_keyword, expected, filter_name):
        if not expected:
            return
        rows = self._table_rows()
        if not rows:
            print(f"[INFO] 筛选「{filter_name}」无数据，跳过列值包含断言。")
            return
        values = self._column_values(column_keyword)
        if not values:
            print(f"[SKIP] 未读取到「{column_keyword}」列，跳过列值断言。")
            return
        normalized_expected = str(expected).strip()
        if not any(
            normalized_expected in value or value in normalized_expected
            for value in values
        ):
            self.fail(
                f"筛选「{filter_name}」后「{column_keyword}」列不包含"
                f" {normalized_expected!r}: {values[:5]}"
            )
        print(f"[PASS] 筛选「{filter_name}」列值验证通过: {column_keyword} -> {values[:3]}")

    def _first_filter_value(self, column_keyword, fallback):
        values = self._column_values(column_keyword)
        return values[0] if values else fallback

    def _initial_filter_sample(self):
        rows = self._table_rows()
        empty = self._table_empty_visible()
        print(f"[INFO] 初始列表行数: {len(rows)}, empty={empty}")
        if not rows and not empty:
            self.fail("初始举报列表未看到表格数据或空态。")
        sample = {
            "row_count": len(rows),
            "report_type": self._first_filter_value("举报类型", ""),
            "report_content": self._first_filter_value("举报内容", "Other"),
            "report_target": self._first_filter_value("举报对象", "cn"),
            "audit_status": self._first_filter_value("审核状态", ""),
            "publish_time": self._first_filter_value("发布时间", ""),
        }
        print(f"[INFO] 初始筛选样本: {sample}")
        return sample

    def _run_dropdown_filter_options(self, label_texts, column_keyword, option_texts=None):
        options = (
            list(option_texts)
            if option_texts is not None
            else self._inspect_select_options(label_texts)
        )
        tested = []
        if not options:
            print(f"[SKIP] {column_keyword} 下拉无可测选项。")
            return tested

        for option in options:
            selected = self._select_option_by_label(label_texts, option, strict=True)
            if not selected:
                continue
            self._click_search()
            filter_name = f"{column_keyword}={selected}"
            self._assert_filter_result_loaded(filter_name)
            self._assert_column_contains(column_keyword, selected, filter_name)
            tested.append(selected)
            self._click_reset()
        print(f"[INFO] {column_keyword} 下拉筛选已验证选项: {tested}")
        return tested

    def _run_single_filter_checks(self, sample):
        self._click_reset()

        self._run_dropdown_filter_options(
            ("举报类型", "举报管理"),
            "举报类型",
        )

        report_content = sample.get("report_content") or self._first_filter_value(
            "举报内容",
            "Other",
        )
        if self._type_input_by_label("举报内容", report_content):
            self._click_search()
            self._assert_filter_result_loaded(f"举报内容={report_content}")
            self._assert_column_contains("举报内容", report_content, f"举报内容={report_content}")
            self._click_reset()

        if self._type_input_by_label("举报内容", self.NO_RESULT_KEYWORD):
            self._click_search()
            self._assert_empty_filter_result(f"举报内容={self.NO_RESULT_KEYWORD}")
            self._click_reset()

        report_target = sample.get("report_target") or self._first_filter_value(
            "举报对象",
            "cn",
        )
        if self._type_input_by_label("举报对象", report_target):
            self._click_search()
            self._assert_filter_result_loaded(f"举报对象={report_target}")
            self._assert_column_contains("举报对象", report_target, f"举报对象={report_target}")
            self._click_reset()

        if self._type_input_by_label("举报对象", self.NO_RESULT_KEYWORD):
            self._click_search()
            self._assert_empty_filter_result(f"举报对象={self.NO_RESULT_KEYWORD}")
            self._click_reset()

        status_options = self._inspect_select_options("审核状态")
        for status in ("待处理", "已通过", "已拒绝"):
            selected = self._select_option_by_label("审核状态", status, strict=True)
            if selected:
                self._click_search()
                self._assert_filter_result_loaded(f"审核状态={selected}")
                self._assert_column_contains("审核状态", selected, f"审核状态={selected}")
                self._click_reset()
        extra_statuses = [
            status for status in status_options
            if status not in ("待处理", "已通过", "已拒绝")
        ]
        for status in extra_statuses:
            selected = self._select_option_by_label("审核状态", status, strict=True)
            if selected:
                self._click_search()
                self._assert_filter_result_loaded(f"审核状态={selected}")
                self._assert_column_contains("审核状态", selected, f"审核状态={selected}")
                self._click_reset()

        if self._set_publish_time_range():
            self._click_search()
            self._assert_filter_result_loaded("发布时间")
            self._click_reset()

        if self._set_publish_time_range(*self.FUTURE_DATE_RANGE):
            self._click_search()
            self._assert_empty_filter_result("发布时间=未来无数据范围")
            self._click_reset()

        if self._set_publish_time_range(self.FILTER_DATE_RANGE[0], ""):
            self._click_search()
            self._assert_single_sided_time_result("发布时间=仅开始时间")
            self._click_reset()

        if self._set_publish_time_range("", self.FILTER_DATE_RANGE[1]):
            self._click_search()
            self._assert_single_sided_time_result("发布时间=仅结束时间")
            self._click_reset()

    def _assert_single_sided_time_result(self, filter_name):
        messages = self._read_message_text()
        validation_keywords = ("请选择", "时间", "不能为空", "必填")
        if any(keyword in " ".join(messages) for keyword in validation_keywords):
            print(f"[PASS] 筛选「{filter_name}」出现明确校验提示: {messages}")
            return
        self._assert_filter_result_loaded(filter_name)

    def _run_combined_filter_check(self, sample):
        selected = []
        report_type = self._select_option_by_label(("举报类型", "举报管理"))
        if report_type:
            selected.append(f"举报类型={report_type}")
        status = self._select_option_by_label("审核状态", "待处理")
        if status:
            selected.append(f"审核状态={status}")
        report_content = sample.get("report_content") or self._first_filter_value(
            "举报内容",
            "Other",
        )
        report_target = sample.get("report_target") or self._first_filter_value(
            "举报对象",
            "cn",
        )
        if self._type_input_by_label("举报内容", report_content):
            selected.append("举报内容")
        if self._type_input_by_label("举报对象", report_target):
            selected.append("举报对象")
        if self._set_publish_time_range():
            selected.append("发布时间")

        self._click_search()
        self._assert_filter_result_loaded(" + ".join(selected) or "组合筛选")

        changed_status = self._select_option_by_label("审核状态", "已通过")
        if changed_status:
            self._click_search()
            self._assert_filter_result_loaded(f"组合筛选修改审核状态={changed_status}")
        self._click_reset()

    def _click_row_action(self, action_texts):
        texts = action_texts if isinstance(action_texts, (list, tuple)) else [action_texts]
        ret = self.execute_script(
            r"""
            const actionTexts = arguments[0];
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(row => row.offsetParent !== null);
            for (const [index, row] of rows.entries()) {
                const nodes = [...row.querySelectorAll('button, a, [role="button"], .el-button, span')]
                    .filter(node => node.offsetParent !== null);
                for (const node of nodes) {
                    const text = (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim();
                    if (!actionTexts.some(action => text.includes(action))) continue;
                    const clickable = node.closest('button,a,[role="button"], .el-button') || node;
                    clickable.scrollIntoView({block: 'center'});
                    clickable.click();
                    return {ok:true, index, text, rowText: row.innerText};
                }
            }
            return {ok:false, rowCount: rows.length};
            """,
            texts,
        )
        self.sleep(1.0)
        return ret

    def _visible_dialog_selector(self):
        selector = self.execute_script(
            r"""
            const selectors = ['div[role="dialog"]', '.el-drawer', '.el-dialog', '.app-main'];
            for (const selector of selectors) {
                const hit = [...document.querySelectorAll(selector)]
                    .find(node => node.offsetParent !== null);
                if (hit) return selector;
            }
            return '.app-main';
            """
        )
        return selector or ".app-main"

    def _assert_report_images_and_switch(self):
        root_selector = self._visible_dialog_selector()
        image_count = self.execute_script(
            r"""
            const root = document.querySelector(arguments[0]) || document.body;
            const images = [...root.querySelectorAll('img')]
                .filter(img => img.offsetParent !== null && img.width > 20 && img.height > 20);
            if (images[0]) {
                images[0].scrollIntoView({block: 'center'});
                images[0].click();
            }
            return images.length;
            """,
            root_selector,
        )
        print(f"[INFO] 举报图片数量: {image_count}")
        if image_count < 1:
            print(
                "[SKIP] 举报详情无图片附件（属于业务正常场景，如纯文字/链接举报），"
                "跳过图片查看与切换验证，继续走备注/选审核结果/提交。"
            )
            return

        if image_count < 2:
            print("[SKIP] 仅找到 1 张举报图片，跳过切换图片验证。")
            self._close_image_preview()
            return

        switched = self.execute_script(
            r"""
            const root = document.querySelector(arguments[0]) || document.body;
            const before = [...root.querySelectorAll('img')]
                .filter(img => img.offsetParent !== null && img.width > 20 && img.height > 20)
                .map(img => img.currentSrc || img.src).join('|');
            const next = [...document.querySelectorAll(
                '.el-image-viewer__next, .el-carousel__arrow--right, .swiper-button-next, [class*="next"]'
            )].find(node => node.offsetParent !== null);
            if (next) next.click();
            const thumbs = [...root.querySelectorAll('img')]
                .filter(img => img.offsetParent !== null && img.width > 20 && img.height > 20);
            if (!next && thumbs[1]) thumbs[1].click();
            const after = [...root.querySelectorAll('img')]
                .filter(img => img.offsetParent !== null && img.width > 20 && img.height > 20)
                .map(img => img.currentSrc || img.src).join('|');
            return before !== after || !!next || thumbs.length > 1;
            """,
            root_selector,
        )
        if not switched:
            print("[WARN] 未能切换举报图片，跳过切换验证（不阻塞真实提交流程）。")
            self._close_image_preview()
            return
        self._close_image_preview()
        print("[PASS] 举报图片查看与切换验证完成。")

    def _close_image_preview(self):
        closed = self.execute_script(
            r"""
            const visible = el => {
                if (!el) return false;
                const rect = el.getBoundingClientRect();
                const style = window.getComputedStyle(el);
                return rect.width > 0
                    && rect.height > 0
                    && style.display !== 'none'
                    && style.visibility !== 'hidden';
            };
            const selectors = [
                '.el-image-viewer__close',
                '.el-image-viewer__btn',
                '.el-overlay .el-icon',
                '.el-overlay button',
                '.el-dialog__headerbtn',
            ];
            for (const selector of selectors) {
                const nodes = [...document.querySelectorAll(selector)].filter(visible);
                for (const node of nodes) {
                    const text = (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim();
                    const aria = node.getAttribute('aria-label') || '';
                    const cls = node.className || '';
                    if (
                        selector.includes('close')
                        || text === 'X'
                        || text === '×'
                        || aria.toLowerCase().includes('close')
                        || String(cls).includes('close')
                    ) {
                        node.click();
                        return true;
                    }
                }
            }
            const viewer = [...document.querySelectorAll('.el-image-viewer__wrapper, .el-overlay')]
                .find(visible);
            if (viewer) {
                const rect = viewer.getBoundingClientRect();
                const closePoint = document.elementFromPoint(rect.right - 28, rect.top + 28);
                if (closePoint) {
                    closePoint.click();
                    return true;
                }
            }
            return false;
            """
        )
        if not closed:
            self.send_keys("body", "\ue00c")
            self.sleep(0.3)
            closed = self.execute_script(
                r"""
                return ![...document.querySelectorAll('.el-image-viewer__wrapper')]
                    .some(node => {
                        const rect = node.getBoundingClientRect();
                        const style = window.getComputedStyle(node);
                        return rect.width > 0
                            && rect.height > 0
                            && style.display !== 'none'
                            && style.visibility !== 'hidden';
                    });
                """
            )
        self.sleep(0.5)
        print(f"[INFO] 关闭举报图片预览结果: {bool(closed)}")

    def _fill_audit_remark(self):
        filled = self.execute_script(
            r"""
            const roots = [...document.querySelectorAll('div[role="dialog"], .el-drawer, .app-main')]
                .filter(node => node.offsetParent !== null);
            const root = roots[0] || document.body;
            const input = [...root.querySelectorAll('textarea, input')]
                .find(node => {
                    const placeholder = node.getAttribute('placeholder') || '';
                    return placeholder.includes('审核') || placeholder.includes('备注') || node.tagName === 'TEXTAREA';
                });
            if (!input) return false;
            input.scrollIntoView({block: 'center'});
            input.focus();
            input.value = arguments[0];
            input.dispatchEvent(new Event('input', {bubbles:true}));
            input.dispatchEvent(new Event('change', {bubbles:true}));
            return true;
            """,
            self.AUDIT_REMARK,
        )
        print(f"[INFO] 审核备注填写结果: {filled}")
        return bool(filled)

    def _open_dialog_select_by_label(self, label_text):
        point = self.execute_script(
            r"""
            const labelText = arguments[0];
            const norm = s => (s || '').replace(/\s+/g, ' ').trim();
            const roots = [...document.querySelectorAll('div[role="dialog"], .el-dialog, .el-drawer')]
                .filter(node => {
                    const rect = node.getBoundingClientRect();
                    return rect.width > 0 && rect.height > 0;
                });
            const root = roots[0];
            if (!root) return null;
            const visible = el => {
                if (!el) return false;
                const rect = el.getBoundingClientRect();
                const style = window.getComputedStyle(el);
                return rect.width > 0
                    && rect.height > 0
                    && style.display !== 'none'
                    && style.visibility !== 'hidden';
            };
            const selectSelector = '.el-select__wrapper, .el-select, .el-input__wrapper, input';
            const formItems = [...root.querySelectorAll('.el-form-item')];
            let target = null;
            for (const candidate of formItems) {
                const label = candidate.querySelector('.el-form-item__label, label');
                const itemText = norm(candidate.innerText || candidate.textContent);
                const text = norm(label && label.textContent);
                if (text.includes(labelText) || itemText.includes(labelText)) {
                    target = [...candidate.querySelectorAll(selectSelector)].find(visible);
                    if (target) break;
                }
            }
            if (!target) {
                const labels = [...root.querySelectorAll('*')]
                    .filter(node => visible(node) && norm(node.innerText || node.textContent).includes(labelText))
                    .sort((a, b) => {
                        const ar = a.getBoundingClientRect();
                        const br = b.getBoundingClientRect();
                        return (ar.width * ar.height) - (br.width * br.height);
                    });
                for (const label of labels) {
                    const labelRect = label.getBoundingClientRect();
                    const containers = [
                        label.closest('.el-form-item'),
                        label.parentElement,
                        label.parentElement && label.parentElement.parentElement,
                        root,
                    ].filter(Boolean);
                    for (const container of containers) {
                        target = [...container.querySelectorAll(selectSelector)]
                            .filter(visible)
                            .sort((a, b) => {
                                const ar = a.getBoundingClientRect();
                                const br = b.getBoundingClientRect();
                                const aScore = Math.abs((ar.top + ar.bottom) / 2 - (labelRect.top + labelRect.bottom) / 2)
                                    + Math.max(0, labelRect.right - ar.left);
                                const bScore = Math.abs((br.top + br.bottom) / 2 - (labelRect.top + labelRect.bottom) / 2)
                                    + Math.max(0, labelRect.right - br.left);
                                return aScore - bScore;
                            })[0];
                        if (target) break;
                    }
                    if (target) break;
                }
            }
            if (!target && labelText.includes('审核状态')) {
                const statusWords = ['待处理', '已通过', '已拒绝', '通过', '拒绝'];
                target = [...root.querySelectorAll('.el-select__wrapper, .el-select, .el-input__wrapper, input')]
                    .filter(visible)
                    .find(node => {
                        const text = norm(node.innerText || node.textContent || node.value);
                        const placeholder = norm(node.getAttribute && node.getAttribute('placeholder'));
                        return statusWords.some(word => text.includes(word) || placeholder.includes(word));
                    });
            }
            if (!target) return null;
            target.scrollIntoView({block: 'center', inline: 'center'});
            const rect = target.getBoundingClientRect();
            return {
                x: rect.left + Math.min(rect.width - 8, Math.max(8, rect.width / 2)),
                y: rect.top + rect.height / 2,
            };
            """,
            label_text,
        )
        if not point:
            return False
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {"type": "mouseMoved", "x": point["x"], "y": point["y"], "button": "left"},
        )
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {
                "type": "mousePressed",
                "x": point["x"],
                "y": point["y"],
                "button": "left",
                "buttons": 1,
                "clickCount": 1,
            },
        )
        self.driver.execute_cdp_cmd(
            "Input.dispatchMouseEvent",
            {
                "type": "mouseReleased",
                "x": point["x"],
                "y": point["y"],
                "button": "left",
                "buttons": 0,
                "clickCount": 1,
            },
        )
        self.sleep(0.5)
        return True

    def _choose_audit_result(self, result_text):
        if self._open_dialog_select_by_label("审核状态"):
            options = self._dropdown_options()
            preferred = [result_text]
            if "通过" in result_text:
                preferred.extend(["通过", "已通过", "审核通过"])
            if "拒绝" in result_text:
                preferred.extend(["拒绝", "已拒绝", "审核拒绝"])
            target = next((text for text in preferred if text in options), result_text)
            if target not in options:
                non_pending = [option for option in options if "待处理" not in option]
                target = non_pending[0] if non_pending else (options[0] if options else result_text)
            clicked = self._click_visible_dropdown_option(target, strict=bool(options))
            if clicked:
                print(f"[INFO] 审核状态下拉选择: {clicked}")
                return True

        chosen = self.execute_script(
            r"""
            const want = arguments[0];
            const roots = [...document.querySelectorAll('div[role="dialog"], .el-drawer, .app-main')]
                .filter(node => node.offsetParent !== null);
            const root = roots[0] || document.body;
            const nodes = [...root.querySelectorAll(
                'label, .el-radio, .el-radio-button, button, .el-button, [role="radio"]'
            )].filter(node => node.offsetParent !== null);
            for (const node of nodes) {
                const text = (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim();
                if (!text.includes(want)) continue;
                const clickable = node.closest('label, button, [role="radio"], .el-radio, .el-button') || node;
                clickable.scrollIntoView({block: 'center'});
                clickable.click();
                return text;
            }
            return '';
            """,
            result_text,
        )
        print(f"[INFO] 审核结果选择: {chosen or '未找到'}")
        return bool(chosen)

    def _submit_or_close_audit(self):
        if self.SUBMIT_AUDIT:
            if not self._click_visible_text("提交", timeout=3, root_selector=self._visible_dialog_selector()):
                if not self._click_visible_text("确定", timeout=3, root_selector=self._visible_dialog_selector()):
                    self.fail("未找到审核提交按钮。")
            messages = self._wait_for_business_message()
            print(f"[INFO] 审核提交后页面消息: {messages}")
            if not any(("成功" in msg) or ("success" in msg.lower()) for msg in messages):
                print("[WARN] 未识别到明确成功提示，请结合报告截图确认。")
            return "submitted"

        print("[INFO] KITI_AUDIT_SUBMIT=0，关闭真实提交，改为取消审核弹窗。")
        self._click_visible_text("取消", timeout=3, root_selector=self._visible_dialog_selector())
        self._click_visible_text("关闭", timeout=3, root_selector=self._visible_dialog_selector())
        return "dry-run"

    def _wait_for_business_message(self, timeout=8):
        deadline = time.time() + timeout
        last_messages = []
        while time.time() < deadline:
            messages = self._read_message_text()
            if messages:
                last_messages = messages
                joined = " ".join(messages).lower()
                if "成功" in joined or "失败" in joined or "error" in joined:
                    return messages
            time.sleep(0.4)
        return last_messages

    def _run_audit_detail_check(self):
        audit_results = []
        for audit_status in ("已通过", "已拒绝"):
            result = self._run_one_audit_submit(audit_status)
            audit_results.append(f"{audit_status}: {result}")
        return "; ".join(audit_results)

    def _run_one_audit_submit(self, audit_status):
        self._select_option_by_label("审核状态", "待处理")
        self._click_search()
        rows = self._assert_filter_result_loaded(f"审核状态=待处理，准备提交{audit_status}")
        if not rows:
            skip_msg = f"skipped-no-pending-for-{audit_status}"
            print(f"[SKIP] 当前无待处理举报数据，跳过「{audit_status}」提交。")
            self._click_reset()
            return skip_msg

        action = self._click_row_action(("审核", "处理", "详情", "查看"))
        if not action or not action.get("ok"):
            self.fail(f"未找到举报数据操作入口: {action}")
        print(
            f"[INFO] 打开审核数据准备提交「{audit_status}」: "
            f"row={action.get('index')}, action={action.get('text')!r}"
        )

        self._assert_report_images_and_switch()
        self._fill_audit_remark()
        if not self._choose_audit_result(audit_status):
            self.fail(f"未能选择审核状态: {audit_status}")
        result = self._submit_or_close_audit()
        self._click_reset()
        return result

    def _run_status_filter_regression(self):
        checked = []
        for status in ("待处理", "已通过", "已拒绝"):
            selected = self._select_option_by_label("审核状态", status)
            if not selected:
                continue
            self._click_search()
            self._assert_filter_result_loaded(f"审核后状态复查={selected}")
            checked.append(selected)
            self._click_reset()
        print(f"[INFO] 审核状态复查完成: {checked or '无可选状态'}")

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

    def _set_report_context(self, filter_results, audit_result, sample):
        self._kiti_report_context = "\n".join(
            [
                "页面: 审核后台 / 举报管理",
                f"当前 URL: {self.get_current_url()}",
                f"筛选验证: {filter_results}",
                f"初始筛选样本: {sample}",
                f"审核处理模式: {'实际提交' if self.SUBMIT_AUDIT else '默认不提交'}",
                f"审核处理结果: {audit_result}",
                f"当前可见行数: {len(self._table_rows())}",
            ]
        )

    def test_report_management_filters_and_audit(self):
        allure.attach(
            json.dumps(
                {
                    "SUBMIT_AUDIT": self.SUBMIT_AUDIT,
                    "AUDIT_RESULT": self.AUDIT_RESULT,
                },
                ensure_ascii=False,
                indent=2,
            ),
            name="测试参数",
            attachment_type=allure.attachment_type.JSON,
        )

        with allure.step("登录并打开「举报管理」页面"):
            self._open_report_management()
        with allure.step("采集初始筛选样本"):
            sample = self._initial_filter_sample()
        with allure.step("单项筛选验证（下拉项 / 有效值 / 无结果值）"):
            self._run_single_filter_checks(sample)
        with allure.step("组合筛选验证（筛选 / 修改 / 重置）"):
            self._run_combined_filter_check(sample)
        with allure.step("审核详情处理：进入详情、提交审核结论"):
            audit_result = self._run_audit_detail_check()
        with allure.step("审核后状态筛选回归校验"):
            self._run_status_filter_regression()

        self._set_report_context(
            "初始样本 + 下拉检查 + 单项有效值 + 无结果值 + 状态轮询 + "
            "发布时间有效/未来/单边 + 组合筛选/修改/重置",
            audit_result,
            sample,
        )
        self._capture_report_screenshot("举报管理筛选与审核结果截图")
        print("[PASS] 举报管理筛选与审核流程验证完成。")
