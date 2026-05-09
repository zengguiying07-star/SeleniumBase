# Kiti 运营后台示例

原 `examples/kiti_login_test.py` 已拆分为下列脚本（功能不重复保留）。

| 脚本 | 说明 |
|------|------|
| `login_flow.py` | 仅登录 |
| `issue_gold.py` | 单笔发放 · 金币 |
| `issue_points.py` | 单笔发放 · 积分 |
| `issue_merchant_gold.py` | 单笔发放 · 币商金币 |
| `issue_svip_points.py` | 单笔发放 · SVIP 积分 |
| `issue_game_coin.py` | 单笔发放 · 游戏币 |

运行示例：

```bash
python -m pytest examples/Kiti_Operation_backend/login_flow.py --headed -s
python -m pytest examples/Kiti_Operation_backend/issue_gold.py --headed -s
```
