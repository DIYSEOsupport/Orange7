# Writes data/games.json: upcoming local-team games from the ESPN public feed.
# Leagues and teams come from data/site.json "games". Run by .github/workflows/games.yml.
import datetime as dt
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://site.api.espn.com/apis/site/v2/sports/"


def pick(league, events, now, days):
    """Games not finished, starting before now + days, as small dicts."""
    out = []
    for e in events:
        c = (e.get("competitions") or [{}])[0]
        state = c.get("status", e.get("status", {})).get("type", {}).get("state")
        start = dt.datetime.fromisoformat(e["date"].replace("Z", "+00:00"))
        if state == "post" or start > now + dt.timedelta(days=days) or start < now - dt.timedelta(hours=5):
            continue
        out.append({"id": e["id"], "league": league, "date": e["date"], "short": e.get("shortName", ""),
                    "title": e.get("name", "")})
    return out


def main():
    cfg = json.loads((ROOT / "data/site.json").read_text())["games"]
    now = dt.datetime.now(dt.timezone.utc)
    games, failed = {}, 0
    for lg in cfg["leagues"]:
        if not lg.get("on"):
            continue
        for team in lg["teams"]:
            try:
                with urllib.request.urlopen(f"{API}{lg['path']}/teams/{team}/schedule", timeout=30) as r:
                    events = json.load(r).get("events", [])
            except Exception as err:  # one bad team must not wipe the rest
                print(f"skip {lg['name']} {team}: {err}", file=sys.stderr)
                failed += 1
                continue
            for g in pick(lg["name"], events, now, cfg.get("days", 7)):
                games[g["id"]] = g
    if failed and not games:
        sys.exit("ESPN feed failed for every team; keeping the old games.json")
    out = sorted(games.values(), key=lambda g: g["date"])
    (ROOT / "data/games.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{len(out)} games written, {failed} teams skipped")


if __name__ == "__main__":
    main()
