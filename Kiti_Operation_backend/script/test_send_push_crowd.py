"""Kiti 运营后台 - 人群包发送 push 脚本.

路径: 活动配置 -> push 列表 -> 新增

运行示例:
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s --html=reports/push_send_crowd.html --self-contained-html

自定义人群包模板:
python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s --data="package_file=Kiti_Operation_backend/test_data/模板.txt"

关闭真实提交:
PowerShell: $env:KITI_PUSH_SEND_SUBMIT="0"; python -m pytest Kiti_Operation_backend/script/test_send_push_crowd.py --headed -s
"""

import json
import os
import re
from pathlib import Path

from allure_shim import allure
from seleniumbase import BaseCase
from test_send_push_non_crowd import (
    KitiSendPushNonCrowdTest,
    _jump_type_value,
    get_push_params,
)

BaseCase.main(__name__, __file__)
KitiSendPushNonCrowdTest.__test__ = False


DEFAULT_PACKAGE_FILE = (
    Path(__file__).resolve().parents[1] / "test_data" / "模板.txt"
)
PACKAGE_FILE_KEYS = (
    "package_file",
    "package",
    "crowd_file",
    "crowd_package",
    "user_package",
    "人群包",
    "模板",
)


def _normalize_key(key):
    return re.sub(r"[\s-]+", "_", str(key).strip().lower())


def _parse_data(raw_data):
    text = str(raw_data or "").strip()
    if not text:
        return {}

    values = {}
    for part in [part.strip() for part in re.split(r"[;,]", text) if part.strip()]:
        if "=" not in part:
            continue
        key, value = part.split("=", 1)
        values[_normalize_key(key)] = value.strip()
    return values


def _first_value(values, keys):
    return next((values[_normalize_key(key)] for key in keys if values.get(_normalize_key(key))), "")


def get_push_crowd_params(raw_data):
    params = get_push_params(raw_data)
    values = _parse_data(raw_data)
    package_file = (
        _first_value(values, PACKAGE_FILE_KEYS)
        or os.getenv("KITI_PUSH_PACKAGE_FILE")
        or str(DEFAULT_PACKAGE_FILE)
    )
    params["package_file"] = str(Path(package_file).expanduser())
    return params


@allure.epic("Kiti Operation Backend")
@allure.feature("Push 管理")
@allure.story("人群包发送 push")
@allure.severity(allure.severity_level.CRITICAL)
class KitiSendPushCrowdTest(KitiSendPushNonCrowdTest):
    __test__ = True
    test_login_only = None
    test_send_push_non_crowd = None

    def _upload_package_file(self, package_file):
        file_path = Path(package_file).expanduser()
        if not file_path.is_absolute():
            file_path = Path.cwd() / file_path
        if not file_path.exists():
            self.fail(f"人群包模板文件不存在: {file_path}")

        file_input = self.execute_script(
            r"""
            const labels = ['发布人群包', '人群包', '上传文件'];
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
            return null;
            """
        )
        if not file_input:
            self.fail("弹窗内未找到「发布人群包」上传 input[type=file]。")

        file_input.send_keys(str(file_path))
        print(f"[INFO] 已上传发布人群包模板: {file_path}")
        self.sleep(1.0)
        self._wait_loading_done()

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
        self._upload_package_file(params["package_file"])

    def _set_report_context(self, params, messages):
        self._kiti_report_context = "\n".join(
            [
                "操作类型: 人群包发送 push",
                f"当前 URL: {self.get_current_url()}",
                f"push 标题: {params['title']}",
                f"push 内容: {params['content']}",
                f"push 封面: {params['cover_image']}",
                f"跳转类型: {params['jump_type']}",
                f"跳转链接: {params['jump_link']}",
                f"发布群体: {params['publish_scope']}",
                "发布时间: 日期控件选择「此刻」",
                f"发布人群包模板: {params['package_file']}",
                f"真实提交: {self.SUBMIT_PUSH}",
                f"页面消息: {messages}",
            ]
        )

    def test_send_push_crowd(self):
        params = get_push_crowd_params(self.data)
        print(
            "[INFO] 人群包发送 push 参数: "
            f"title={params['title']!r}, content={params['content']!r}, "
            f"jump_type={params['jump_type']!r}, publish_scope={params['publish_scope']!r}, "
            f"cover_image={params['cover_image']!r}, package_file={params['package_file']!r}"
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
        with allure.step("填写 push 表单（含上传发布人群包模板）"):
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
            print("[PASS] 人群包发送 push 流程执行完成")
        else:
            with allure.step("仅校验填写并取消（KITI_PUSH_SEND_SUBMIT=0）"):
                self._click_dialog_cancel()
                print("[INFO] KITI_PUSH_SEND_SUBMIT=0，仅完成填写验证，未提交。")

        self._set_report_context(params, messages)
        self._capture_report_screenshot("人群包发送 push 结果")
