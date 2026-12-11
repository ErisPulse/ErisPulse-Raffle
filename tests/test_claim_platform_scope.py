"""兑奖匹配按平台作用域（离线）：跨平台同 ID 不串活动，旧中奖数据仍可兑奖。

以假存储替代 sdk.storage，不读取用户 config、不发起网络请求。
"""

import types

from Raffle.Core import Main


class _FakeStorage:
    def __init__(self, items=None):
        self.items = dict(items or {})

    def get(self, key, default=None):
        return self.items.get(key, default)

    def set(self, key, value):
        self.items[key] = value

    def delete(self, key):
        self.items.pop(key, None)

    def keys(self):
        return list(self.items.keys())


def _activity(activity_id, platform, winners):
    return {
        "id": activity_id,
        "name": activity_id,
        "status": "drawn",
        "allowed_groups": [{"platform": platform, "group_id": "g1"}],
        "draw_result": {"winners": winners, "drawn_at": 0, "total_participants": len(winners)},
    }


def _main(storage):
    main = object.__new__(Main)
    main.sdk = types.SimpleNamespace(storage=storage)
    return main


def test_winner_lookup_scoped_by_platform():
    storage = _FakeStorage(
        {
            "raffle:activities:list": ["a_qq", "a_tg"],
            "raffle:activity:a_qq": _activity(
                "a_qq", "qq", [{"user_id": "123", "user_name": "u", "platform": "qq"}]
            ),
            "raffle:activity:a_tg": _activity(
                "a_tg",
                "telegram",
                [{"user_id": "123", "user_name": "u", "platform": "telegram"}],
            ),
        }
    )
    main = _main(storage)
    assert [a["id"] for a in main._find_winner_activities("123", "qq")] == ["a_qq"]
    assert [a["id"] for a in main._find_winner_activities("123", "telegram")] == ["a_tg"]
    assert main._find_winner_activities("123", "discord") == []
    assert {a["id"] for a in main._find_winner_activities("123")} == {"a_qq", "a_tg"}


def test_legacy_winner_without_platform_still_claimable():
    legacy = {
        "id": "old",
        "name": "old",
        "status": "drawn",
        "allowed_groups": [{"platform": "qq", "group_id": "g1"}],
        "draw_result": {"winners": [{"user_id": "888", "user_name": "u"}]},
    }
    storage = _FakeStorage(
        {"raffle:activities:list": ["old"], "raffle:activity:old": legacy}
    )
    main = _main(storage)
    assert [a["id"] for a in main._find_winner_activities("888", "discord")] == ["old"]
