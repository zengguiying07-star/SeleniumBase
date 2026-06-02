"""Kiti 后台自动化测试共用工具包.

包含：

- ``settings``: 集中环境变量 / URL / 凭据，统一从 ``.env`` 或 ``os.environ`` 读取
- ``session_cache``: cookie 会话持久化，绕开 OCR 验证码重复触发
- ``auth``: 登录 helper，封装「先尝试 cookie 复用，失败再走 UI 登录」流程

设计原则：

1. **轻依赖**：仅依赖标准库 + ``python-dotenv``（可选），无 pydantic / requests 等新依赖
2. **向后兼容**：所有原 ``os.getenv("KITI_xxx", default)`` 行为保留；本模块只是把它们集中
3. **可降级**：未配置 ``.env`` 时退化为原 hardcode 默认值
"""

from kiti_common.settings import settings

__all__ = ["settings"]
