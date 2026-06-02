"""会话级持久化：cookie + localStorage + sessionStorage 都落盘，下次启动直接复用，绕开 OCR.

文件位置：``<repo_root>/.cache/kiti_session_<kind>.json``

文件内容：

```json
{
    "kind": "operation",
    "url": "https://operation-manage.test.4dim.ai",
    "saved_at": "2026-05-29T12:34:56+08:00",
    "username": "hemanning",
    "cookies": [{"name": "...", "value": "...", "domain": "...", "path": "/", ...}],
    "local_storage": {"token": "...", "user-info": "..."},
    "session_storage": {}
}
```

为什么除了 cookie 还要存 storage：

- Element-Plus 后台常把 token 同时写入 cookie 和 localStorage，前端启动时优先读 localStorage
- 若只注入 cookie 不注入 storage，前端会判定"无 token" → redirect 到 /#/login

过期策略（满足任一即视为过期）：

1. ``saved_at`` 距今超过 ``settings.session_cache_ttl_hours`` 小时
2. 缓存中标注的 ``username`` 与当前 ``settings.username`` 不一致
3. 缓存中标注的 ``url`` 与当前 ``settings`` 中对应 backend 的 base_url 不一致
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

from kiti_common.settings import settings


def _cache_file(kind: str) -> Path:
    return settings.session_cache_dir / f"kiti_session_{kind.lower()}.json"


def _expected_base_url(kind: str) -> str:
    kind = kind.lower()
    if kind == "operation":
        return settings.operation_base_url
    if kind == "audit":
        return settings.audit_base_url
    raise ValueError(f"未知 backend 类型: {kind!r}")


def _log(msg: str) -> None:
    """避免依赖 logging 在测试中带来的副作用，直接写 stdout 并 flush."""

    sys.stdout.write(msg + "\n")
    sys.stdout.flush()


def save_session(
    kind: str,
    cookies: Iterable[dict[str, Any]],
    local_storage: Optional[dict[str, str]] = None,
    session_storage: Optional[dict[str, str]] = None,
) -> Path:
    """登录成功后调用，把 cookies + storage 全量落盘.

    Args:
        kind: ``"operation"`` 或 ``"audit"``
        cookies: ``driver.get_cookies()`` 的返回值
        local_storage: 形如 ``{"token": "...", ...}`` 的字典
        session_storage: 同上

    Returns:
        缓存文件路径
    """

    settings.session_cache_dir.mkdir(parents=True, exist_ok=True)
    target = _cache_file(kind)

    payload = {
        "kind": kind.lower(),
        "url": _expected_base_url(kind),
        "saved_at": datetime.now(timezone.utc).astimezone().isoformat(),
        "username": settings.username,
        "cookies": list(cookies or []),
        "local_storage": dict(local_storage or {}),
        "session_storage": dict(session_storage or {}),
    }

    target.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    _log(
        f"[SESSION] 已保存 {kind} 会话 -> {target}（{len(payload['cookies'])} 条 cookie，"
        f"{len(payload['local_storage'])} 项 localStorage，"
        f"{len(payload['session_storage'])} 项 sessionStorage）"
    )
    return target


# 兼容旧调用：仅保存 cookies、不带 storage
def save_cookies(kind: str, cookies: Iterable[dict[str, Any]]) -> Path:
    return save_session(kind, cookies)


def load_session(kind: str) -> Optional[dict[str, Any]]:
    """读取会话缓存，返回 ``{"cookies": [...], "local_storage": {...}, "session_storage": {...}}``.

    若不存在 / 过期 / 上下文不匹配，返回 ``None``，并自动清理过期文件。
    """

    target = _cache_file(kind)
    if not target.exists():
        return None

    try:
        payload = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        _log(f"[SESSION] 会话缓存文件损坏，丢弃: {target}（{exc!r}）")
        try:
            target.unlink()
        except OSError:
            pass
        return None

    if payload.get("username") != settings.username:
        _log(
            f"[SESSION] 会话缓存用户名不匹配（缓存 {payload.get('username')!r} vs 当前 "
            f"{settings.username!r}），丢弃"
        )
        clear_cookies(kind)
        return None

    if payload.get("url") != _expected_base_url(kind):
        _log(
            f"[SESSION] 会话缓存域名不匹配（缓存 {payload.get('url')!r} vs 当前 "
            f"{_expected_base_url(kind)!r}），丢弃"
        )
        clear_cookies(kind)
        return None

    saved_at_raw = payload.get("saved_at")
    if not saved_at_raw:
        clear_cookies(kind)
        return None

    try:
        saved_at = datetime.fromisoformat(saved_at_raw)
    except ValueError:
        clear_cookies(kind)
        return None

    ttl = timedelta(hours=settings.session_cache_ttl_hours)
    if datetime.now(timezone.utc).astimezone() - saved_at > ttl:
        _log(
            f"[SESSION] 会话缓存已过期（>{settings.session_cache_ttl_hours}h），丢弃: {target}"
        )
        clear_cookies(kind)
        return None

    cookies = payload.get("cookies") or []
    local_storage = payload.get("local_storage") or {}
    session_storage = payload.get("session_storage") or {}

    if not cookies and not local_storage:
        # 全空缓存没有恢复价值
        return None

    _log(
        f"[SESSION] 命中 {kind} 会话缓存 -> {target}（{len(cookies)} cookie / "
        f"{len(local_storage)} localStorage / {len(session_storage)} sessionStorage）"
    )
    return {
        "cookies": cookies,
        "local_storage": local_storage,
        "session_storage": session_storage,
    }


# 兼容旧调用：返回 cookie 列表（不带 storage）
def load_cookies(kind: str) -> Optional[list[dict[str, Any]]]:
    data = load_session(kind)
    if not data:
        return None
    return data.get("cookies") or None


def clear_cookies(kind: str) -> None:
    """删除指定 backend 的会话缓存文件（若存在）."""

    target = _cache_file(kind)
    if target.exists():
        try:
            target.unlink()
            _log(f"[SESSION] 已清理 {kind} 会话缓存: {target}")
        except OSError as exc:
            _log(f"[SESSION] 清理 {kind} 会话缓存失败: {target}（{exc!r}）")


# 别名，保持命名一致性
clear_session = clear_cookies


__all__ = [
    "save_session",
    "save_cookies",
    "load_session",
    "load_cookies",
    "clear_session",
    "clear_cookies",
]
