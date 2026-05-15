"""Pytest report helpers for Kiti Operation backend tests."""

from pathlib import Path

import pytest
from pytest_html import extras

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


@pytest.hookimpl(trylast=True, hookwrapper=True)
def pytest_sessionfinish(session, exitstatus):
    yield
    report_path = session.config.getoption("htmlpath", default=None)
    if _inject_report_image_zoom(report_path):
        print(f"[INFO] 已为测试报告截图注入点击放大功能: {report_path}")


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

    if not screenshot and instance is not None:
        driver = getattr(instance, "driver", None)
        if driver:
            try:
                screenshot = driver.get_screenshot_as_base64()
                screenshot_name = "失败现场截图" if report.failed else "结果截图"
            except Exception as exc:
                print(f"[WARN] 生成报告截图失败: {exc!r}")

    if screenshot:
        report.extras = getattr(report, "extras", [])
        report.extras.append(extras.png(screenshot, name=screenshot_name))

    if instance is not None:
        report.extras = getattr(report, "extras", [])
        driver = getattr(instance, "driver", None)
        if driver:
            try:
                report.extras.append(extras.url(driver.current_url, name="当前页面 URL"))
            except Exception as exc:
                print(f"[WARN] 生成报告 URL 失败: {exc!r}")
            try:
                browser_logs = driver.get_log("browser")
            except Exception:
                browser_logs = []
            if browser_logs:
                lines = [
                    f"{entry.get('level', '')} {entry.get('message', '')}".strip()
                    for entry in browser_logs[-20:]
                ]
                report.extras.append(extras.text("\n".join(lines), name="浏览器控制台日志"))

        if report_context:
            report.extras.append(extras.text(report_context, name="业务验证上下文"))
