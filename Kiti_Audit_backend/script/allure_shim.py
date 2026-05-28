"""Allure shim：未安装 ``allure-pytest`` 时降级为 no-op，保证脚本仍可运行。

测试脚本统一通过::

    from allure_shim import allure

来使用 ``@allure.epic/feature/story/severity``、``with allure.step(...)``
以及 ``allure.attach(...)``。当机器上没装 ``allure-pytest`` 时本模块自动
切换到无副作用实现，业务逻辑不受影响。
"""

from contextlib import contextmanager


try:
    import allure as _allure
    from allure_commons.types import AttachmentType as _AttachmentType  # noqa: F401

    allure = _allure
except ImportError:  # pragma: no cover - allure 未装时降级
    class _NoopSeverity:
        BLOCKER = CRITICAL = NORMAL = MINOR = TRIVIAL = None

    class _NoopAttachmentType:
        TEXT = JSON = PNG = URI_LIST = HTML = CSV = None

    def _noop_decorator(*_args, **_kwargs):
        return lambda obj: obj

    @contextmanager
    def _noop_step(_name):
        yield

    def _noop_attach(*_args, **_kwargs):
        return None

    class _NoopAllure:
        severity_level = _NoopSeverity()
        attachment_type = _NoopAttachmentType()

        epic = staticmethod(_noop_decorator)
        feature = staticmethod(_noop_decorator)
        story = staticmethod(_noop_decorator)
        severity = staticmethod(_noop_decorator)
        tag = staticmethod(_noop_decorator)
        label = staticmethod(_noop_decorator)
        link = staticmethod(_noop_decorator)
        issue = staticmethod(_noop_decorator)
        testcase = staticmethod(_noop_decorator)

        step = staticmethod(_noop_step)
        attach = staticmethod(_noop_attach)

    allure = _NoopAllure()


__all__ = ["allure"]
