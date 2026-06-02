"""登录 helper：先尝试 cookie 会话复用，失败再走 UI 登录.

典型用法（在 ``login_flow.py._login`` 入口）::

    from kiti_common.auth import try_restore_session, persist_session

    if try_restore_session(self.driver, kind="operation",
                           base_url=settings.operation_base_url,
                           is_logged_in=self._is_logged_in_session):
        return  # cookie 复用成功，直接进入业务测试

    # ... 原 UI 登录逻辑 ...

    persist_session(self.driver, kind="operation")  # 登录成功后落盘

设计取舍：

- ``is_logged_in`` 由调用方传入回调，避免本模块耦合业务页面 DOM 结构
- 注入 cookie 必须**先访问目标域名**（否则 ``add_cookie`` 会抛 ``InvalidCookieDomainException``）
- 任何 cookie 注入失败都仅打日志，不抛出；最终通过 ``is_logged_in`` 二次确认
- ``api_login`` 当前是占位 stub；后端提供登录接口后填充实现
"""

from __future__ import annotations

import sys
from typing import Any, Callable

from kiti_common.session_cache import (
    clear_session,
    load_session,
    save_session,
)


def _log(msg: str) -> None:
    sys.stdout.write(msg + "\n")
    sys.stdout.flush()


def _read_storage(driver: Any, storage: str) -> dict[str, str]:
    """读取 localStorage 或 sessionStorage 全量键值为 dict."""

    js = (
        "return Object.fromEntries("
        f"Object.keys(window.{storage}).map(k => [k, window.{storage}.getItem(k)])"
        ");"
    )
    try:
        result = driver.execute_script(js)
        return {str(k): str(v) for k, v in (result or {}).items()}
    except Exception as exc:
        _log(f"[SESSION] 读取 {storage} 失败（忽略）: {exc!r}")
        return {}


def _write_storage(driver: Any, storage: str, data: dict[str, str]) -> None:
    """把 dict 全量写回 localStorage / sessionStorage."""

    if not data:
        return
    js = (
        f"const data = arguments[0];"
        f"for (const k of Object.keys(data)) {{ window.{storage}.setItem(k, data[k]); }}"
        f"return window.{storage}.length;"
    )
    try:
        driver.execute_script(js, data)
    except Exception as exc:
        _log(f"[SESSION] 写入 {storage} 失败（忽略，但会影响登录态）: {exc!r}")


def try_restore_session(
    driver: Any,
    *,
    kind: str,
    base_url: str,
    is_logged_in: Callable[[], bool],
    probe_url: str | None = None,
    settle_seconds: float = 1.5,
) -> bool:
    """从缓存读取 cookie，注入后访问 ``probe_url``，调用 ``is_logged_in()`` 判定是否已登录.

    成功 → 返回 ``True``，可直接进入业务测试；
    失败 → 自动清理缓存并返回 ``False``，调用方继续走 UI 登录。

    Args:
        driver: Selenium WebDriver（通常是 ``self.driver``）
        kind: ``"operation"`` 或 ``"audit"``
        base_url: **必须**是 cookie 域名所在的根（如 ``https://operation-manage.test.4dim.ai``），
            用于注入 cookie 前的首次 navigate；selenium add_cookie 要求当前 document 与 cookie 同源
        is_logged_in: 无参回调，返回 ``True`` 表示当前页面已是登录后的状态
        probe_url: 注入 cookie 后用来"触发前端鉴权 + 路由"的 URL；默认等于 ``base_url``。
            **若 base_url 会触发 SSO 跳转（如企业微信扫码）**，必须传入绕过 SSO 的 URL，
            否则页面会被 redirect 到第三方域，登录态校验必然失败。
        settle_seconds: 注入完成后等待页面稳定的时间（避免 SPA 异步路由跳转误判）
    """

    data = load_session(kind)
    if not data:
        return False

    cookies = data.get("cookies") or []
    local_storage = data.get("local_storage") or {}
    session_storage = data.get("session_storage") or {}

    target_url = probe_url or base_url

    try:
        # add_cookie / write storage 都要求当前文档与目标 origin 同源，必须先 navigate 到 base_url
        driver.get(base_url)
    except Exception as exc:
        _log(f"[SESSION] 注入前打开 {base_url} 失败，放弃复用: {exc!r}")
        return False

    inject_failed = 0
    for cookie in cookies:
        clean = {k: v for k, v in cookie.items() if k != "sameSite"}
        try:
            driver.add_cookie(clean)
        except Exception as exc:
            inject_failed += 1
            _log(
                f"[SESSION] 注入 cookie 失败: name={cookie.get('name')!r} -> {exc!r}"
            )

    if inject_failed:
        _log(f"[SESSION] 共 {inject_failed} 条 cookie 注入失败，仍继续校验登录态")

    # 在 base_url origin 下注入 localStorage / sessionStorage
    # （Element-Plus admin 经常把 token 放在 localStorage，仅 cookie 不足以让前端识别登录态）
    _write_storage(driver, "localStorage", local_storage)
    _write_storage(driver, "sessionStorage", session_storage)

    try:
        # 注入完成后访问业务路径（必须包含 disable_sso 等绕 SSO 参数），让前端识别已登录状态
        driver.get(target_url)
    except Exception as exc:
        _log(f"[SESSION] 注入后打开 {target_url} 失败: {exc!r}")
        clear_session(kind)
        return False

    # 等待 SPA 路由/前端鉴权 watcher 完成跳转
    try:
        import time

        time.sleep(settle_seconds)
    except Exception:
        pass

    try:
        post_inject_url = driver.current_url
    except Exception:
        post_inject_url = "<unknown>"
    try:
        live_cookies = sorted({c.get("name") for c in driver.get_cookies()})
    except Exception:
        live_cookies = "<unreadable>"
    _log(
        f"[SESSION] 注入后页面: url={post_inject_url!r} live_cookies={live_cookies}"
    )

    try:
        ok = bool(is_logged_in())
    except Exception as exc:
        _log(f"[SESSION] 登录态校验回调抛出异常，按未登录处理: {exc!r}")
        ok = False

    if ok:
        try:
            current_url = driver.current_url
        except Exception:
            current_url = "<unknown>"
        _log(f"[SESSION] 会话复用成功，跳过 UI 登录: {current_url}")
        return True

    try:
        final_url = driver.current_url
    except Exception:
        final_url = "<unknown>"
    _log(
        f"[SESSION] 会话已注入但登录态校验未通过（最终 url={final_url!r}），"
        "清理缓存并改走 UI 登录"
    )
    clear_session(kind)
    return False


def persist_session(driver: Any, *, kind: str) -> None:
    """登录成功后调用，把当前 driver 的 cookie + localStorage + sessionStorage 全量持久化."""

    try:
        cookies = driver.get_cookies()
    except Exception as exc:
        _log(f"[SESSION] 读取 driver cookie 失败，跳过持久化: {exc!r}")
        return

    local_storage = _read_storage(driver, "localStorage")
    session_storage = _read_storage(driver, "sessionStorage")

    if not cookies and not local_storage:
        _log("[SESSION] driver 无任何 cookie / localStorage，跳过持久化")
        return

    save_session(kind, cookies, local_storage, session_storage)


def api_login(kind: str, username: str, password: str) -> list[dict[str, Any]]:
    """通过登录 API 直接拿 cookie（占位 stub，等业务方提供接口后填充）.

    预期实现示意：

    ```python
    import requests
    resp = requests.post(f"{base_url}/api/login",
                         json={"username": username, "password": password,
                               "captcha": "..." })
    resp.raise_for_status()
    return [{"name": "SESSIONID", "value": resp.cookies["SESSIONID"], ...}]
    ```

    完成后业务脚本的 ``_login`` 入口顺序可改为：
    ``api_login -> add_cookie -> is_logged_in -> persist_session``，
    彻底告别 OCR。
    """

    raise NotImplementedError(
        "Kiti 测试环境登录接口尚未对接；当前请使用 try_restore_session + UI 登录 fallback。"
    )


__all__ = ["try_restore_session", "persist_session", "api_login"]
