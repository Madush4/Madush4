"""One place for the look of the profile: GitHub's own colours, plus the matrix rain behind everything."""
import random

MONO = "'JetBrains Mono', 'SF Mono', Consolas, 'Liberation Mono', 'Courier New', monospace"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Inter, Arial, sans-serif"

THEMES = {
    "dark": dict(
        bg="#0D1117", card_op=".38", panel="#161B22", border="#30363D", line="#21262D",
        ink="#E6EDF3", body="#C9D1D9", muted="#8B949E", green="#3FB950", deep="#7EE787",
        mint="#12261E", mint2="#161B22", track="#21262D", chip="#30363D", solid="#196C2E", fill="#238636", on="#FFFFFF",
        term="#010409", term_accent="#3FB950", term_dim="#30363D", term_ink="#E6EDF3", glow="#238636", glow_op=.20,
        levels=["#161B22", "#196C2E", "#2EA043", "#56D364", "#AFF5B4"], ball="#E3B341", flash="#F2CC60", paddle="#3FB950",
        rain="#3FB950", rain_base=.065, rain_lit=.27),
    "light": dict(
        bg="#FFFFFF", card_op=".5", panel="#F6F8FA", border="#D0D7DE", line="#E6EAEF",
        ink="#1F2328", body="#424A53", muted="#59636E", green="#1A7F37", deep="#116329",
        mint="#DAFBE1", mint2="#F6F8FA", track="#E6EAEF", chip="#D0D7DE", solid="#4AC26B", fill="#1F883D", on="#FFFFFF",
        term="#0D1117", term_accent="#3FB950", term_dim="#30363D", term_ink="#E6EDF3", glow="#4AC26B", glow_op=.16,
        levels=["#EBEDF0", "#8FDCA0", "#40C463", "#30A14E", "#216E39"], ball="#BF8700", flash="#EAC54F", paddle="#1F883D",
        rain="#1A7F37", rain_base=.08, rain_lit=.26),
}

PITCH = 24                             # digit spacing: image sizes are multiples of it, so the pattern runs on from image to image
TICK = .18                             # seconds per step, shared by all columns to keep repaints rare
DROP = 8                               # rows lit by one falling streak
STREAKS = .5                           # share of columns that have one (fewer = calmer and lighter to draw)


def lattice(xs, ys, seed, skip, only):
    """Rows of digits. Every point always gets the same digit; `only` picks the columns to draw."""
    rnd, out = random.Random(f"digits-{seed}"), ""
    for y in ys:
        row = [(x, d) for x, d in [(x, rnd.choice("01")) for x in xs] if x in only and not skip(x, y)]
        if row:
            out += f'<text x="{" ".join(f"{x:.0f}" for x, _ in row)}" y="{y + 4.6:.1f}">{"".join(d for _, d in row)}</text>'
    return out


def rain(T, xs, ys, seed, skip=lambda x, y: False, name="rain"):
    """Faint 0s and 1s at every lattice point (xs, ys = centres), with brighter streaks falling through them."""
    rnd = random.Random(f"drops-{seed}")
    px, py = xs[1] - xs[0], ys[1] - ys[0]
    top, steps = ys[0] - py / 2, len(ys) + DROP + 2
    lit = set(rnd.sample(xs, max(1, round(len(xs) * STREAKS))))
    drops = ""
    for x in sorted(lit):
        k = rnd.choice((1, 2, 2, 3))
        drops += (f'<rect class="{name}" style="animation-duration:{steps * TICK * k:.2f}s;animation-delay:-{rnd.randrange(steps * k) * TICK:.2f}s" '
                  f'x="{x - px / 2:.1f}" y="{top - DROP * py:.1f}" width="{px:.1f}" height="{DROP * py:.1f}" fill="url(#{name}-g)"/>')
    h = f"{(DROP - 1) / DROP:.3f}"
    defs = (f'<linearGradient id="{name}-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="{h}" stop-color="#fff" stop-opacity=".6"/><stop offset="{h}" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<mask id="{name}-m" maskUnits="userSpaceOnUse" x="{xs[0] - px:.0f}" y="{top:.0f}" width="{px * (len(xs) + 1):.0f}" height="{py * len(ys):.0f}">{drops}</mask>')
    css = (f"@keyframes {name}{{to{{transform:translateY({steps * py:.1f}px)}}}}"
           f".{name}{{animation:{name} 8s steps({steps}) infinite}}")
    body = (f'<g font-family="{MONO}" font-size="13" text-anchor="middle" fill="{T["rain"]}">'
            f'<g fill-opacity="{T["rain_base"]}">{lattice(xs, ys, seed, skip, set(xs))}</g>'
            f'<g fill-opacity="{T["rain_lit"]}" mask="url(#{name}-m)">{lattice(xs, ys, seed, skip, lit)}</g></g>')
    return defs, css, body


def page_rain(T, w, h, seed, skip=lambda x, y: False):
    centres = lambda n: [PITCH / 2 + i * PITCH for i in range(n // PITCH)]
    return rain(T, centres(w), centres(h), seed, skip)


REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
