#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMAGES_ROOT = ROOT / "images"
OUTPUT_INDEX = ROOT / "gallery.html"
CAPTIONS_FILE = ROOT / "gallery_captions.json"

SITE_TITLE = "RedRocks"

SERIES = [
    ("inbox",     "新图暂存", "尚未正式归类的新图，先发布，后整理。"),
    ("stillness", "静观", "世界不要求回应"),
    ("walking",   "旅行记录", "按目的地整理行走与记忆。"),
    ("human",     "人间", "世界不是风景，是众生。"),
    ("nature",    "自然", "山水不只是风景，万物各有其意。"),
    ("bw",        "黑白", "从三维世界到二维画面，从色彩缤纷到黑白灰，观察即抽象。"),
]

TRAVEL_SUBSERIES = [
    ("china",       "中国"),
    ("usa",         "美国"),
    ("europe",      "欧洲"),
    ("asia",        "亚洲"),
    ("africa",      "非洲"),
    ("americas",    "南北美洲"),
    ("oceania",     "大洋洲"),
    ("polar",      "极地"),
]

TRAVEL_CITIES = {
    "china": [
        ("tibet", "Tibet", "2001 年西藏行走中的黑白影像。"),
    ],
    "usa": [
        ("new-orleans", "新奥尔良", "密西西比河入海口的音乐、人物与城市记忆。"),
        ("mesa-verde", "Mesa Verde", "高原、岩居与消失在时间深处的古代聚落。"),
    ],
    "americas": [
        ("costa-rica", "哥斯达黎加", "热带雨林、鸟类与雨林深处的生命。"),
    ],
}

IMG_EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp")
COVER_CANDIDATES = ("cover.jpg", "cover.jpeg", "cover.png", "cover.webp", "cover.gif")


def load_captions():
    if not CAPTIONS_FILE.exists():
        return {}
    try:
        data = json.loads(CAPTIONS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def list_images(folder: Path):
    if not folder.exists() or not folder.is_dir():
        return []
    imgs = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXTS]
    imgs.sort(key=lambda p: p.name.lower())
    return imgs


def list_images_recursive(folder: Path):
    if not folder.exists() or not folder.is_dir():
        return []
    imgs = [p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in IMG_EXTS]
    imgs.sort(key=lambda p: p.as_posix().lower())
    return imgs


def collect_root_images():
    if not IMAGES_ROOT.exists() or not IMAGES_ROOT.is_dir():
        return []
    imgs = [p for p in IMAGES_ROOT.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXTS]
    imgs.sort(key=lambda p: p.name.lower())
    return imgs


def pick_cover(folder: str):
    if folder == "inbox":
        imgs = collect_root_images()
        if imgs:
            return f"images/{imgs[0].name}"
        return ""

    series_dir = IMAGES_ROOT / folder
    for name in COVER_CANDIDATES:
        p = series_dir / name
        if p.exists() and p.is_file():
            return f"images/{folder}/{p.name}"

    imgs = list_images(series_dir)
    if imgs:
        return f"images/{folder}/{imgs[0].name}"
    nested = list_images_recursive(series_dir)
    if nested:
        return f"images/{nested[0].relative_to(IMAGES_ROOT).as_posix()}"
    return ""


def base_head(title: str) -> str:
    safe_title = html.escape(title)
    head = """<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>__TITLE__</title>
  <link rel="stylesheet" href="/nav.css">
  <style>
    :root {
      --bg: #171a19;
      --panel: rgba(43, 48, 44, 0.8);
      --panel-strong: rgba(49, 55, 50, 0.9);
      --line: rgba(215, 201, 165, 0.12);
      --line-strong: rgba(215, 201, 165, 0.22);
      --text: #ebe5d8;
      --muted: #b9b1a1;
      --accent: #c7a86b;
      --shadow: 0 24px 70px rgba(0, 0, 0, 0.18);
      --serif: "Iowan Old Style", "Palatino Linotype", "URW Palladio L", "Book Antiqua", "Songti SC", "STSong", serif;
      --sans: "Avenir Next", "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", sans-serif;
    }

    * {
      box-sizing: border-box;
    }

    html, body {
      margin: 0;
      padding: 0;
      min-height: 100%;
    }

    body {
      color: var(--text);
      font-family: var(--sans);
      background:
        linear-gradient(180deg, rgba(23, 26, 25, 0.72), rgba(23, 26, 25, 0.92)),
        radial-gradient(circle at top, rgba(111, 138, 114, 0.12), transparent 28%),
        linear-gradient(180deg, #191d1b 0%, #1c211f 32%, #232826 100%);
      letter-spacing: 0.01em;
      background-attachment: fixed;
    }

    body::before {
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      background-image:
        linear-gradient(rgba(255, 255, 255, 0.014) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.012) 1px, transparent 1px);
      background-size: 100% 34px, 34px 100%;
      mask-image: linear-gradient(180deg, rgba(0, 0, 0, 0.34), transparent 78%);
      opacity: 0.18;
    }

    main {
      width: min(1180px, calc(100% - 32px));
      margin: 0 auto;
      padding: 96px 0 64px;
      box-sizing: border-box;
    }

    h1 {
      margin: 0 0 8px;
      font-family: var(--serif);
      font-size: clamp(28px, 4.8vw, 48px);
      line-height: 1.02;
      letter-spacing: -0.03em;
    }

    .subtle {
      color: var(--muted);
      font-size: 15px;
      line-height: 1.8;
    }

    .hero {
      position: relative;
      display: grid;
      grid-template-columns: minmax(0, 1.24fr) minmax(240px, 0.76fr);
      gap: 18px;
      padding: 18px;
      border: 1px solid var(--line);
      border-radius: 28px;
      background:
        linear-gradient(135deg, rgba(50, 56, 51, 0.92), rgba(31, 35, 33, 0.88)),
        var(--panel);
      box-shadow: var(--shadow);
      overflow: hidden;
    }

    .hero-minimal {
      display: block;
      padding: 18px 20px;
      border: 1px solid var(--line);
      border-radius: 24px;
      background:
        linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0)),
        rgba(40, 45, 42, 0.76);
      box-shadow: var(--shadow);
    }

    .hero-minimal::after {
      display: none;
    }

    .hero::after {
      content: "";
      position: absolute;
      inset: auto -14% -34% 30%;
      height: 320px;
      background: radial-gradient(circle, rgba(199, 168, 107, 0.12), transparent 70%);
      pointer-events: none;
    }

    .hero-copy,
    .hero-panel {
      position: relative;
      z-index: 1;
    }

    .eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: var(--accent);
      font-size: 12px;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      margin-bottom: 14px;
    }

    .eyebrow::before {
      content: "";
      width: 30px;
      height: 1px;
      background: rgba(199, 168, 107, 0.5);
    }

    .hero-title span {
      display: inline;
      color: rgba(185, 177, 161, 0.62);
      font-size: 0.5em;
      font-weight: 400;
      margin-left: 10px;
      letter-spacing: 0;
    }

    .hero-panel {
      display: grid;
      gap: 16px;
      align-content: start;
    }

    .panel-card {
      display: block;
      padding: 14px 16px;
      border-radius: 16px;
      border: 1px solid var(--line);
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.02), rgba(255, 255, 255, 0)),
        var(--panel-strong);
      text-decoration: none;
      color: inherit;
      transition: border-color 0.2s ease, background 0.2s ease, transform 0.2s ease;
    }

    .panel-card:hover {
      transform: translateY(-1px);
      border-color: rgba(217, 202, 162, 0.24);
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.03), rgba(255, 255, 255, 0)),
        rgba(55, 61, 56, 0.92);
    }

    .panel-label {
      color: var(--accent);
      font-size: 11px;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      margin-bottom: 12px;
    }

    .panel-copy {
      margin: 0;
      color: rgba(198, 190, 176, 0.8);
      font-size: 12px;
      line-height: 1.6;
    }

    .panel-quote {
      margin: 0;
      font-family: var(--serif);
      font-size: 18px;
      line-height: 1.28;
      color: rgba(224, 214, 194, 0.76);
    }

    .hero-line {
      margin: 0;
      color: var(--muted);
      font-family: var(--serif);
      font-size: 20px;
      line-height: 1.35;
      font-weight: 400;
      letter-spacing: -0.01em;
    }

    .section {
      margin-top: 28px;
      padding: 28px;
      border-radius: 26px;
      border: 1px solid var(--line);
      background:
        linear-gradient(180deg, rgba(255, 255, 255, 0.03), rgba(255, 255, 255, 0)),
        rgba(40, 45, 42, 0.76);
      box-shadow: var(--shadow);
    }

    .section-head {
      margin-bottom: 22px;
    }

    .section-kicker {
      color: var(--accent);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.22em;
      margin-bottom: 10px;
    }

    .section-title {
      margin: 0;
      font-family: var(--serif);
      font-size: clamp(28px, 3.4vw, 42px);
      line-height: 1.05;
      letter-spacing: -0.025em;
      text-wrap: balance;
    }

    /* ===== Series grid (index) ===== */
    .series-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 18px;
    }

    .series-card {
      background:
        radial-gradient(circle at top right, rgba(199, 168, 107, 0.1), transparent 35%),
        linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0)),
        rgba(255,255,255,0.04);
      border: 1px solid rgba(255,255,255,0.07);
      border-radius: 22px;
      overflow: hidden;
      text-decoration: none;
      color: inherit;
      transition: transform 0.24s ease, border-color 0.24s ease, background 0.24s ease;
    }

    .series-card:hover {
      transform: translateY(-4px);
      border-color: rgba(217, 202, 162, 0.28);
      background:
        radial-gradient(circle at top right, rgba(199, 168, 107, 0.14), transparent 38%),
        linear-gradient(180deg, rgba(255,255,255,0.04), rgba(255,255,255,0)),
        rgba(255,255,255,0.055);
    }

    /* cover frame keeps consistent grid height,
       but image keeps original aspect ratio (no crop) */
    .series-cover {
      width: 100%;
      height: 260px;
      background: #0b0b0b;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .series-cover img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: block;
    }

    .series-meta {
      padding: 18px 18px 20px;
    }

    .series-title {
      font-family: var(--serif);
      font-size: 18px;
      line-height: 1.12;
      margin: 0 0 6px;
      color: #d8d0c1;
    }

    .series-meta .subtle {
      font-size: 13px;
      line-height: 1.7;
    }

    /* ===== Thumbnails (series page) ===== */
    .thumb-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 14px;
      margin-top: 18px;
    }

    .thumb {
      background: rgba(255,255,255,0.04);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 18px;
      overflow: hidden;
      cursor: pointer;
      transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .thumb:hover {
      transform: translateY(-1px);
      border-color: rgba(255,255,255,0.18);
    }

    .thumb-frame {
      width: 100%;
      height: 260px;
      background: #0b0b0b;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .thumb-frame img {
      width: 100%;
      height: 100%;
      object-fit: contain; /* keep aspect ratio */
      display: block;
    }

    .thumb-caption {
      padding: 10px 14px 12px;
      color: #9f998e;
      font-family: var(--serif);
      font-size: 13px;
      line-height: 1.55;
      letter-spacing: 0.02em;
    }

    .backlink {
      margin-top: 18px;
    }

    .backlink a {
      color: var(--muted);
      text-decoration: none;
    }

    .backlink a:hover {
      color: var(--text);
      text-decoration: underline;
    }

    /* ===== Lightbox ===== */
    #lightbox {
      display: none;
      position: fixed;
      z-index: 9999;
      padding-top: 60px;
      left: 0;
      top: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      background-color: rgba(0,0,0,0.92);
      box-sizing: border-box;
    }

    #lightbox #lightbox-img {
      display: block;
      margin: 0 auto;
      max-width: 92vw;
      max-height: 88vh;
      width: auto;
      height: auto;
      object-fit: contain;
    }

    #lightbox-caption {
      position: absolute;
      left: 50%;
      bottom: 18px;
      transform: translateX(-50%);
      width: min(760px, calc(100% - 96px));
      color: rgba(235, 229, 216, 0.72);
      font-family: var(--serif);
      font-size: 14px;
      line-height: 1.5;
      text-align: center;
      letter-spacing: 0.03em;
    }

    #lightbox .close {
      position: absolute;
      top: 20px;
      right: 35px;
      color: white;
      font-size: 40px;
      font-weight: bold;
      cursor: pointer;
    }

    #lightbox .nav-btn {
      position: absolute;
      top: 50%;
      font-size: 60px;
      color: white;
      cursor: pointer;
      user-select: none;
      padding: 10px;
      transform: translateY(-50%);
    }

    #lightbox .prev { left: 20px; }
    #lightbox .next { right: 20px; }

    .footer {
      margin-top: 40px;
      padding-top: 18px;
      border-top: 1px solid rgba(255,255,255,0.08);
      color: var(--muted);
      font-size: 13px;
    }

    @media (max-width: 980px) {
      .hero,
      .series-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 720px) {
      main {
        width: min(100% - 20px, 1180px);
        padding-top: 82px;
        padding-bottom: 42px;
      }

      .hero,
      .section {
        padding: 18px;
        border-radius: 22px;
      }

      .hero-title {
        font-size: clamp(34px, 11vw, 54px);
      }

      .series-cover,
      .thumb-frame {
        height: 220px;
      }
    }
  </style>
</head>"""
    return head.replace("__TITLE__", safe_title)


def page_wrap(title: str, current: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh">
{base_head(title)}
<body>
  <div id="rr-nav-mount" data-current="{html.escape(current)}"></div>
  <main>
    {body_html}
    <div class="footer">© {SITE_TITLE}</div>
  </main>
  <script src="/nav.js" defer></script>
</body>
</html>"""


def build_index() -> str:
    cards = []
    for folder, name, motto in SERIES:
        if folder == "inbox":
            continue
        if folder == "inbox":
            imgs = collect_root_images()
        elif folder == "walking":
            imgs = [
                p
                for slug, _ in TRAVEL_SUBSERIES
                for p in list_images_recursive(IMAGES_ROOT / "walking" / slug)
            ]
        else:
            imgs = list_images(IMAGES_ROOT / folder)
        href = f"gallery-{folder}.html"

        cover_src = pick_cover(folder)
        if cover_src:
            cover_html = f'<div class="series-cover"><img src="{html.escape(cover_src)}" alt="cover"></div>'
        else:
            cover_html = '<div class="series-cover"></div>'

        cards.append(f"""
<a class="series-card" href="{html.escape(href)}">
  {cover_html}
  <div class="series-meta">
    <div class="series-title">{html.escape(name)}</div>
    <div class="subtle">{html.escape(motto)}</div>
    <div class="subtle" style="margin-top:8px;">{len(imgs)} 张</div>
  </div>
</a>
""".strip())

    body = f"""
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">摄影作品<span>观看世界的几种不同方式</span></h1>
  </div>

  <div class="hero-panel">
    <div class="panel-card">
      <p class="panel-copy">静观、旅行记录、人间、自然与黑白，不是分类，而是几种不同的目光。</p>
      <p class="panel-quote" style="margin-top: 10px;">让图像先说话。</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="series-grid">
    {''.join(cards)}
  </div>
</section>
""".strip()

    return page_wrap("摄影作品", "gallery", body)


def build_archive_page() -> str:
    captions = load_captions()
    image_paths = []
    thumbs = []

    for folder, _, _ in SERIES:
        if folder == "inbox":
            continue
        for p in list_images_recursive(IMAGES_ROOT / folder):
            src = f"images/{p.relative_to(IMAGES_ROOT).as_posix()}"
            image_paths.append(src)
            caption = str(captions.get(src, "")).strip()
            caption_html = f'<div class="thumb-caption">{html.escape(caption)}</div>' if caption else ""
            thumbs.append(f"""
<div class="thumb" onclick="openLightbox('{html.escape(src)}')">
  <div class="thumb-frame">
    <img src="{html.escape(src)}" alt="{html.escape(caption)}">
  </div>
  {caption_html}
</div>
""".strip())

    js_array = json.dumps(image_paths, ensure_ascii=False)
    js_captions = json.dumps(captions, ensure_ascii=False)
    body = f"""
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">图库<span>全部摄影作品的集中观看</span></h1>
  </div>

  <div class="hero-panel">
    <a class="panel-card" href="gallery.html">
      <div class="panel-label">Back</div>
      <p class="panel-copy">← 返回摄影系列</p>
    </a>
  </div>
</section>

<section class="section">
  <div class="thumb-grid">
    {''.join(thumbs)}
  </div>
</section>

<div id="lightbox">
  <span class="close" onclick="closeLightbox()">&times;</span>
  <span class="nav-btn prev" onclick="changeImage(-1)">&#10094;</span>
  <img id="lightbox-img" src="">
  <div id="lightbox-caption"></div>
  <span class="nav-btn next" onclick="changeImage(1)">&#10095;</span>
</div>

<script>
  let images = {js_array};
  let captions = {js_captions};
  let currentIndex = 0;

  function showCurrentImage() {{
    const src = images[currentIndex];
    document.getElementById('lightbox-img').src = src;
    document.getElementById('lightbox-caption').textContent = captions[src] || '';
  }}

  function openLightbox(src) {{
    currentIndex = images.indexOf(src);
    document.getElementById('lightbox').style.display = "block";
    showCurrentImage();
    const el = document.documentElement;
    if (el.requestFullscreen) el.requestFullscreen().catch(() => {{}});
  }}

  function closeLightbox() {{
    document.getElementById('lightbox').style.display = "none";
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {{}});
  }}

  function changeImage(direction) {{
    if (!images.length) return;
    currentIndex = (currentIndex + direction + images.length) % images.length;
    showCurrentImage();
  }}

  document.addEventListener('keydown', function(e) {{
    const lb = document.getElementById('lightbox');
    if (lb.style.display !== 'block') return;
    if (e.key === 'ArrowRight') changeImage(1);
    else if (e.key === 'ArrowLeft') changeImage(-1);
    else if (e.key === ' ' || e.key === 'Escape') closeLightbox();
  }});
</script>
""".strip()

    return page_wrap("图库 · 摄影作品", "gallery", body)


def build_travel_index_page() -> str:
    cards = []
    for slug, name in TRAVEL_SUBSERIES:
        folder = f"walking/{slug}"
        cover_src = pick_cover(folder)
        if cover_src:
            cover_html = f'<div class="series-cover"><img src="{html.escape(cover_src)}" alt="cover"></div>'
        else:
            cover_html = '<div class="series-cover"></div>'
        count = len(list_images_recursive(IMAGES_ROOT / folder))
        cards.append(f"""
<a class="series-card" href="gallery-walking-{slug}.html">
  {cover_html}
  <div class="series-meta">
    <div class="series-title">{html.escape(name)}</div>
    <div class="subtle">目的地记录，等待逐步建立。</div>
    <div class="subtle" style="margin-top:8px;">{count} 张</div>
  </div>
</a>
""".strip())

    body = f"""
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">旅行记录<span>按大板块与目的地慢慢建立</span></h1>
  </div>

  <div class="hero-panel">
    <a class="panel-card" href="gallery.html">
      <div class="panel-label">Back</div>
      <p class="panel-copy">← 返回摄影系列</p>
    </a>
  </div>
</section>

<section class="section">
  <div class="series-grid">
    {''.join(cards)}
  </div>
</section>
""".strip()
    return page_wrap("旅行记录 · 摄影作品", "gallery", body)


def build_travel_country_page(slug: str, name: str) -> str:
    cities = TRAVEL_CITIES.get(slug, [])
    cards = []
    for city_slug, city_name, motto in cities:
        folder = f"walking/{slug}/{city_slug}"
        cover_src = pick_cover(folder)
        cover_html = (
            f'<div class="series-cover"><img src="{html.escape(cover_src)}" alt="{html.escape(city_name)}"></div>'
            if cover_src else '<div class="series-cover"></div>'
        )
        count = len(list_images_recursive(IMAGES_ROOT / folder))
        cards.append(f"""
<a class="series-card" href="gallery-walking-{slug}-{city_slug}.html">
  {cover_html}
  <div class="series-meta">
    <div class="series-title">{html.escape(city_name)}</div>
    <div class="subtle">{html.escape(motto)}</div>
    <div class="subtle" style="margin-top:8px;">{count} 张</div>
  </div>
</a>
""".strip())

    body = f"""
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">{html.escape(name)}<span>按城市逐步整理</span></h1>
  </div>

  <div class="hero-panel">
    <a class="panel-card" href="gallery-walking.html">
      <div class="panel-label">Back</div>
      <p class="panel-copy">← 返回旅行记录</p>
    </a>
  </div>
</section>

<section class="section">
  <div class="series-grid">
    {''.join(cards) or '<p class="subtle">城市栏目暂空，待后续添加。</p>'}
  </div>
</section>
""".strip()
    return page_wrap(f"{name} · 旅行记录", "gallery", body)


def build_series_page(folder: str, name: str, motto: str, back_href: str = "gallery.html") -> str:
    imgs = collect_root_images() if folder == "inbox" else list_images(IMAGES_ROOT / folder)
    captions = load_captions()

    thumbs = []
    for p in imgs:
        src = f"images/{p.name}" if folder == "inbox" else f"images/{folder}/{p.name}"
        caption = str(captions.get(src, "")).strip()
        caption_html = f'<div class="thumb-caption">{html.escape(caption)}</div>' if caption else ""
        thumbs.append(f"""
<div class="thumb" onclick="openLightbox('{html.escape(src)}')">
  <div class="thumb-frame">
    <img src="{html.escape(src)}" alt="{html.escape(caption)}">
  </div>
  {caption_html}
</div>
""".strip())

    image_paths = [f"images/{p.name}" if folder == "inbox" else f"images/{folder}/{p.name}" for p in imgs]
    js_array = json.dumps(image_paths, ensure_ascii=False)
    js_captions = json.dumps(captions, ensure_ascii=False)

    image_content = ''.join(thumbs) if thumbs else '<p class="subtle">栏目图片暂空，待后续添加。</p>'
    autoplay_ui = (
        '\n    <button class="panel-card" type="button" id="autoplay-toggle" onclick="toggleAutoplay()">'
        '<span class="panel-label">Slideshow</span><p class="panel-copy">▶ 自动播放（5 秒/张）</p></button>'
        if folder == "walking/china/tibet" else ""
    )
    autoplay_script = """
  let autoplayTimer = null;
  const autoplayInterval = 5000;

  function updateAutoplayLabel() {
    const button = document.getElementById('autoplay-toggle');
    if (!button) return;
    button.querySelector('.panel-copy').textContent = autoplayTimer
      ? 'Ⅱ 暂停自动播放'
      : '▶ 自动播放（5 秒/张）';
  }

  function startAutoplay() {
    if (autoplayTimer || images.length < 2) return;
    autoplayTimer = window.setInterval(() => changeImage(1), autoplayInterval);
    updateAutoplayLabel();
  }

  function stopAutoplay() {
    if (autoplayTimer) window.clearInterval(autoplayTimer);
    autoplayTimer = null;
    updateAutoplayLabel();
  }

  function toggleAutoplay() {
    if (autoplayTimer) stopAutoplay();
    else startAutoplay();
  }
""" if folder == "walking/china/tibet" else ""
    autoplay_start = "\n    startAutoplay();" if folder == "walking/china/tibet" else ""
    autoplay_stop = "\n    stopAutoplay();" if folder == "walking/china/tibet" else ""
    slideshow_style = """
<style>
  body.tibet-slideshow #rr-nav-mount {
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease;
  }
  body.tibet-slideshow.tibet-nav-visible #rr-nav-mount {
    opacity: 1;
    pointer-events: auto;
  }
</style>
""" if folder == "walking/china/tibet" else ""
    slideshow_start = (
        "\n    document.body.classList.add('tibet-slideshow');"
        "\n    document.body.classList.remove('tibet-nav-visible');"
        if folder == "walking/china/tibet" else ""
    )
    slideshow_close = (
        "\n    document.body.classList.remove('tibet-slideshow', 'tibet-nav-visible');"
        if folder == "walking/china/tibet" else ""
    )
    slideshow_toggle = """
  function toggleSlideshowNav() {
    const visible = document.body.classList.toggle('tibet-nav-visible');
    if (visible) {
      const nav = document.querySelector('#rr-nav-mount .rr-nav');
      if (nav) nav.classList.remove('hidden');
    }
  }
""" if folder == "walking/china/tibet" else ""
    slideshow_image_click = ' onclick="toggleSlideshowNav()"' if folder == "walking/china/tibet" else ""

    body = f"""
{slideshow_style}
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">{html.escape(name)}<span>{html.escape(motto)}</span></h1>
  </div>

  <div class="hero-panel">
    <a class="panel-card" href="{html.escape(back_href)}">
      <div class="panel-label">Back</div>
      <p class="panel-copy">← 返回系列目录</p>
    </a>
{autoplay_ui}
  </div>
</section>

<section class="section">
  <div class="thumb-grid">
    {image_content}
  </div>
</section>

<div id="lightbox">
  <span class="close" onclick="closeLightbox()">&times;</span>
  <span class="nav-btn prev" onclick="changeImage(-1)">&#10094;</span>
  <img id="lightbox-img" src=""{slideshow_image_click}>
  <div id="lightbox-caption"></div>
  <span class="nav-btn next" onclick="changeImage(1)">&#10095;</span>
</div>

<script>
  let images = {js_array};
  let captions = {js_captions};
  let currentIndex = 0;

  function showCurrentImage() {{
    const src = images[currentIndex];
    document.getElementById('lightbox-img').src = src;
    document.getElementById('lightbox-caption').textContent = captions[src] || '';
  }}

  function openLightbox(src) {{
    currentIndex = images.indexOf(src);
    document.getElementById('lightbox').style.display = "block";
{slideshow_start}
    showCurrentImage();
{autoplay_start}
    const el = document.documentElement;
    if (el.requestFullscreen) {{
      el.requestFullscreen().catch(() => {{}});
    }}
  }}

  function closeLightbox() {{
    document.getElementById('lightbox').style.display = "none";
{slideshow_close}
{autoplay_stop}
    if (document.fullscreenElement && document.exitFullscreen) {{
      document.exitFullscreen().catch(() => {{}});
    }}
  }}

  function changeImage(direction) {{
    if (!images.length) return;
    currentIndex = (currentIndex + direction + images.length) % images.length;
    showCurrentImage();
  }}{autoplay_script}
{slideshow_toggle}
  document.addEventListener('keydown', function(e) {{
    const lb = document.getElementById('lightbox');
    if (lb.style.display !== 'block') return;

    if (e.key === 'ArrowRight') {{
      changeImage(1);
    }} else if (e.key === 'ArrowLeft') {{
      changeImage(-1);
    }} else if (e.key === ' ' || e.key === 'Escape') {{
      closeLightbox();
    }}
  }});
</script>
""".strip()

    return page_wrap(f"{name} · 摄影作品", "gallery", body)


def main():
    OUTPUT_INDEX.write_text(build_index(), encoding="utf-8")

    for folder, name, motto in SERIES:
        out = ROOT / f"gallery-{folder}.html"
        if folder == "walking":
            out.write_text(build_travel_index_page(), encoding="utf-8")
        else:
            out.write_text(build_series_page(folder, name, motto), encoding="utf-8")

    for slug, name in TRAVEL_SUBSERIES:
        out = ROOT / f"gallery-walking-{slug}.html"
        motto = (
            "在风与冰之间，世界退回最原初的尺度。"
            if slug == "polar"
            else "栏目图片暂空，之后可继续按国家或城市添加。"
        )
        if slug in TRAVEL_CITIES:
            out.write_text(build_travel_country_page(slug, name), encoding="utf-8")
        else:
            out.write_text(
                build_series_page(
                    f"walking/{slug}",
                    name,
                    motto,
                    "gallery-walking.html",
                ),
                encoding="utf-8",
            )

    for country_slug, cities in TRAVEL_CITIES.items():
        for city_slug, city_name, motto in cities:
            out = ROOT / f"gallery-walking-{country_slug}-{city_slug}.html"
            out.write_text(
                build_series_page(
                    f"walking/{country_slug}/{city_slug}",
                    city_name,
                    motto,
                    f"gallery-walking-{country_slug}.html",
                ),
                encoding="utf-8",
            )

    print("✅ Gallery series pages generated:")
    print(" - gallery.html")
    for folder, _, _ in SERIES:
        print(f" - gallery-{folder}.html")
    for slug, _ in TRAVEL_SUBSERIES:
        print(f" - gallery-walking-{slug}.html")
    for country_slug, cities in TRAVEL_CITIES.items():
        for city_slug, _, _ in cities:
            print(f" - gallery-walking-{country_slug}-{city_slug}.html")


if __name__ == "__main__":
    main()
