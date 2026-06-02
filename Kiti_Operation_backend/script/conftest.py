"""Pytest report helpers for Kiti Operation backend tests.

同时支持两种产出：
- pytest-html: ``--html=reports/<name>.html --self-contained-html``，本地单文件存档
- Allure:      ``--alluredir=reports/allure-results``，团队共享、历史趋势

本模块保持零强依赖：未安装 ``allure-pytest`` 或未传 ``--alluredir`` 时，
Allure 相关分支自动跳过，pytest-html 行为完全不变。
"""

import base64
import sys
from pathlib import Path

# 把仓库根插入 sys.path，使业务脚本可以 ``from kiti_common.settings import settings``。
_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import pytest
from pytest_html import extras

try:
    import allure
    from allure_commons.types import AttachmentType

    _ALLURE_AVAILABLE = True
except ImportError:  # pragma: no cover - allure 未装时降级
    allure = None
    AttachmentType = None
    _ALLURE_AVAILABLE = False


_DEFAULT_EPIC = "Kiti Operation Backend"

_REPORT_ZOOM_MARKER = "kiti-report-image-zoom"
_REPORT_ZOOM_ASSET = r"""
<style id="kiti-report-image-zoom-style">
.media img:not(.hidden) {
    cursor: zoom-in;
}
.kiti-image-zoom-overlay {
    align-items: center;
    background: rgba(0, 0, 0, 0.86);
    bottom: 0;
    display: flex;
    justify-content: center;
    left: 0;
    padding: 24px;
    position: fixed;
    right: 0;
    top: 0;
    z-index: 99999;
}
.kiti-image-zoom-overlay.hidden {
    display: none;
}
.kiti-image-zoom-overlay img {
    box-shadow: 0 0 24px rgba(0, 0, 0, 0.55);
    cursor: zoom-out;
    max-height: 94vh;
    max-width: 96vw;
    object-fit: contain;
}
.kiti-image-zoom-close {
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.35);
    border-radius: 18px;
    color: #fff;
    cursor: pointer;
    font-size: 18px;
    line-height: 32px;
    position: fixed;
    right: 24px;
    text-align: center;
    top: 18px;
    width: 34px;
}
</style>
<script id="kiti-report-image-zoom-script">
(function () {
    if (window.__kitiReportImageZoomReady) return;
    window.__kitiReportImageZoomReady = true;

    function ensureOverlay() {
        var overlay = document.querySelector('.kiti-image-zoom-overlay');
        if (overlay) return overlay;

        overlay = document.createElement('div');
        overlay.className = 'kiti-image-zoom-overlay hidden';
        overlay.innerHTML = '<button class="kiti-image-zoom-close" type="button" aria-label="Close">x</button><img alt="Zoomed screenshot">';
        document.body.appendChild(overlay);

        overlay.addEventListener('click', function (event) {
            if (event.target === overlay || event.target.classList.contains('kiti-image-zoom-close') || event.target.tagName === 'IMG') {
                overlay.classList.add('hidden');
            }
        });
        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape') overlay.classList.add('hidden');
        });
        return overlay;
    }

    document.addEventListener('click', function (event) {
        var image = event.target && event.target.closest && event.target.closest('.media img:not(.hidden)');
        if (!image || !image.src) return;

        event.preventDefault();
        event.stopPropagation();
        event.stopImmediatePropagation();

        var overlay = ensureOverlay();
        overlay.querySelector('img').src = image.src;
        overlay.classList.remove('hidden');
    }, true);
})();
</script>
"""


def _inject_report_image_zoom(report_path):
    if not report_path:
        return False

    path = Path(report_path)
    if not path.exists():
        return False

    html = path.read_text(encoding="utf-8", errors="ignore")
    if _REPORT_ZOOM_MARKER in html:
        return False

    asset = f"<!-- {_REPORT_ZOOM_MARKER} -->\n{_REPORT_ZOOM_ASSET}\n"
    if "</body>" in html:
        html = html.replace("</body>", f"{asset}</body>", 1)
    else:
        html = f"{html}\n{asset}"
    path.write_text(html, encoding="utf-8")
    return True


def _allure_enabled(config):
    if not _ALLURE_AVAILABLE:
        return False
    try:
        return bool(config.getoption("--alluredir", default=None))
    except (ValueError, KeyError):
        return False


def _attach_allure_artifacts(screenshot, screenshot_name, current_url, browser_logs_text, report_context):
    if not _ALLURE_AVAILABLE:
        return

    if screenshot:
        try:
            png_bytes = base64.b64decode(screenshot)
            allure.attach(png_bytes, name=screenshot_name, attachment_type=AttachmentType.PNG)
        except Exception as exc:
            print(f"[WARN] Allure 截图附加失败: {exc!r}")

    if current_url:
        try:
            allure.attach(current_url, name="当前页面 URL", attachment_type=AttachmentType.TEXT)
        except Exception as exc:
            print(f"[WARN] Allure URL 附加失败: {exc!r}")

    if browser_logs_text:
        try:
            allure.attach(browser_logs_text, name="浏览器控制台日志", attachment_type=AttachmentType.TEXT)
        except Exception as exc:
            print(f"[WARN] Allure 控制台日志附加失败: {exc!r}")

    if report_context:
        try:
            allure.attach(report_context, name="业务验证上下文", attachment_type=AttachmentType.TEXT)
        except Exception as exc:
            print(f"[WARN] Allure 业务上下文附加失败: {exc!r}")


@pytest.hookimpl(trylast=True, hookwrapper=True)
def pytest_sessionfinish(session, exitstatus):
    yield
    report_path = session.config.getoption("htmlpath", default=None)
    if _inject_report_image_zoom(report_path):
        print(f"[INFO] 已为 pytest-html 报告截图注入点击放大功能: {report_path}")


def pytest_collection_modifyitems(config, items):
    """为本目录所有用例补默认 Allure 业务标签（epic / feature / story）。

    用例自身仍可通过 ``@allure.epic/feature/story/severity`` 覆盖。
    """

    if not _allure_enabled(config):
        return

    for item in items:
        existing_labels = {
            (marker.kwargs.get("label_type"), marker.args[0] if marker.args else None)
            for marker in item.iter_markers(name="allure_label")
        }

        def _has(label_type):
            return any(label_type == lt for lt, _ in existing_labels)

        if not _has("epic"):
            item.add_marker(allure.epic(_DEFAULT_EPIC))

        if not _has("feature"):
            module_name = item.module.__name__.rsplit(".", 1)[-1]
            feature = module_name.replace("test_", "").replace("_", " ").strip().title() or module_name
            item.add_marker(allure.feature(feature))

        if not _has("story"):
            cls = getattr(item, "cls", None)
            story = cls.__name__ if cls is not None else item.name
            item.add_marker(allure.story(story))


@pytest.hookimpl(trylast=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return

    instance = getattr(item, "instance", None)
    screenshot = getattr(instance, "_kiti_report_screenshot", None)
    screenshot_name = getattr(instance, "_kiti_report_screenshot_name", "结果截图")
    report_context = getattr(instance, "_kiti_report_context", None)
    current_url = getattr(instance, "_kiti_report_url", None)
    browser_logs_text = getattr(instance, "_kiti_report_browser_logs", None)

    if instance is not None:
        driver = getattr(instance, "driver", None)
        if driver:
            if not screenshot:
                try:
                    screenshot = driver.get_screenshot_as_base64()
                    screenshot_name = "失败现场截图" if report.failed else "结果截图"
                except Exception as exc:
                    print(f"[WARN] 生成报告截图失败: {exc!r}")
            if not current_url:
                try:
                    current_url = driver.current_url
                except Exception as exc:
                    print(f"[WARN] 生成报告 URL 失败: {exc!r}")
            if not browser_logs_text:
                try:
                    browser_logs = driver.get_log("browser")
                except Exception:
                    browser_logs = []
                if browser_logs:
                    lines = [
                        f"{entry.get('level', '')} {entry.get('message', '')}".strip()
                        for entry in browser_logs[-20:]
                    ]
                    browser_logs_text = "\n".join(lines)

    if screenshot:
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.png(screenshot, name=screenshot_name))

    if current_url:
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.url(current_url, name="当前页面 URL"))

    if browser_logs_text:
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.text(browser_logs_text, name="浏览器控制台日志"))

    if report_context:
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.text(report_context, name="业务验证上下文"))

    if _allure_enabled(item.config):
        _attach_allure_artifacts(
            screenshot,
            screenshot_name,
            current_url,
            browser_logs_text,
            report_context,
        )
