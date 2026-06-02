"""集中管理 Kiti 后台自动化测试的环境配置（URL / 凭据 / 缓存策略）.

读取顺序：

1. 仓库根 ``.env`` / ``.env.local``（若存在 ``python-dotenv``，自动加载一次）
2. 当前进程环境变量 ``os.environ``
3. 模块内 hardcode 默认值（与重构前一致，保证向后兼容）

新增环境变量请保持 ``KITI_`` 前缀；只读不写。
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


REPO_ROOT = Path(__file__).resolve().parents[1]


def _load_dotenv_once() -> None:
    """若仓库根存在 ``.env`` / ``.env.local``，按顺序加载一次（不覆盖已存在的环境变量）.

    仅在 ``python-dotenv`` 可用时生效；不可用时静默跳过，行为退化为只读 ``os.environ``。
    """

    try:
        from dotenv import load_dotenv  # type: ignore
    except ImportError:
        return

    for filename in (".env", ".env.local"):
        path = REPO_ROOT / filename
        if path.exists():
            load_dotenv(path, override=False)


_load_dotenv_once()


def _env_str(key: str, default: str) -> str:
    value = os.getenv(key)
    return value if value not in (None, "") else default


def _env_int(key: str, default: int) -> int:
    raw = os.getenv(key)
    if raw in (None, ""):
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def _env_bool(key: str, default: bool) -> bool:
    raw = os.getenv(key)
    if raw is None:
        return default
    return raw.strip().lower() not in ("", "0", "false", "no", "off")


def _normalize_base_url(url: str) -> str:
    """统一去掉 trailing slash，方便后续 ``base_url + "/#/path"`` 拼接."""

    return url.rstrip("/")


@dataclass(frozen=True)
class KitiSettings:
    """所有可被环境变量覆盖的配置项，运行期不可变."""

    operation_base_url: str = field(
        default_factory=lambda: _normalize_base_url(
            _env_str("KITI_OPERATION_BASE_URL", "https://operation-manage.test.4dim.ai")
        )
    )
    audit_base_url: str = field(
        default_factory=lambda: _normalize_base_url(
            _env_str("KITI_AUDIT_BASE_URL", "https://audit-manage.test.4dim.ai")
        )
    )

    operation_login_path: str = field(
        default_factory=lambda: _env_str(
            "KITI_OPERATION_LOGIN_PATH", "/#/welcome?disable_sso=true"
        )
    )
    audit_login_path: str = field(
        default_factory=lambda: _env_str("KITI_AUDIT_LOGIN_PATH", "/#/login")
    )

    username: str = field(default_factory=lambda: _env_str("KITI_USERNAME", "hemanning"))
    operation_password: str = field(
        default_factory=lambda: _env_str("KITI_OPERATION_PASSWORD", "123456")
    )
    audit_password: str = field(
        default_factory=lambda: _env_str("KITI_AUDIT_PASSWORD", "hemanning")
    )

    session_cache_dir: Path = field(
        default_factory=lambda: (REPO_ROOT / _env_str("KITI_SESSION_CACHE_DIR", ".cache")).resolve()
    )
    session_cache_ttl_hours: int = field(
        default_factory=lambda: _env_int("KITI_SESSION_CACHE_TTL_HOURS", 12)
    )
    session_reuse_enabled: bool = field(
        default_factory=lambda: _env_bool("KITI_SESSION_REUSE", True)
    )

    def operation_login_url(self) -> str:
        return self.operation_base_url + self.operation_login_path

    def audit_login_url(self) -> str:
        return self.audit_base_url + self.audit_login_path

    def operation_url(self, path: str = "") -> str:
        """拼接运营后台子路径，path 应以 ``/#/`` 开头或为空."""

        return self.operation_base_url + path

    def audit_url(self, path: str = "") -> str:
        """拼接审计后台子路径，path 应以 ``/#/`` 开头或为空."""

        return self.audit_base_url + path

    def credentials(self, kind: str) -> tuple[str, str]:
        """根据 backend 类型返回 ``(username, password)``."""

        kind = kind.lower()
        if kind == "operation":
            return self.username, self.operation_password
        if kind == "audit":
            return self.username, self.audit_password
        raise ValueError(f"未知 backend 类型: {kind!r}，应为 'operation' 或 'audit'")


# 全局单例：业务脚本通过 ``from kiti_common.settings import settings`` 引用
settings: KitiSettings = KitiSettings()


def reload_settings() -> KitiSettings:
    """重新读取环境变量并返回一个新实例（仅供测试使用）.

    返回的实例不会替换模块级 ``settings`` 全局单例；调用方需要自行替换。
    """

    return KitiSettings()


def masked_password(password: Optional[str]) -> str:
    """在日志中安全地展示密码，固定输出 ``*`` 长度，不泄露真实长度."""

    if not password:
        return "<unset>"
    return "*" * 6


__all__ = [
    "KitiSettings",
    "settings",
    "reload_settings",
    "masked_password",
    "REPO_ROOT",
]
