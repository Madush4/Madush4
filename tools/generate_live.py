"""Images that change with GitHub activity, in both GitHub themes:

    GITHUB_TOKEN=... python tools/generate_live.py --user Madush4 --out dist

writes breakout-{dark,light}.svg (the contribution map) and activity-{dark,light}.svg (numbers and languages).
Standard library only.
"""
import argparse, datetime as dt, html, json, os, sys, urllib.request

import generate_breakout as breakout
from theme import MONO, SANS, REDUCE, THEMES, page_rain

HIDE = {"HTML", "CSS"}                 # languages left out of the bar
QUERY = """query($login:String!){user(login:$login){
pullRequests{totalCount} issues{totalCount}
repositories(first:100,ownerAffiliations:OWNER,isFork:false){nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
contributionsCollection{totalCommitContributions contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}"""


def call(url, token, body=None):
    req = urllib.request.Request(url, data=body and json.dumps(body).encode(), headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "Content-Type": "application/json", "User-Agent": "profile-images"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(login, token):
    res = call("https://api.github.com/graphql", token, {"query": QUERY, "variables": {"login": login}})
    user = (res.get("data") or {}).get("user")
    if not user:
        sys.exit(f"GitHub API error: {res.get('errors') or 'user not found'}")
    try:                               # all-time commits; the year's count is the fallback
        user["commits"] = call(f"https://api.github.com/search/commits?per_page=1&q=author:{login}", token)["total_count"]
    except Exception as e:
        print("commit search unavailable, using the last year:", e)
        user["commits"] = user["contributionsCollection"]["totalCommitContributions"]
    return user


def streaks(cal):
    days = [d["contributionLevel"] != "NONE" for w in cal["weeks"] for d in w["contributionDays"]]
    longest = run = 0
    for d in days:
        run = run + 1 if d else 0
        longest = max(longest, run)
    if days and not days[-1]:          # today can still be empty without ending the streak
        days.pop()
    current = 0
    while days and days.pop():
        current += 1
    return current, longest


def languages(user, top=6):
    size, colour = {}, {}
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            if n not in HIDE:
                size[n] = size.get(n, 0) + e["size"]
                colour[n] = e["node"]["color"] or "#8B949E"
    total = sum(size.values())
    return [(n, 100 * s / total, colour[n]) for n, s in sorted(size.items(), key=lambda x: -x[1])[:top]] if total else []


def activity(T, user):
    W, H = 1200, 312
    cal = user["contributionsCollection"]["contributionCalendar"]
    current, longest = streaks(cal)
    tiles = [("CONTRIBUTIONS", cal["totalContributions"], "last year"), ("COMMITS", user["commits"], "all time"),
             ("PULL REQUESTS", user["pullRequests"]["totalCount"], "all time"), ("ISSUES", user["issues"]["totalCount"], "all time"),
             ("STREAK", current, "days, current"), ("BEST STREAK", longest, "days, last year")]
    rd, rc, rb = page_rain(T, W, H, "activity")
    card = lambda x, y, w, h: (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="16" fill="{T["bg"]}" '
                               f'fill-opacity="{T["card_op"]}" stroke="{T["border"]}" stroke-width="1.5"/>')
    out, gap = "", 14
    tw = (1180 - gap * 5) / 6
    for i, (label, n, note) in enumerate(tiles):
        x = 10 + i * (tw + gap)
        out += (card(x, 8, tw, 134)
                + f'<text x="{x + 20:.1f}" y="40" font-family="{MONO}" font-size="13" letter-spacing="1.2" fill="{T["green"]}">{label}</text>'
                f'<text x="{x + 19:.1f}" y="88" font-family="{SANS}" font-size="40" font-weight="800" letter-spacing="-1" fill="{T["ink"]}">{n:,}</text>'
                f'<text x="{x + 20:.1f}" y="118" font-family="{SANS}" font-size="15" fill="{T["muted"]}">{note}</text>')
    langs = languages(user)
    out += card(10, 156, 1180, 146) + (f'<text x="34" y="194" font-family="{MONO}" font-size="13" letter-spacing="1.2" fill="{T["green"]}">MOST USED LANGUAGES</text>')
    x, bar = 34.0, ""
    whole = sum(p for _, p, _ in langs) or 1
    for n, p, c in langs:
        w = 1132 * p / whole
        bar += f'<rect x="{x:.1f}" y="212" width="{w:.1f}" height="12" fill="{c}"/>'
        x += w
    out += f'<g clip-path="url(#bar)">{bar}</g>'
    x = 34
    for n, p, c in langs:
        t = f"{n} {p:.1f}%"
        out += (f'<circle cx="{x + 6}" cy="262" r="6" fill="{c}"/><text x="{x + 20}" y="267.5" font-family="{SANS}" font-size="16" fill="{T["body"]}">'
                f'{html.escape(n)} <tspan fill="{T["muted"]}">{p:.1f}%</tspan></text>')
        x += round(len(t) * 8.6) + 48
    label = ", ".join(f"{n} {l.lower()} ({note})" for l, n, note in tiles) + ". Languages: " + ", ".join(f"{n} {p:.1f}%" for n, p, _ in langs)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label, quote=True)}">
<defs>{rd}<clipPath id="bar"><rect x="34" y="212" width="1132" height="12" rx="6"/></clipPath></defs>
<style>{rc}{REDUCE}</style>
{rb}
{out}
</svg>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER"))
    ap.add_argument("--out", default="dist")
    ap.add_argument("--data", help="read a saved user JSON instead of calling the API")
    a = ap.parse_args()
    if a.data:
        user = json.load(open(a.data, encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not (a.user and token):
            sys.exit("Set --user and GITHUB_TOKEN, or pass --data")
        user = fetch(a.user, token)
    os.makedirs(a.out, exist_ok=True)
    cal = breakout.parse(user["contributionsCollection"]["contributionCalendar"])
    seed = dt.date.today().isoformat()
    for mode, T in THEMES.items():
        game, info = breakout.render(T, a.user, *cal, seed=seed)
        for name, svg in (("breakout", game), ("activity", activity(T, user))):
            path = os.path.join(a.out, f"{name}-{mode}.svg")
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
            print(path, f"{len(svg) / 1024:.0f} KB")
    print(info)


if __name__ == "__main__":
    main()
