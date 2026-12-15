# Self-check for update_games.pick: python3 tools/test_update_games.py
import datetime as dt
from update_games import pick

now = dt.datetime(2026, 12, 14, 12, tzinfo=dt.timezone.utc)
ev = lambda i, date, state: {"id": i, "date": date, "shortName": "NO @ TB", "name": "Saints at Bucs",
                              "competitions": [{"status": {"type": {"state": state}}, "broadcasts": [{"names": ["FOX"]}]}]}
got = pick("NFL", [ev("1", "2026-12-20T18:00Z", "pre"),   # in window
                   ev("2", "2026-12-13T18:00Z", "post"),  # finished
                   ev("3", "2027-01-20T18:00Z", "pre"),   # too far ahead
                   ev("4", "2026-12-14T11:00Z", "in")], now, 7)  # on now
assert [g["id"] for g in got] == ["1", "4"], got
assert got[0]["league"] == "NFL" and "tv" not in got[0]
print("ok")
