"""Render the اوس جنا logo: two letter-tile friends, ا (Aws) and ج (Jana), holding hands.
Draws every icon size, the Android launcher layers and the splash screens, plus www/logo.svg.
Needs: pip install playwright && playwright install chromium   (fonts are taken from www/fonts)
Usage: python3 tools/render_logo.py"""
import asyncio, base64, glob, os
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "www", "fonts")
FF = "".join(f"@font-face{{font-family:R;font-weight:{w};src:url(data:font/woff2;base64,"
             f"{base64.b64encode(open(f'{FD}/rubik-arabic-{w}-normal.woff2','rb').read()).decode()})}}" for w in (700, 900)) + "".join(f"@font-face{{font-family:R;font-weight:{w};src:url(data:font/woff2;base64,"
             f"{base64.b64encode(open(f'{FD}/rubik-latin-{w}-normal.woff2','rb').read()).decode()})}}" for w in (700, 900))

def spark(x, y, s, c="#fff3c4"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M10 0C11 7 13 9 20 10C13 11 11 13 10 20C9 13 7 11 0 10C7 9 9 7 10 0Z" fill="{c}"/>'

def buddy(x, y, rot, fill, edge, ink, letter, look):
    cx = x + 90
    return f'''<g transform="rotate({rot} {cx} {y+90})">
<ellipse cx="{cx-36}" cy="{y+196}" rx="26" ry="12" fill="{edge}"/><ellipse cx="{cx+36}" cy="{y+196}" rx="26" ry="12" fill="{edge}"/>
<rect x="{x}" y="{y+12}" width="180" height="180" rx="44" fill="{edge}"/><rect x="{x}" y="{y}" width="180" height="180" rx="44" fill="{fill}"/>
<rect x="{x+16}" y="{y+10}" width="148" height="34" rx="17" fill="#fff" opacity=".35"/>
<circle cx="{cx-34}" cy="{y+66}" r="17" fill="#fff"/><circle cx="{cx+34}" cy="{y+66}" r="17" fill="#fff"/>
<circle cx="{cx-34+look}" cy="{y+68}" r="10" fill="#1d2326"/><circle cx="{cx+34+look}" cy="{y+68}" r="10" fill="#1d2326"/>
<circle cx="{cx-30+look}" cy="{y+63}" r="3.5" fill="#fff"/><circle cx="{cx+38+look}" cy="{y+63}" r="3.5" fill="#fff"/>
<ellipse cx="{cx-60}" cy="{y+92}" rx="13" ry="8" fill="#ff6f6f" opacity=".45"/><ellipse cx="{cx+60}" cy="{y+92}" rx="13" ry="8" fill="#ff6f6f" opacity=".45"/>
<path d="M{cx-14} {y+88} Q{cx} {y+104} {cx+14} {y+88}" stroke="#1d2326" stroke-width="5" fill="none" stroke-linecap="round"/>
<text x="{cx}" y="{y+164}" text-anchor="middle" font-family="R,Rubik,sans-serif" font-weight="900" font-size="66" fill="{ink}">{letter}</text></g>'''

BG_DEFS = ('<radialGradient id="g" cx="35%" cy="25%" r="80%"><stop offset="0" stop-color="#2cc0b8"/>'
           '<stop offset=".55" stop-color="#139290"/><stop offset="1" stop-color="#0b5d5e"/></radialGradient>')
def bg_layer():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".9"/>' for x, y, r, c in
                   [(140, 110, 7, "#ffe27a"), (380, 128, 6, "#ff9a8b"), (70, 270, 5, "#9fd3ff"), (470, 250, 6, "#ffe27a"), (250, 70, 5, "#8fe3c8")])
    return f'<rect width="512" height="512" fill="url(#g)"/>{dots}{spark(56,56,2.4)}{spark(420,66,1.6)}{spark(446,384,1.2)}{spark(36,384,1.1)}'
def fg_layer():
    return (f'<ellipse cx="256" cy="430" rx="190" ry="22" fill="#000" opacity=".16"/>'
            + buddy(52, 196, -8, "#8fe3c8", "#4fae93", "#0b4a45", "ج", 6)
            + buddy(280, 186, 7, "#ffb37a", "#d9804a", "#5a2500", "ا", -6)
            # arms holding hands, in each friend's colour
            + '<path d="M226 300 Q246 318 256 322" stroke="#4fae93" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + '<path d="M290 296 Q270 316 258 322" stroke="#d9804a" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + '<circle cx="257" cy="322" r="13" fill="#ffd9b8"/>'
            + '<path d="M256 170 c-7-14 -26-12 -26 3 c0 14 26 26 26 26 s26-12 26-26 c0-15-19-17-26-3z" fill="#ff5f7e"/>')

def svg(bg=True, fg=True, scale=1.0):
    t = f'translate({256-256*scale} {256-256*scale}) scale({scale})'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>{BG_DEFS}</defs>'
            f'{bg_layer() if bg else ""}<g transform="{t}">{fg_layer() if fg else ""}</g></svg>')

def page(content, w, h):
    return f'<html><style>{FF}*{{margin:0}}html,body{{background:transparent}}svg{{display:block;width:{w}px;height:{h}px}}</style><body>{content}</body></html>'

def splash(w, h, icon_b64):
    s = min(w, h) * 0.32
    return (f'<html><style>{FF}*{{margin:0}}body{{width:{w}px;height:{h}px;background:#f0eee9;display:grid;place-content:center;'
            f'justify-items:center;font-family:R;direction:rtl}}img{{width:{s}px;height:{s}px;border-radius:{s*.22}px;'
            f'box-shadow:0 {s*.06}px {s*.16}px rgba(13,88,89,.25)}}b{{font-size:{s*.3}px;font-weight:900;color:#0d5859;margin-top:{s*.12}px}}'
            f'span{{font-size:{s*.13}px;font-weight:700;color:#e8743b}}</style><body><img src="data:image/png;base64,{icon_b64}">'
            f'<b>Aws Jana</b><span>Palavras Cruzadas</span></body></html>')

def mask(path, shape):
    im = Image.open(path).convert("RGBA"); s = im.size[0]
    m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
    (d.ellipse([0, 0, s - 1, s - 1], fill=255) if shape == "circle" else d.rounded_rectangle([0, 0, s - 1, s - 1], radius=s * .2, fill=255))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(im, (0, 0), m); out.save(path)

async def shot(pg, html, w, h, path, transparent=False):
    await pg.set_viewport_size({"width": w, "height": h}); await pg.set_content(html)
    await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(60)
    await pg.screenshot(path=path, omit_background=transparent)

async def main():
    open(os.path.join(ROOT, "www", "logo.svg"), "w", encoding="utf-8").write(svg().replace("R,Rubik", "Rubik"))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        icons = os.path.join(ROOT, "www", "icons")
        for s in (192, 512, 1024):
            await shot(pg, page(svg(), s, s), s, s, f"{icons}/icon-{s}.png")
        await shot(pg, page(svg(scale=.8), 512, 512), 512, 512, f"{icons}/icon-maskable-512.png")
        res = os.path.join(ROOT, "android", "app", "src", "main", "res")
        if os.path.isdir(res):
            for k, m in {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}.items():
                s = int(48 * m)
                await shot(pg, page(svg(scale=.96), s, s), s, s, f"{res}/mipmap-{k}/ic_launcher.png"); mask(f"{res}/mipmap-{k}/ic_launcher.png", "rounded")
                await shot(pg, page(svg(scale=.84), s, s), s, s, f"{res}/mipmap-{k}/ic_launcher_round.png"); mask(f"{res}/mipmap-{k}/ic_launcher_round.png", "circle")
                f = int(108 * m)   # adaptive icon: 108dp canvas, characters inside the 66dp safe zone
                await shot(pg, page(svg(bg=False, scale=.64), f, f), f, f, f"{res}/mipmap-{k}/ic_launcher_foreground.png", transparent=True)
                await shot(pg, page(svg(fg=False), f, f), f, f, f"{res}/mipmap-{k}/ic_launcher_background.png")
            for xml in ("ic_launcher.xml", "ic_launcher_round.xml"):
                open(f"{res}/mipmap-anydpi-v26/{xml}", "w").write(
                    '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                    '    <background android:drawable="@mipmap/ic_launcher_background"/>\n'
                    '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n')
            ib = base64.b64encode(open(f"{icons}/icon-512.png", "rb").read()).decode()
            for path in glob.glob(f"{res}/drawable*/splash.png"):
                w, h = Image.open(path).size
                await shot(pg, splash(w, h, ib), w, h, path)
        await b.close()
    print("logo rendered")

if __name__ == "__main__":
    asyncio.run(main())
