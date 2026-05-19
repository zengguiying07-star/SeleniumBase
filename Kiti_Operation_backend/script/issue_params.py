"""Helpers for reading required currency issue parameters from --data."""

import json
import re


ID_KEYS = ("id", "user_id", "userid", "target_id", "target_user_id")
AMOUNT_KEYS = ("amount", "change_amount", "changeamount", "balance")


def _normalize_key(key):
    return re.sub(r"[\s-]+", "_", str(key).strip().lower())


def _parse_key_value_data(raw_data):
    text = str(raw_data or "").strip()
    if not text:
        return {}

    if text.startswith("{"):
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            raise ValueError(
                '--data JSON 必须是对象，例如: {"id":"10001","amount":"10"}'
            )
        return {_normalize_key(k): str(v).strip() for k, v in parsed.items()}

    parts = [p.strip() for p in re.split(r"[;,]", text) if p.strip()]
    if len(parts) == 2 and all("=" not in p for p in parts):
        return {"id": parts[0], "amount": parts[1]}

    values = {}
    for part in parts:
        if "=" not in part:
            raise ValueError(
                "--data 格式错误，请使用 id=用户ID,amount=变动数额"
            )
        key, value = part.split("=", 1)
        values[_normalize_key(key)] = value.strip()
    return values


def get_issue_params(raw_data, script_name):
    """Return (target_id, amount) from SeleniumBase --data."""
    values = _parse_key_value_data(raw_data)

    target_id = next((values[k] for k in ID_KEYS if values.get(k)), "")
    amount = next((values[k] for k in AMOUNT_KEYS if values.get(k)), "")

    if target_id and amount:
        return target_id, amount

    example = (
        f'python -m pytest examples/Kiti_Operation_backend/{script_name} '
        '--headed -s --data="id=100019417,amount=1000"'
    )
    missing = []
    if not target_id:
        missing.append("id")
    if not amount:
        missing.append("amount")
    raise ValueError(
        "缺少货币发放运行参数: "
        + ", ".join(missing)
        + "\n请在每次执行命令时填写用户/对象 id 和变动数额。\n示例: "
        + example
    )
