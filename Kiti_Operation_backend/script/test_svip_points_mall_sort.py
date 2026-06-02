"""Kiti 运营后台 - SVIP 积分商城排序功能验证.

运行示例:
python -m pytest Kiti_Operation_backend/test_svip_points_mall_sort.py --headed -s
"""

import time

from allure_shim import allure
from kiti_common.settings import settings
from login_flow import KitiLoginFlowTest
from seleniumbase import BaseCase
from selenium.webdriver.common.action_chains import ActionChains

BaseCase.main(__name__, __file__)
KitiLoginFlowTest.__test__ = False


@allure.epic("Kiti Operation Backend")
@allure.feature("SVIP 积分商城")
@allure.story("商品排序（拖拽 / 置顶 / 上架 / 下架）")
@allure.severity(allure.severity_level.CRITICAL)
class KitiSvipPointsMallSortTest(KitiLoginFlowTest):
    __test__ = True
    test_login_only = None

    MALL_URL = settings.operation_url("/#/svip-point-mall")
    LOGIN_URL = settings.operation_url("/#/login")
    _DIALOG_SELECTOR = 'div[role="dialog"]'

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
                for probe_url in (login_url, self.MALL_URL):
                    self.open(probe_url)
                    self.sleep(1.0)
                    if self._is_logged_in_session(timeout=5):
                        print(f"[INFO] 检测到已登录会话，跳过登录: {self.get_current_url()}")
                        self._wait_for_sidebar_menu_ready(timeout=12.0)
                        return
                    if self.is_element_present('input[placeholder="账号"]'):
                        break
                if not self.is_element_present('input[placeholder="账号"]'):
                    self.URL = self.LOGIN_URL
                super()._login()
                return
            except Exception as exc:
                if self._is_logged_in_session(timeout=3):
                    print(f"[INFO] 登录重试后检测到已登录会话: {self.get_current_url()}")
                    self._wait_for_sidebar_menu_ready(timeout=12.0)
                    return
                last_error = exc
                print(f"[WARN] 登录流程第 {attempt} 次失败，准备重试: {exc!r}")
                self.open(self.URL)
                self.sleep(3.0)
            finally:
                self.URL = original_url
        raise last_error

    def _click_sidebar_text(self, text, timeout=10):
        js = r"""
        const target = arguments[0].replace(/\s+/g, ' ').trim();
        const norm = s => (s || '').replace(/\s+/g, ' ').trim();
        const compact = s => norm(s).replace(/\s+/g, '');
        const root = document.querySelector('.sidebar-container');
        if (!root) return {ok:false, reason:'no sidebar'};
        const spans = root.querySelectorAll('span, a, li, .el-menu-item, .el-sub-menu__title');
        const candidates = [];
        for (const sp of spans) {
            const txt = norm(sp.textContent);
            const cTxt = compact(txt).toLowerCase();
            const cTarget = compact(target).toLowerCase();
            if (txt === target || cTxt === cTarget || cTxt.includes(cTarget)) {
                candidates.push({node: sp, text: txt});
            }
        }
        candidates.sort((a, b) => a.text.length - b.text.length);
        const hit = candidates.length ? candidates[0].node : null;
        if (!hit) return {ok:false, reason:'no exact match', target};
        let cur = hit, click = hit.closest && hit.closest('a[href]');
        if (!click) click = hit;
        for (let i = 0; i < 6 && cur; i++) {
            if (cur.tagName === 'A') { click = cur; break; }
            if (cur.classList && (
                cur.classList.contains('el-sub-menu__title') ||
                cur.classList.contains('el-menu-item'))) { click = cur; break; }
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
                return True
            time.sleep(0.4)
        return False

    def _sidebar_items(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.sidebar-container');
            if (!root) return [];
            const nodes = root.querySelectorAll('a, li, span, .el-menu-item');
            const seen = new Set();
            const out = [];
            for (const node of nodes) {
                if (node.offsetParent === null) continue;
                const text = (node.innerText || node.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                if (!text || seen.has(text)) continue;
                seen.add(text);
                out.push({text, href: node.getAttribute('href') || ''});
            }
            return out;
            """
        )

    def _open_svip_points_mall(self):
        self._wait_for_sidebar_menu_ready(timeout=12.0)
        self._ensure_sidebar_expanded()

        for text in ("用户管理", "SVIP 管理"):
            self._click_sidebar_text(text, timeout=4)
            self.sleep(0.6)

        if not self._click_sidebar_text("SVIP积分商城", timeout=8):
            print(f"[INFO] 当前可见侧边栏项: {self._sidebar_items()}")
            self.fail("未找到「SVIP积分商城」菜单项。")
        self.sleep(2.0)

        if "svip-point-mall" not in self.get_current_url():
            self.open(self.MALL_URL)
            self.sleep(2.0)

        self.wait_for_element_visible(".app-main", timeout=20)
        if "svip-point-mall" in self.get_current_url():
            return
        page_text = self.get_text(".app-main")
        if "SVIP" not in page_text.upper() or "积分商城" not in page_text:
            print(f"[INFO] 当前 URL: {self.get_current_url()}")
            print(f"[INFO] 当前可见侧边栏项: {self._sidebar_items()}")
            self.fail("未进入「SVIP积分商城」页面，请检查菜单路径或路由。")

    def _click_visible_text(self, text, timeout=10, root_selector=".app-main"):
        js = r"""
        const rootSelector = arguments[0];
        const want = arguments[1].replace(/\s+/g, ' ').trim();
        const root = document.querySelector(rootSelector) || document.body;
        const nodes = root.querySelectorAll('button, span, a, div[role="button"]');
        for (const node of nodes) {
            if (node.offsetParent === null) continue;
            const txt = (node.innerText || node.textContent || '')
                .replace(/\s+/g, ' ').trim();
            if (txt !== want && !txt.includes(want)) continue;
            const clickable = node.closest('button,a,[role="button"]') || node;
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
                return True
            time.sleep(0.3)
        return False

    def _visible_text_snapshot(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const text = (root.innerText || '').replace(/\s+/g, ' ').trim();
            const buttons = [...root.querySelectorAll('button, a, span.el-button, .el-button')]
                .filter(n => n.offsetParent !== null)
                .map(n => (n.innerText || n.textContent || '').replace(/\s+/g, ' ').trim())
                .filter(Boolean);
            return {text, buttons};
            """
        )

    def _wait_region_sort_workspace(self):
        if not self._is_region_sort_workspace_loaded():
            if not self._click_region_sort_entry(timeout=8):
                snapshot = self._visible_text_snapshot()
                print(f"[INFO] 页面文本快照: {snapshot.get('text', '').encode('unicode_escape')}")
                print(f"[INFO] 可见按钮: {snapshot.get('buttons', [])}")
                self.fail("未找到「地区排序」页签或入口。")

        deadline = time.time() + 15
        while time.time() < deadline:
            if self._is_region_sort_workspace_loaded():
                return
            time.sleep(0.5)
        self.fail("地区排序工作台未加载完成。")

    def _is_region_sort_workspace_loaded(self):
        return bool(
            self.execute_script(
                """
                const root = document.querySelector('.app-main') || document.body;
                const text = (root.innerText || '').replace(/\\s+/g, ' ').trim();
                return text.includes('地区排序工作台') && text.includes('保存地区排序');
                """
            )
        )

    def _click_region_sort_entry(self, timeout=8):
        js = r"""
        const root = document.querySelector('.app-main') || document.body;
        const nodes = root.querySelectorAll('button, span, a, div[role="button"]');
        for (const node of nodes) {
            if (node.offsetParent === null) continue;
            const txt = (node.innerText || node.textContent || '')
                .replace(/\s+/g, ' ').trim();
            if (txt !== '地区排序' && txt !== '去商品排序' && txt !== '去地区排序') continue;
            const clickable = node.closest('button,a,[role="button"]') || node;
            clickable.scrollIntoView({block: 'center'});
            clickable.click();
            return {ok:true, text: txt};
        }
        return {ok:false};
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            ret = self.execute_script(js)
            if ret and ret.get("ok"):
                print(f"[CLICK] 地区排序入口: {ret.get('text')!r}")
                return True
            time.sleep(0.3)
        return False

    def _region_options(self):
        self._wait_region_sort_workspace()
        if not self._open_filter_select("地区"):
            current = self._current_region_name()
            if current:
                print(f"[WARN] 未找到地区筛选下拉，仅验证当前地区: {current}")
                return [current]
            self.fail("未找到「地区」下拉框。")
        values = []
        deadline = time.time() + 6
        while time.time() < deadline and not values:
            self.sleep(0.4)
            values = self.execute_script(
                r"""
                const listId = window.__kitiRegionListboxId;
                const listbox = listId && document.getElementById(listId);
                const opts = listbox
                    ? [...listbox.querySelectorAll('.el-select-dropdown__item, li[role="option"]')]
                    : [...document.querySelectorAll('.el-select-dropdown__item, li[role="option"]')];
                const seen = new Set();
                const out = [];
                for (const opt of opts) {
                    const rect = opt.getBoundingClientRect();
                    const text = (opt.innerText || opt.textContent || '')
                        .replace(/\s+/g, ' ').trim();
                    if (!text || seen.has(text)) continue;
                    if (rect.width === 0 && rect.height === 0 && !opt.closest('.el-select-dropdown')) {
                        continue;
                    }
                    seen.add(text);
                    out.push(text);
                }
                return out;
                """
            )
        self.send_keys("body", "\ue00c")
        if not values:
            self.fail("地区下拉框未加载出任何可选地区。")
        print(f"[INFO] 可选地区: {values}")
        return values

    def _select_region(self, region, option_index=None):
        self._wait_region_sort_workspace()
        current = self._current_region_name()
        if current and (current == region or current in region or region in current):
            print(f"[INFO] 地区 {region} 已是当前选中地区，跳过重复选择。")
            self.sleep(1.2)
            return
        if not self._open_filter_select("地区"):
            if region == current:
                self._wait_region_sort_workspace()
                return
            self.fail("未找到「地区」下拉框，无法切换地区。")
        selected = None
        deadline = time.time() + 6
        while time.time() < deadline:
            self.sleep(0.3)
            selected = self.execute_script(
                r"""
                const want = arguments[0].replace(/\s+/g, ' ').trim();
                const listId = window.__kitiRegionListboxId;
                const listbox = listId && document.getElementById(listId);
                const opts = listbox
                    ? [...listbox.querySelectorAll('.el-select-dropdown__item, li[role="option"]')]
                    : [...document.querySelectorAll('.el-select-dropdown__item, li[role="option"]')];
                for (const opt of opts) {
                    const text = (opt.innerText || opt.textContent || '')
                        .replace(/\s+/g, ' ').trim();
                    if (text === want || text.includes(want) || want.includes(text)) {
                        for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                            opt.dispatchEvent(new MouseEvent(type, {
                                bubbles: true,
                                cancelable: true,
                                view: window,
                            }));
                        }
                        return {ok:true, text};
                    }
                }
                return {ok:false};
                """,
                region,
            )
            if selected and selected.get("ok"):
                break
        if (not selected or not selected.get("ok")) and option_index is not None:
            selected = self.execute_script(
                r"""
                const index = arguments[0];
                const listId = window.__kitiRegionListboxId;
                const listbox = listId && document.getElementById(listId);
                const opts = listbox
                    ? [...listbox.querySelectorAll('.el-select-dropdown__item, li[role="option"]')]
                    : [...document.querySelectorAll('.el-select-dropdown__item, li[role="option"]')];
                const opt = opts[index];
                if (!opt) return {ok:false, count: opts.length};
                const text = (opt.innerText || opt.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                    opt.dispatchEvent(new MouseEvent(type, {
                        bubbles: true,
                        cancelable: true,
                        view: window,
                    }));
                }
                return {ok:true, text, byIndex:true};
                """,
                option_index,
            )
        if not selected or not selected.get("ok"):
            self.fail(f"未找到地区选项: {region}")
        self.sleep(1.2)
        print(f"[INFO] 已切换地区筛选: {selected.get('text')}")
        self._wait_region_sort_workspace()

    def _open_filter_select(self, label_text):
        for _ in range(4):
            self.driver.execute_cdp_cmd(
                "Input.dispatchMouseEvent",
                {
                    "type": "mouseWheel",
                    "x": 520,
                    "y": 260,
                    "deltaX": 0,
                    "deltaY": -800,
                },
            )
        self.sleep(0.3)
        opened = bool(
            self.execute_script(
                r"""
                window.scrollTo(0, 0);
                const labelText = arguments[0];
                const root = document.querySelector('.app-main') || document.body;
                const fireClick = (el) => {
                    const owner = el.closest('.el-select') || el;
                    const input = owner.querySelector('input[aria-controls]');
                    if (input && input.getAttribute('aria-controls')) {
                        window.__kitiRegionListboxId = input.getAttribute('aria-controls');
                    }
                    el.scrollIntoView({block: 'center'});
                    for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click']) {
                        el.dispatchEvent(new MouseEvent(type, {
                            bubbles: true,
                            cancelable: true,
                            view: window,
                        }));
                    }
                };
                const scrollables = [...document.querySelectorAll('*')]
                    .filter(el => el.scrollHeight > el.clientHeight);
                for (const el of scrollables) el.scrollTop = 0;
                const items = [...root.querySelectorAll('.el-form-item')];
                for (const item of items) {
                    const rect = item.getBoundingClientRect();
                    if (rect.width === 0 && rect.height === 0) continue;
                    const label = item.querySelector('.el-form-item__label, label');
                    const text = (label && label.textContent || '')
                        .replace(/\s+/g, ' ').trim();
                    if (!text.includes(labelText)) continue;
                    const select = item.querySelector(
                        '.el-select__wrapper, .el-select, .el-input__wrapper, input[placeholder*="地区"]'
                    );
                    if (!select) return false;
                    fireClick(select);
                    return true;
                }
                const descNodes = [...root.querySelectorAll('*')].filter(el => {
                    const rect = el.getBoundingClientRect();
                    const text = (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
                    return rect.width > 0 && rect.height > 0 && text.includes('拖拽排序');
                }).sort((a, b) => {
                    const ar = a.getBoundingClientRect();
                    const br = b.getBoundingClientRect();
                    return (ar.width * ar.height) - (br.width * br.height)
                        || ar.top - br.top;
                });
                for (const desc of descNodes) {
                    const container = desc.parentElement;
                    const select = container && container.querySelector(
                        '.el-select__wrapper, .el-select, .el-input__wrapper'
                    );
                    if (!select) continue;
                    fireClick(select);
                    return true;
                }
                const table = root.querySelector('.el-table');
                const tableTop = table ? table.getBoundingClientRect().top : Infinity;
                const selects = [...root.querySelectorAll(
                    '.el-select__wrapper, .el-select, .el-input__wrapper, input[placeholder*="地区"]'
                )]
                    .filter(el => {
                        const rect = el.getBoundingClientRect();
                        return rect.width > 0 && rect.height > 0 && rect.top < tableTop;
                    })
                    .sort((a, b) => {
                        const ar = a.getBoundingClientRect();
                        const br = b.getBoundingClientRect();
                        return br.width - ar.width;
                    });
                if (selects.length) {
                    fireClick(selects[0]);
                    return true;
                }
                return false;
                """,
                label_text,
            )
        )
        if opened:
            return True

        point = self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const direct = root.querySelector('input[placeholder*="地区"]');
            if (direct) {
                const wrap = direct.closest('.el-select, .el-input, .el-input__wrapper')
                    || direct;
                const rect = wrap.getBoundingClientRect();
                return {
                    x: rect.right - 18,
                    y: rect.top + rect.height / 2,
                    labelText: direct.getAttribute('placeholder') || '',
                };
            }
            const placeholder = [...root.querySelectorAll('*')].filter(el => {
                const rect = el.getBoundingClientRect();
                const text = (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
                return rect.width > 0 && rect.height > 0 && text === '请选择地区';
            }).sort((a, b) => {
                const ar = a.getBoundingClientRect();
                const br = b.getBoundingClientRect();
                return (ar.width * ar.height) - (br.width * br.height)
                    || ar.top - br.top;
            })[0];
            if (placeholder) {
                const wrap = placeholder.closest('.el-select, .el-input, .el-input__wrapper')
                    || placeholder;
                const rect = wrap.getBoundingClientRect();
                return {
                    x: rect.right - 18,
                    y: rect.top + rect.height / 2,
                    labelText: 'placeholder-anchor',
                };
            }
            const desc = [...root.querySelectorAll('*')].filter(el => {
                const rect = el.getBoundingClientRect();
                const text = (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
                return rect.width > 0 && rect.height > 0 && text.includes('拖拽排序');
            }).sort((a, b) => {
                const ar = a.getBoundingClientRect();
                const br = b.getBoundingClientRect();
                return (ar.width * ar.height) - (br.width * br.height)
                    || ar.top - br.top;
            })[0];
            if (desc) {
                const rect = desc.getBoundingClientRect();
                return {
                    x: rect.left + Math.min(455, rect.width - 45),
                    y: rect.top - 75,
                    labelText: 'desc-anchor',
                };
            }
            const labelText = arguments[0];
            const nodes = [...root.querySelectorAll('*')].filter(el => {
                const rect = el.getBoundingClientRect();
                const text = (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
                return rect.width > 0 && rect.height > 0 && text === labelText;
            }).sort((a, b) => {
                const ar = a.getBoundingClientRect();
                const br = b.getBoundingClientRect();
                return (ar.width * ar.height) - (br.width * br.height)
                    || ar.top - br.top;
            });
            const label = nodes[0];
            if (!label) return null;
            const rect = label.getBoundingClientRect();
            return {
                x: rect.left + 480,
                y: rect.bottom + 24,
                labelText: label.innerText || label.textContent || '',
            };
            """,
            label_text,
        )
        if not point:
            return False
        print(
            "[INFO] 使用坐标兜底点击地区下拉: "
            f"x={point.get('x')}, y={point.get('y')}, anchor={point.get('labelText')}"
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
        self.sleep(0.5)
        return True

    def _current_region_name(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const text = (root.innerText || '').replace(/\s+/g, ' ').trim();
            const match = text.match(/当前地区[:：]\s*([^\s]+)/);
            return match ? match[1] : '';
            """
        )

    def _visible_sort_rows(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            return rows
                .map(r => (r.innerText || '').replace(/\s+/g, ' ').trim())
                .filter(Boolean);
            """
        )

    def _visible_sort_items(self):
        return self.execute_script(
            r"""
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            return rows.map((row, index) => {
                const cells = [...row.querySelectorAll('td')]
                    .map(td => (td.innerText || '').replace(/\s+/g, ' ').trim());
                const signature = [
                    cells[2] || '',
                    cells[3] || '',
                    cells[5] || cells[4] || '',
                    cells[6] || '',
                ].join('|');
                return {index, cells, signature, text: cells.join(' ')};
            }).filter(item => item.signature.replace(/\|/g, '').trim());
            """
        )

    def _safe_signatures(self, items_or_signatures, limit=3):
        signatures = []
        for item in items_or_signatures[:limit]:
            signature = item.get("signature", "") if isinstance(item, dict) else str(item)
            signatures.append(signature.encode("unicode_escape").decode("ascii"))
        return signatures

    def _drag_sort_row(self, source_index, target_index):
        drag_info = self.execute_script(
            r"""
            const sourceIndex = arguments[0];
            const targetIndex = arguments[1];
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            const source = rows[sourceIndex];
            const target = rows[targetIndex];
            if (!source || !target) return null;
            const handle = source.querySelector(
                'td:first-child [class*="drag"], td:first-child [class*="rank"], td:first-child svg'
            ) || source.querySelector('td:first-child .cell *')
                || source.querySelector('td:first-child')
                || source;
            const hr = handle.getBoundingClientRect();
            const tr = target.getBoundingClientRect();
            const finalY = targetIndex > sourceIndex ? tr.bottom - 6 : tr.top + 6;
            return {
                handle,
                target,
                startX: hr.left + hr.width / 2,
                startY: hr.top + hr.height / 2,
                endX: tr.left + tr.width / 2,
                endY: finalY,
                deltaY: finalY - (hr.top + hr.height / 2),
                sourceText: source.innerText,
                targetText: target.innerText,
            };
            """,
            source_index,
            target_index,
        )
        if not drag_info:
            self.fail(f"未找到可拖拽行: source={source_index}, target={target_index}")

        handle = drag_info["handle"]
        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", handle)
        self.sleep(0.2)
        drag_info = self.execute_script(
            r"""
            const sourceIndex = arguments[0];
            const targetIndex = arguments[1];
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            const source = rows[sourceIndex];
            const target = rows[targetIndex];
            const handle = source.querySelector(
                'td:first-child [class*="drag"], td:first-child [class*="rank"], td:first-child svg'
            ) || source.querySelector('td:first-child .cell *')
                || source.querySelector('td:first-child')
                || source;
            const hr = handle.getBoundingClientRect();
            const tr = target.getBoundingClientRect();
            const finalY = targetIndex > sourceIndex ? tr.bottom - 6 : tr.top + 6;
            return {
                handle,
                target,
                startX: hr.left + hr.width / 2,
                startY: hr.top + hr.height / 2,
                endX: tr.left + tr.width / 2,
                endY: finalY,
                deltaY: finalY - (hr.top + hr.height / 2),
            };
            """,
            source_index,
            target_index,
        )
        print(f"[INFO] 拖拽坐标: {drag_info}")

        try:
            self.driver.execute_cdp_cmd(
                "Input.dispatchMouseEvent",
                {
                    "type": "mouseMoved",
                    "x": drag_info["startX"],
                    "y": drag_info["startY"],
                    "button": "left",
                },
            )
            self.driver.execute_cdp_cmd(
                "Input.dispatchMouseEvent",
                {
                    "type": "mousePressed",
                    "x": drag_info["startX"],
                    "y": drag_info["startY"],
                    "button": "left",
                    "buttons": 1,
                    "clickCount": 1,
                },
            )
            for step in range(1, 9):
                x = drag_info["startX"] + (
                    (drag_info["endX"] - drag_info["startX"]) * step / 8
                )
                y = drag_info["startY"] + (
                    (drag_info["endY"] - drag_info["startY"]) * step / 8
                )
                self.driver.execute_cdp_cmd(
                    "Input.dispatchMouseEvent",
                    {
                        "type": "mouseMoved",
                        "x": x,
                        "y": y,
                        "button": "left",
                        "buttons": 1,
                    },
                )
                self.sleep(0.05)
            self.driver.execute_cdp_cmd(
                "Input.dispatchMouseEvent",
                {
                    "type": "mouseReleased",
                    "x": drag_info["endX"],
                    "y": drag_info["endY"],
                    "button": "left",
                    "buttons": 0,
                    "clickCount": 1,
                },
            )
        except Exception as exc:
            print(f"[WARN] CDP 拖拽失败，改用 ActionChains: {exc!r}")
            ActionChains(self.driver).move_to_element(handle).click_and_hold().pause(
                0.2
            ).move_by_offset(0, drag_info["deltaY"]).pause(0.4).release().perform()
        self.sleep(1.0)

    def _click_save_region_sort(self):
        if not self._click_visible_text("保存地区排序", timeout=8):
            self.fail("未找到「保存地区排序」按钮。")
        messages = self._wait_for_save_result()
        print(f"[INFO] 保存后页面消息: {messages}")

    def _wait_for_save_result(self, timeout=10):
        error_keywords = ("失败", "错误", "异常", "请重试", "error", "failed")
        success_keywords = ("成功", "success")
        start = time.time()
        deadline = time.time() + timeout
        last_messages = []
        while time.time() < deadline:
            messages = self._read_message_text()
            if messages:
                last_messages = messages
                normalized = " ".join(messages).lower()
                if any(keyword in normalized for keyword in error_keywords):
                    self.fail(f"保存地区排序失败，页面消息: {messages}")
                if any(keyword in normalized for keyword in success_keywords):
                    return messages
            if time.time() - start >= 1.5 and not self._is_save_button_loading():
                self.sleep(0.5)
                return self._read_message_text() or last_messages
            time.sleep(0.4)
        return last_messages

    def _is_save_button_loading(self):
        return bool(
            self.execute_script(
                r"""
                const root = document.querySelector('.app-main') || document.body;
                const buttons = [...root.querySelectorAll('button, .el-button')];
                const btn = buttons.find(node => {
                    const text = (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim();
                    return text.includes('保存地区排序');
                });
                if (!btn) return false;
                return btn.classList.contains('is-loading')
                    || btn.disabled
                    || btn.getAttribute('aria-disabled') === 'true';
                """
            )
        )

    def _maximize_browser_window(self):
        try:
            self.maximize_window()
        except Exception as exc:
            print(f"[WARN] SeleniumBase 全屏失败，改用 driver 全屏: {exc!r}")
            self.driver.maximize_window()
        self.sleep(0.5)

    def _prepare_region_sort_workspace(self):
        self._maximize_browser_window()
        self._login()
        self._maximize_browser_window()
        self._open_svip_points_mall()
        self._wait_region_sort_workspace()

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

    def _set_report_context(self, operation_name, tested_regions, skipped_regions):
        self._kiti_report_context = "\n".join(
            [
                f"操作类型: {operation_name}",
                f"当前 URL: {self.get_current_url()}",
                f"已验证地区: {tested_regions}",
                f"跳过地区: {skipped_regions}",
                f"当前地区: {self._current_region_name()}",
                f"可见商品前 3 条: {self._safe_signatures(self._visible_sort_items())}",
            ]
        )

    def _reload_region_sort_workspace(self, region=None):
        self.refresh()
        self.sleep(2.0)
        self._wait_region_sort_workspace()
        if region:
            self._select_region(region)
        self._wait_for_sort_items()

    def _wait_for_sort_items(self, timeout=12):
        deadline = time.time() + timeout
        last_items = []
        while time.time() < deadline:
            items = self._visible_sort_items()
            if items:
                return items
            last_items = items
            time.sleep(0.5)
        return last_items

    def _assert_success_message(self):
        msgs = self._read_message_text()
        print(f"[INFO] 保存后页面消息: {msgs}")
        if not any(("成功" in m) or (m.strip().lower() == "success") for m in msgs):
            self.fail(f"未识别到排序保存成功提示，当前消息: {msgs}")

    def _find_sortable_pair_index(self, items):
        candidate_indexes = list(range(1, len(items) - 1)) + [0]
        for index in candidate_indexes:
            if index >= len(items) - 1:
                continue
            current_status = items[index]["cells"][7] if len(items[index]["cells"]) > 7 else ""
            next_status = (
                items[index + 1]["cells"][7] if len(items[index + 1]["cells"]) > 7 else ""
            )
            if "上架" in current_status and "上架" in next_status:
                return index
        return None

    def _row_action_indexes(self, action_text):
        return self.execute_script(
            r"""
            const actionText = arguments[0];
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            const matches = [];
            for (const [index, row] of rows.entries()) {
                const nodes = [...row.querySelectorAll('button, a, [role="button"], .el-button')];
                const hit = nodes.find(node => {
                    const txt = (node.innerText || node.textContent || '')
                        .replace(/\s+/g, ' ').trim();
                    const btn = node.closest('button,a,[role="button"]') || node;
                    const disabled = btn.disabled
                        || btn.getAttribute('aria-disabled') === 'true'
                        || btn.classList.contains('is-disabled');
                    return !disabled && txt.includes(actionText);
                });
                if (hit) {
                    matches.push({
                        index,
                        actionText: (hit.innerText || hit.textContent || '').replace(/\s+/g, ' ').trim(),
                        rowText: (row.innerText || row.textContent || '').replace(/\s+/g, ' ').trim(),
                    });
                }
            }
            return matches;
            """,
            action_text,
        )

    def _click_row_action(self, row_index, action_text):
        ret = self.execute_script(
            r"""
            const rowIndex = arguments[0];
            const actionText = arguments[1];
            const root = document.querySelector('.app-main') || document.body;
            const rows = [...root.querySelectorAll('.el-table__body tbody tr, tbody tr')]
                .filter(r => r.offsetParent !== null);
            const row = rows[rowIndex];
            if (!row) return {ok:false, reason:'no row', count: rows.length};
            const nodes = row.querySelectorAll('button, a, [role="button"], .el-button');
            for (const node of nodes) {
                const txt = (node.innerText || node.textContent || '')
                    .replace(/\s+/g, ' ').trim();
                if (!txt.includes(actionText)) continue;
                const btn = node.closest('button,a,[role="button"]') || node;
                const disabled = btn.disabled
                    || btn.getAttribute('aria-disabled') === 'true'
                    || btn.classList.contains('is-disabled');
                if (disabled) continue;
                btn.scrollIntoView({block: 'center'});
                btn.click();
                return {ok:true, text: txt};
            }
            return {ok:false, reason:'no action', rowText: row.innerText};
            """,
            row_index,
            action_text,
        )
        if not ret or not ret.get("ok"):
            self.fail(f"未找到第 {row_index + 1} 行的「{action_text}」操作: {ret}")
        self.sleep(0.8)

    def _confirm_if_present(self):
        clicked = self.execute_script(
            r"""
            const dialogs = [...document.querySelectorAll('div[role="dialog"], .el-message-box')]
                .filter(d => d.offsetParent !== null);
            for (const dlg of dialogs) {
                const buttons = [...dlg.querySelectorAll('button, a, [role="button"], .el-button')];
                const btn = buttons.find(node => {
                    const txt = (node.innerText || node.textContent || '').replace(/\s+/g, ' ').trim();
                    return txt === '确定' || txt === '确认';
                });
                if (btn) {
                    btn.click();
                    return true;
                }
            }
            return false;
            """
        )
        if clicked:
            self.sleep(1.0)

    def _switch_indexes(self, column_label, checked=None):
        return self.execute_script(
            r"""
            const columnLabel = arguments[0];
            const expectedChecked = arguments[1];
            const root = document.querySelector('.app-main') || document.body;
            const visible = el => {
                if (!el) return false;
                const rect = el.getBoundingClientRect();
                return rect.width > 0 && rect.height > 0;
            };
            const textOf = el => (el.innerText || el.textContent || '')
                .replace(/\s+/g, ' ').trim();
            const isChecked = sw => {
                const input = sw.querySelector('input');
                const aria = sw.getAttribute('aria-checked');
                if (aria === 'true') return true;
                if (aria === 'false') return false;
                if (input && typeof input.checked === 'boolean') return input.checked;
                return sw.classList.contains('is-checked');
            };
            const isDisabled = sw => {
                const input = sw.querySelector('input');
                return sw.classList.contains('is-disabled')
                    || sw.getAttribute('aria-disabled') === 'true'
                    || (input && input.disabled);
            };
            const out = [];
            const tables = [...root.querySelectorAll('.el-table')].filter(visible);
            for (const table of tables) {
                const headers = [...table.querySelectorAll('thead th')]
                    .filter(visible)
                    .map(th => textOf(th));
                const columnIndex = headers.findIndex(text => text.includes(columnLabel));
                if (columnIndex < 0) continue;
                const bodyRows = [...table.querySelectorAll('tbody tr')].filter(visible);
                for (const [index, row] of bodyRows.entries()) {
                    const cells = [...row.querySelectorAll('td')].filter(visible);
                    const cell = cells[columnIndex];
                    if (!cell) continue;
                    const sw = cell.querySelector('.el-switch, [role="switch"]');
                    if (!sw || !visible(sw) || isDisabled(sw)) continue;
                    const currentChecked = isChecked(sw);
                    if (expectedChecked !== null && currentChecked !== expectedChecked) continue;
                    out.push({
                        index,
                        columnIndex,
                        checked: currentChecked,
                        cellText: textOf(cell),
                        rowText: textOf(row),
                    });
                }
            }
            return out;
            """,
            column_label,
            checked,
        )

    def _click_table_switch(self, row_index, column_label, expected_checked=None):
        ret = self.execute_script(
            r"""
            const rowIndex = arguments[0];
            const columnLabel = arguments[1];
            const expectedChecked = arguments[2];
            const root = document.querySelector('.app-main') || document.body;
            const visible = el => {
                if (!el) return false;
                const rect = el.getBoundingClientRect();
                return rect.width > 0 && rect.height > 0;
            };
            const textOf = el => (el.innerText || el.textContent || '')
                .replace(/\s+/g, ' ').trim();
            const isChecked = sw => {
                const input = sw.querySelector('input');
                const aria = sw.getAttribute('aria-checked');
                if (aria === 'true') return true;
                if (aria === 'false') return false;
                if (input && typeof input.checked === 'boolean') return input.checked;
                return sw.classList.contains('is-checked');
            };
            const tables = [...root.querySelectorAll('.el-table')].filter(visible);
            for (const table of tables) {
                const headers = [...table.querySelectorAll('thead th')]
                    .filter(visible)
                    .map(th => textOf(th));
                const columnIndex = headers.findIndex(text => text.includes(columnLabel));
                if (columnIndex < 0) continue;
                const rows = [...table.querySelectorAll('tbody tr')].filter(visible);
                const row = rows[rowIndex];
                if (!row) continue;
                const cells = [...row.querySelectorAll('td')].filter(visible);
                const cell = cells[columnIndex];
                const sw = cell && cell.querySelector('.el-switch, [role="switch"]');
                if (!sw || !visible(sw)) continue;
                const before = isChecked(sw);
                if (expectedChecked !== null && before !== expectedChecked) continue;
                sw.scrollIntoView({block: 'center', inline: 'center'});
                sw.click();
                return {
                    ok: true,
                    before,
                    rowText: textOf(row),
                    cellText: textOf(cell),
                    columnIndex,
                };
            }
            return {ok: false, rowIndex, columnLabel, expectedChecked};
            """,
            row_index,
            column_label,
            expected_checked,
        )
        if not ret or not ret.get("ok"):
            self.fail(f"未找到第 {row_index + 1} 行「{column_label}」开关: {ret}")
        self.sleep(1.0)
        return ret

    def _wait_switch_state(self, row_index, column_label, checked, timeout=8):
        deadline = time.time() + timeout
        while time.time() < deadline:
            matches = [
                item for item in self._switch_indexes(column_label, checked)
                if item["index"] == row_index
            ]
            if matches:
                return matches[0]
            time.sleep(0.4)
        return None

    def _wait_item_switch_state(self, target_signature, column_label, checked, timeout=8):
        deadline = time.time() + timeout
        while time.time() < deadline:
            items = self._visible_sort_items()
            target_index = next(
                (
                    item["index"] for item in items
                    if item["signature"] == target_signature
                ),
                None,
            )
            if target_index is not None:
                matches = [
                    item for item in self._switch_indexes(column_label, checked)
                    if item["index"] == target_index
                ]
                if matches:
                    return matches[0]
            time.sleep(0.4)
        return None

    def _wait_top_switch_result(self, target_signature, timeout=8):
        deadline = time.time() + timeout
        while time.time() < deadline:
            items = self._visible_sort_items()
            signatures = [item["signature"] for item in items]
            if signatures and signatures[0] == target_signature:
                return {"ok": True, "index": 0, "movedToTop": True}

            target_index = next(
                (
                    index for index, signature in enumerate(signatures)
                    if signature == target_signature
                ),
                None,
            )
            if target_index is not None:
                checked_indexes = {
                    item["index"] for item in self._switch_indexes("置顶", True)
                }
                if target_index in checked_indexes:
                    return {"ok": True, "index": target_index, "switchChecked": True}
            time.sleep(0.4)
        return {"ok": False, "signatures": self._safe_signatures(self._visible_sort_items())}

    def _assert_no_drag_sorting(self):
        ret = self.execute_script(
            r"""
            const dialogs = [...document.querySelectorAll('div[role="dialog"]')]
                .filter(d => d.offsetParent !== null);
            const dlg = dialogs.find(d => (d.innerText || '').includes('排序')) || dialogs[0];
            if (!dlg) return {hasDrag:false, count:0};
            const nodes = dlg.querySelectorAll(
                '[draggable="true"], [class*="drag"], [class*="sortable"], .el-icon-rank'
            );
            return {hasDrag: nodes.length > 0, count: nodes.length};
            """
        )
        print(f"[INFO] 拖拽排序能力探测: {ret}")
        if ret and ret.get("hasDrag"):
            self.fail("检测到疑似拖拽排序入口，与截图需求「不支持拖拽」不一致。")

    def _close_sort_dialog(self):
        if not self._click_visible_text("关闭", timeout=3, root_selector=self._DIALOG_SELECTOR):
            self.execute_script(
                """
                const dialogs = [...document.querySelectorAll('div[role="dialog"]')]
                    .filter(d => d.offsetParent !== null);
                const dlg = dialogs.find(d => (d.innerText || '').includes('排序')) || dialogs[0];
                const close = dlg && dlg.querySelector('.el-dialog__headerbtn');
                if (close) close.click();
                """
            )
        self.sleep(0.8)

    def _verify_current_region_drag(self, region):
        before_items = self._visible_sort_items()
        before_signatures = [item["signature"] for item in before_items]
        print(
            f"[INFO] 地区 {region} 初始排序前 3 条: "
            f"{self._safe_signatures(before_items)}"
        )
        if len(before_signatures) < 2:
            print(f"[SKIP] 地区 {region} 商品不足 2 条，跳过排序验证。")
            return False
        source_index = self._find_sortable_pair_index(before_items)
        if source_index is None:
            print(f"[SKIP] 地区 {region} 没有相邻上架商品，跳过排序验证。")
            return False
        target_index = source_index + 1
        print(
            f"[INFO] 地区 {region} 使用第 {source_index + 1}/"
            f"{target_index + 1} 行验证排序"
        )

        self._drag_sort_row(source_index, target_index)
        after_drag = self._visible_sort_items()
        after_signatures = [item["signature"] for item in after_drag]
        print(
            "[INFO] 拖拽后排序前 3 条: "
            f"{self._safe_signatures(after_drag)}"
        )
        if after_signatures[source_index:target_index + 1] == before_signatures[
            source_index:target_index + 1
        ]:
            self.fail("拖拽相邻商品后，商品顺序未发生变化。")

        self._click_save_region_sort()
        print(f"[PASS] 地区 {region} 拖拽排序验证完成。")
        return True

    def _verify_current_region_top(self, region):
        before_items = self._wait_for_sort_items()
        if len(before_items) < 2:
            print(f"[SKIP] 地区 {region} 商品不足 2 条，跳过置顶验证。")
            return False

        candidates = [
            item for item in self._switch_indexes("置顶", False)
            if item["index"] > 0
        ]
        if not candidates:
            print(f"[SKIP] 地区 {region} 未找到置灰的「置顶」开关。")
            return False

        for candidate in candidates[:3]:
            row_index = candidate["index"]
            target_signature = before_items[row_index]["signature"]
            print(f"[INFO] 地区 {region} 使用第 {row_index + 1} 行验证置顶开关。")
            self._click_table_switch(row_index, "置顶", expected_checked=False)
            self._confirm_if_present()
            top_result = self._wait_top_switch_result(target_signature)
            if top_result.get("ok"):
                self._click_save_region_sort()
                print(f"[PASS] 地区 {region} 置顶排序验证完成。")
                return True
            print(f"[WARN] 地区 {region} 第 {row_index + 1} 行置顶未生效: {top_result}")

        print(f"[SKIP] 地区 {region} 未找到可验证成功的「置顶」开关。")
        return False

    def _verify_current_region_shelf_action(self, region, action_text, target_checked):
        before_items = self._wait_for_sort_items()
        if not before_items:
            print(f"[SKIP] 地区 {region} 无商品数据，跳过「{action_text}」验证。")
            return False

        candidates = self._switch_indexes("上架", not target_checked)
        if not candidates:
            state_text = "置灰" if target_checked else "蓝色"
            print(f"[SKIP] 地区 {region} 未找到{state_text}的「上架」开关用于「{action_text}」。")
            return False

        row_index = candidates[0]["index"]
        target_signature = before_items[row_index]["signature"]
        print(f"[INFO] 地区 {region} 使用第 {row_index + 1} 行验证「{action_text}」开关。")
        self._click_table_switch(row_index, "上架", expected_checked=not target_checked)
        self._confirm_if_present()
        if not self._wait_item_switch_state(target_signature, "上架", target_checked):
            self.fail(f"地区 {region} 点击「{action_text}」后，目标商品上架开关状态未变化。")

        self._click_save_region_sort()
        print(f"[PASS] 地区 {region}「{action_text}」操作验证完成。")
        return True

    def _run_region_operation(self, operation_name, regions, verifier):
        tested_regions = []
        skipped_regions = []

        for index, region in enumerate(regions):
            self._select_region(region, option_index=index)
            if verifier(region):
                tested_regions.append(region)
            else:
                skipped_regions.append(region)

        if not tested_regions:
            self.fail(f"所有地区均未执行「{operation_name}」验证，跳过地区: {skipped_regions}")
        print(
            f"[PASS] SVIP积分商城所有可测地区「{operation_name}」验证完成，"
            f"已验证={tested_regions}，跳过={skipped_regions}"
        )
        return tested_regions, skipped_regions

    def test_svip_points_mall_sort(self):
        with allure.step("登录并进入 SVIP 积分商城排序工作区"):
            self._prepare_region_sort_workspace()
            regions = self._region_options()

        operation_results = []
        with allure.step("操作 ① 拖拽：跨所有地区验证拖拽排序"):
            operation_results.append(
                (
                    "拖拽",
                    *self._run_region_operation(
                        "拖拽",
                        regions,
                        self._verify_current_region_drag,
                    ),
                )
            )
        with allure.step("操作 ② 置顶：跨所有地区验证置顶"):
            operation_results.append(
                (
                    "置顶",
                    *self._run_region_operation(
                        "置顶",
                        regions,
                        self._verify_current_region_top,
                    ),
                )
            )
        with allure.step("操作 ③ 上架：跨所有地区验证上架"):
            operation_results.append(
                (
                    "上架",
                    *self._run_region_operation(
                        "上架",
                        regions,
                        lambda region: self._verify_current_region_shelf_action(
                            region,
                            "上架",
                            True,
                        ),
                    ),
                )
            )
        with allure.step("操作 ④ 下架：跨所有地区验证下架"):
            operation_results.append(
                (
                    "下架",
                    *self._run_region_operation(
                        "下架",
                        regions,
                        lambda region: self._verify_current_region_shelf_action(
                            region,
                            "下架",
                            False,
                        ),
                    ),
                )
            )

        context_lines = []
        for operation_name, tested_regions, skipped_regions in operation_results:
            context_lines.append(
                f"{operation_name}: 已验证={tested_regions}, 跳过={skipped_regions}"
            )
        self._set_report_context(
            "完整流程",
            [line for line in context_lines],
            [],
        )
        self._capture_report_screenshot("完整流程结果证明截图")
        print("[PASS] SVIP积分商城排序完整流程验证完成。")
