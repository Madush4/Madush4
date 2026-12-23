"""Breakout played on a GitHub contribution calendar, as one self-contained animated SVG.

    GITHUB_TOKEN=... python tools/generate_breakout.py --user Madush4 --out dist/breakout.svg

Standard library only. Active days are the bricks. A brick that is hit grows back
after REGROW seconds, so the map never empties and stays readable at any moment.
Behind the bricks, matrix-style 0s and 1s rain through the empty days.
The game is simulated here once; the SVG only replays it with CSS keyframes.
"""
import argparse, datetime as dt, html, json, math, os, random, sys, urllib.request

MONO = "'JetBrains Mono', 'SF Mono', Consolas, 'Liberation Mono', 'Courier New', monospace"

# ───────────── look ─────────────
C = dict(card="#0B1F15", border="#1D4A31", ink="#FFFFFF", muted="#9DBBA9", green="#4ADE80",
         ball="#FBBF24", flash="#FDE68A", paddle="#22C55E")
LEVELS = ["#173523", "#1F9A4C", "#34D06F", "#86EFAC", "#E3FCEB"]      # none → busiest day

W, H = 1200, 384
LEFT, RIGHT = 42, 1158                 # the walls of the court
GRID_TOP = 106
TOP_WALL = GRID_TOP - 4
PADDLE_Y, PADDLE_W, PADDLE_H = 308, 112, 10
BALL_R = 7

# ───────────── matrix rain ─────────────
RAIN = "#4ADE80"
RAIN_OPACITY = 0.62                    # brightest digit; lower it for a quieter background
DROP = 9                               # length of a falling streak in rows

# ───────────── game ─────────────
SPEED = 400.0                          # px per second
PLAY = 34.0                            # seconds before the ball is caught
REGROW = 2.2                           # seconds until a brick is back
RESET = 2.8                            # paddle carries the ball back to the centre
TRIES = 60                             # games simulated, the best one is drawn

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}"""
LEVEL = dict(NONE=0, FIRST_QUARTILE=1, SECOND_QUARTILE=2, THIRD_QUARTILE=3, FOURTH_QUARTILE=4)


def fetch(user, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": user}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "breakout-svg"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if res.get("errors") or not (res.get("data") or {}).get("user"):
        sys.exit(f"GitHub API error: {res.get('errors') or 'user not found'}")
    return res["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def parse(cal):
    """→ days {(col, row): level}, months [(col, 'Jan')], total contributions"""
    days, months, last = {}, [], None
    for c, week in enumerate(cal["weeks"]):
        for d in week["contributionDays"]:
            days[c, d["weekday"]] = LEVEL[d["contributionLevel"]]
        first = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last:
            months.append((c, first.strftime("%b")))
            last = first.month
    # A label needs room: drop one that is squeezed by the next, or that hangs over the edge.
    n = len(cal["weeks"])
    months = [m for i, m in enumerate(months) if (months[i + 1][0] if i + 1 < len(months) else n) - m[0] >= 2]
    return days, months, cal["totalContributions"], n


def play(bricks, cell, seed):
    """One game. bricks: {key: (x, y)} top-left corners. Returns ball path, paddle stops, hits, end time."""
    rnd = random.Random(seed)
    step = 1 / 240
    x, y = W / 2, PADDLE_Y - BALL_R
    a = rnd.uniform(-0.9, 0.9)
    vx, vy = SPEED * math.sin(a), -SPEED * math.cos(a)
    path, paddle, hits, down = [(0.0, x, y)], [(0.0, W / 2)], [], {}
    t = 0.0
    while True:
        t += step
        x += vx * step
        y += vy * step
        turned = False
        if x < LEFT + BALL_R and vx < 0 or x > RIGHT - BALL_R and vx > 0:
            vx, turned = -vx, True
        if y < TOP_WALL + BALL_R and vy < 0:
            vy, turned = -vy, True
        if y >= PADDLE_Y - BALL_R and vy > 0:
            y = PADDLE_Y - BALL_R
            off = rnd.uniform(-0.8, 0.8)
            px = min(max(x - off * PADDLE_W / 2, LEFT + PADDLE_W / 2), RIGHT - PADDLE_W / 2)
            paddle.append((t, px))
            path.append((t, x, y))
            if t >= PLAY:
                return path, paddle, hits, t, x - px
            a = rnd.uniform(0.15, 1.0) * (1 if (x - px) >= 0 else -1)
            vx, vy = SPEED * math.sin(a), -SPEED * math.cos(a)
            continue
        if y < GRID_TOP + 7 * cell[0] + BALL_R:
            for k, (bx, by) in bricks.items():
                if abs(bx + cell[1] / 2 - x) > cell[0] or abs(by + cell[1] / 2 - y) > cell[0]:
                    continue
                if t - down.get(k, -99) < REGROW + 0.3:
                    continue
                nx, ny = min(max(x, bx), bx + cell[1]), min(max(y, by), by + cell[1])
                dx, dy = x - nx, y - ny
                if dx * dx + dy * dy > BALL_R * BALL_R:
                    continue
                if abs(dx) > abs(dy):
                    vx = math.copysign(vx, dx)
                else:
                    vy = math.copysign(vy, dy if dy else -vy)
                down[k] = t
                hits.append((t, k))
                turned = True
                break
        if turned:
            path.append((t, x, y))


def best_game(bricks, cell, seed):
    def score(g):
        hits = g[2]
        return len({k for _, k in hits}) + 0.4 * len(hits) + 0.6 * len({k[0] for _, k in hits})
    return max((play(bricks, cell, f"{seed}-{i}") for i in range(TRIES if bricks else 1)), key=score)


def pct(t, total):
    return f"{100 * t / total:.2f}".rstrip("0").rstrip(".") + "%"


def rain(gx, pitch, size, cols, busy, seed):
    """Fixed 0/1 digits, one per map square, lit up by streaks of light falling down each column.

    The digits sit on the same lattice as the calendar, so they only ever show inside empty
    squares and in the free space around the map. busy: text boxes (x0, y0, x1, y1) to leave clear.
    """
    rnd = random.Random(f"rain-{seed}")
    first, last = -math.floor((GRID_TOP - 20) / pitch), math.floor((H - 26 - GRID_TOP) / pitch)
    rows = ""
    for r in range(first, last + 1):
        y = GRID_TOP + r * pitch
        xs = []
        for c in range(cols):
            x = gx + c * pitch
            if not any(x < x1 and x + size > x0 and y < y1 and y + size > y0 for x0, y0, x1, y1 in busy):
                xs.append(f"{x + size / 2:.0f}")
        if xs:
            digits = "".join(rnd.choice("01") for _ in xs)
            rows += f'<text x="{" ".join(xs)}" y="{y + size / 2 + 4.6:.1f}">{digits}</text>'
    # a streak moves one whole row per step, so no digit is ever cut in half
    top, steps, drops = GRID_TOP + first * pitch - 2, last - first + 1 + DROP, ""
    for c in range(cols):
        dur = rnd.uniform(3.6, 8.5)
        drops += (f'<rect class="r" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s" '
                  f'x="{gx + c * pitch - 2:.1f}" y="{top - DROP * pitch:.1f}" width="{pitch:.1f}" height="{DROP * pitch:.1f}" fill="url(#drop)"/>')
    defs = (f'<linearGradient id="drop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="{(DROP - 1) / DROP:.3f}" stop-color="#fff" stop-opacity=".55"/>'
            f'<stop offset="{(DROP - 1) / DROP:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<mask id="rain" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">{drops}</mask>')
    css = f"@keyframes fall{{to{{transform:translateY({steps * pitch:.1f}px)}}}}.r{{animation:fall 8s steps({steps}) infinite}}"
    body = (f'<g mask="url(#rain)"><g font-family="{MONO}" font-size="13" font-weight="700" text-anchor="middle" '
            f'fill="{RAIN}" fill-opacity="{RAIN_OPACITY}">{rows}</g></g>')
    return defs, css, body


def render(user, days, months, total, cols, seed):
    pitch = min(22.0, (RIGHT - LEFT + 4) / cols)
    size = pitch - 4
    gx = LEFT + (RIGHT - LEFT - (cols * pitch - 4)) / 2
    at = lambda k: (gx + k[0] * pitch, GRID_TOP + k[1] * pitch)
    bricks = {k: at(k) for k, lv in days.items() if lv}
    path, paddle, hits, t_end, hold = best_game(bricks, (pitch, size), seed)
    T = t_end + RESET
    css = []

    # ball: straight lines between bounces, then carried home on the paddle
    x0, y0 = W / 2, PADDLE_Y - BALL_R
    move = lambda x, y=0: f"transform:translate({x:.1f}px,{y:.1f}px)"
    kf = [f"{pct(t, T)}{{{move(x - x0, y - y0)}}}" for t, x, y in path[:-1]]
    t, x, y = path[-1]
    kf.append(f"{pct(t, T)}{{{move(x - x0)};animation-timing-function:ease-in-out}}")
    kf.append(f"{pct(T - .5, T)},100%{{{move(0)}}}")
    css.append("@keyframes ball{" + "".join(kf) + "}")
    kf = [f"{pct(t, T)}{{{move(px - W / 2)}}}" for t, px in paddle]
    # the ball rests off-centre when it is caught, and slides to the middle on the way back
    css.append("@keyframes pad{" + "".join(kf) + f"{pct(T - .5, T)},100%{{{move(0)}}}}}")

    # bricks
    per = {}
    for t, k in hits:
        per.setdefault(k, []).append(t)
    empty, cells = [], []
    for (c, r), lv in sorted(days.items()):
        bx, by = at((c, r))
        base = f'x="{bx:.1f}" y="{by:.1f}" width="{size:.1f}" height="{size:.1f}" rx="4"'
        empty.append(f'<rect {base} fill="{LEVELS[0]}"/>')
        if not lv:
            continue
        name = ""
        if (c, r) in per:
            name = f"b{c}_{r}"
            on, off = "transform:scale(1);opacity:1", "transform:scale(.2);opacity:0"
            k = [f"0%{{{on}}}"]
            for t in per[c, r]:
                k += [f"{pct(t, T)}{{{on};fill:{LEVELS[lv]}}}", f"{pct(t + .03, T)}{{{on};fill:{C['flash']}}}",
                      f"{pct(t + .22, T)}{{{off};fill:{C['flash']}}}", f"{pct(t + REGROW - .35, T)}{{{off};fill:{LEVELS[lv]}}}",
                      f"{pct(t + REGROW, T)}{{{on};fill:{LEVELS[lv]}}}"]
            css.append(f"@keyframes {name}{{{''.join(k)}100%{{{on}}}}}")
            css.append(f".{name}{{animation-name:{name}}}")
        cells.append(f'<rect class="{("b " + name).strip()}" {base} fill="{LEVELS[lv]}"/>')

    # score: one rolling strip per digit
    digits, dw = "", 13
    for place in range(3):
        steps, prev = ["0%{transform:translateY(0)}"], 0
        for i, (t, _) in enumerate(hits, 1):
            d = i // 10 ** place % 10
            if d != prev:
                steps.append(f"{pct(t, T)}{{transform:translateY({-24 * d}px)}}")
                prev = d
        css.append(f"@keyframes d{place}{{{''.join(steps)}{pct(T - .5, T)},100%{{transform:translateY(0)}}}}")
        dx = RIGHT - dw / 2 - place * dw
        strip = "".join(f'<text x="{dx:.1f}" y="{58 + 24 * n}">{n}</text>' for n in range(10))
        digits += f'<g class="d" style="animation-name:d{place}">{strip}</g>'

    active = len(bricks)
    busy = [(LEFT - 6, 36, 300, 72), (RIGHT - 130, 36, RIGHT, 72),                          # header
            (LEFT - 6, 326, 540, 356), (RIGHT - 210, 326, RIGHT, 356)]                      # footer
    busy += [(gx + c * pitch - 4, GRID_TOP - 30, gx + c * pitch + 32, GRID_TOP - 6) for c, _ in months]
    rain_defs, rain_css, rain_body = rain(gx, pitch, size, cols, busy, seed)
    label = f"Breakout on {user}'s contribution map: {active} active days, {total} contributions in the last year"
    month_row = "".join(f'<text x="{gx + c * pitch:.1f}" y="{GRID_TOP - 14}">{m}</text>' for c, m in months)
    lx = RIGHT - 5 * 21 - 42
    legend = "".join(f'<rect x="{lx + i * 21}" y="332" width="16" height="16" rx="4" fill="{col}"/>' for i, col in enumerate(LEVELS))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label, quote=True)}">
<title>{html.escape(label)}</title>
<style>
.b,.d,.ball,.pad{{animation:{T:.2f}s linear infinite}}
.b{{transform-box:fill-box;transform-origin:center}}
.d{{animation-timing-function:step-end}}
.ball{{animation-name:ball}}
.pad{{animation-name:pad;animation-timing-function:ease-in-out}}
{"".join(css)}
{rain_css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><clipPath id="score"><rect x="{RIGHT - 3 * dw - 2}" y="39" width="{3 * dw + 4}" height="24"/></clipPath>{rain_defs}</defs>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="22" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.5"/>
{"".join(empty)}
{rain_body}
<circle cx="48" cy="52" r="6" fill="{C['green']}"/><circle cx="68" cy="52" r="6" fill="#2B4A39"/><circle cx="88" cy="52" r="6" fill="#2B4A39"/>
<g font-family="{MONO}">
<text x="112" y="58" font-size="18" font-weight="600" fill="{C['ink']}"><tspan fill="{C['green']}">$</tspan> play breakout</text>
<text x="{RIGHT - 3 * dw - 12}" y="58" text-anchor="end" font-size="15" letter-spacing="1.5" fill="{C['muted']}">BRICKS</text>
<g clip-path="url(#score)" font-size="20" font-weight="700" text-anchor="middle" fill="{C['ball']}">{digits}</g>
<g font-size="15" fill="{C['muted']}">{month_row}
<text x="{LEFT}" y="346"><tspan fill="{C['ink']}" font-weight="700">{active}</tspan> active days · <tspan fill="{C['ink']}" font-weight="700">{total:,}</tspan> contributions in the last year</text>
<text x="{lx - 10}" y="346" text-anchor="end">Less</text><text x="{lx + 5 * 21 + 5}" y="346">More</text></g>
</g>
{"".join(cells)}
{legend}
<rect class="pad" x="{(W - PADDLE_W) / 2}" y="{PADDLE_Y}" width="{PADDLE_W}" height="{PADDLE_H}" rx="5" fill="{C['paddle']}"/>
<circle class="ball" cx="{x0}" cy="{y0}" r="{BALL_R}" fill="{C['ball']}"/>
</svg>
''', dict(loop=round(T, 1), hits=len(hits), distinct=len(per), active=active,
          most_missing=max((sum(0 <= t - u < REGROW for u, _ in hits) for t, _ in hits), default=0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER"))
    ap.add_argument("--out", default="dist/breakout.svg")
    ap.add_argument("--data", help="read a saved contributionCalendar JSON instead of calling the API")
    a = ap.parse_args()
    if a.data:
        cal = json.load(open(a.data, encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not (a.user and token):
            sys.exit("Set --user and GITHUB_TOKEN, or pass --data")
        cal = fetch(a.user, token)
    svg, info = render(a.user, *parse(cal), seed=dt.date.today().isoformat())
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(a.out, f"{len(svg) / 1024:.0f} KB", info)


if __name__ == "__main__":
    main()
