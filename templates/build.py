#!/usr/bin/env python3
"""kubeAI Publications static site builder.

Renders every page from data + templates in this folder. No build step beyond
running this script. Issue copy lives ONLY in data/issues/*.json; the website
never carries hand-edited issue text (corrections go back through the pipeline).

Usage:  python3 templates/build.py   (run from the repository root)
"""
import json, os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = "https://publications.kubeai.info"   # proposed address; Yacine confirms the final one
BRAND = "kubeAI Publications"
CONTACT_EMAIL = "corrections@kubeai.info"
PRIVACY_EMAIL = "privacy@kubeai.info"
# Signed-off AI disclosure line: exact wording, including the capital K in "KubeAI's".
DISCLOSURE = "Every issue is produced by KubeAI's AI editorial agents, which run on xAI's Grok, and reviewed by a human publisher before it ships."
CREDIT = "kubeAI (Publisher: Yacine Zairi)"
SERVICES_URL = "https://kubeai.info"
PLAY_URL = "https://play.kubeai.info/"
SCROLLRSI_URL = "https://scrollrsi.kubeai.info"

TITLES = {
    "smb-ai-accelerator": {
        "name": "SMB AI Accelerator",
        "theme": "t-smb",
        "strapline": "Practical AI for owners of small firms and their advisors.",
        "feed_desc": "Practical AI for owners of small firms and their advisors. A kubeAI publication.",
        "meta_desc": "SMB AI Accelerator, a free monthly magazine from kubeAI: plain, practical AI steps for owners of small firms and their advisors.",
    },
    "ai-business-advantage": {
        "name": "AI Business Advantage",
        "theme": "t-aba",
        "strapline": "Strategic AI analysis for AI consultants and strategic advisors.",
        "feed_desc": "Strategic AI analysis for AI consultants and strategic advisors. A kubeAI publication.",
        "meta_desc": "AI Business Advantage, a free monthly magazine from kubeAI: strategic AI research, deal flow and governance for consultants and advisors.",
    },
}

# ---------------------------------------------------------------------------
# October 2026 placeholder issues. REPLACE via the production pipeline: drop
# data/issues/<slug>-<yyyy-mm>.json (compiled 25-28 Oct) and rerun this script.
# ---------------------------------------------------------------------------
ISSUES = {
    "smb-ai-accelerator-2026-10": {
        "title": "smb-ai-accelerator", "volume": "2026-10",
        "report_date": "2026-10-28", "period": "October 2026",
        "kicker": "Monthly Intelligence Report · October 2026 · Free",
        "focus": "Agents inside everyday software",
        "headline_main": "Your first agent is already inside your software,",
        "headline_italic": "so set its limits.",
        "standfirst": "PLACEHOLDER COPY from the round-1 design sample. The real standfirst arrives with the October issue data from the pipeline.",
        "hero": {"src": None, "alt": ""},
        "og_image": None, "pdf_published": False,
        "sections": [],   # empty until the October issue.json lands
        "placeholder": True,
        "unlisted": True,   # kept online, but out of archive, feeds and sitemap until the real October text lands
    },
    "ai-business-advantage-2026-10": {
        "title": "ai-business-advantage", "volume": "2026-10",
        "report_date": "2026-10-28", "period": "October 2026",
        "kicker": "Monthly Intelligence Report · October 2026",
        "focus": "Strategic research & foundational shifts",
        "headline_main": "The Distrust Tax:",
        "headline_italic": "pricing oversight and data readiness.",
        "standfirst": "PLACEHOLDER COPY from the round-1 design sample. The real standfirst arrives with the October issue data from the pipeline.",
        "hero": {"src": "/assets/img/aba-hero.jpg", "alt": "An indigo staircase rises to the right, each step edged in gold; one step is repaired with gold."},
        "og_image": "/assets/img/aba-hero.jpg", "pdf_published": False,
        "sections": [],
        "placeholder": True,
        "unlisted": True,   # kept online, but out of archive, feeds and sitemap until the real October text lands
    },
}
# Real issue data overrides the built-in placeholders when present (production path).
_data_dir = os.path.join(ROOT, "data", "issues")
if os.path.isdir(_data_dir):
    for fn in sorted(os.listdir(_data_dir)):
        if fn.endswith(".json") and not fn.endswith(".example.json"):
            with open(os.path.join(_data_dir, fn), encoding="utf-8") as fh:
                d = json.load(fh)
            ISSUES[f"{d['title']}-{d['volume']}"] = d

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def utm(url, campaign):
    """Tag every outbound link per the site brief."""
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=kubeai-publications&utm_medium=web&utm_campaign={campaign}"

def w(path, text):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path)

def campaign_for(slug_or_none):
    if slug_or_none:
        iss = latest_issue(slug_or_none)
        return f"{slug_or_none}-{iss['volume']}"
    return "publications-home"

# MailerLite Universal snippet: powers the embedded subscribe form on every page.
# Plain string on purpose: the JS braces must not sit inside an f-string.
# Keeps the MailerLite success message clear of the sticky header when the browser scrolls to it.
ML_SCROLL_FIX = "<style>.ml-embedded,.subscribe-slot,#subscribe{scroll-margin-top:88px}</style>"

# Issue pages print source URLs in full; let them wrap on phones instead of widening the page.
ISSUE_STYLE = "<style>.article a{overflow-wrap:anywhere}.issue-credits{margin-top:24px}.hero figure{position:relative}.hero .ai-label{position:absolute;right:12px;top:12px;margin:0;padding:4px 8px;border-radius:4px;background:rgba(0,0,0,.6);color:#fff;font-size:.8125rem;line-height:1.3}.video-edition{margin:0 0 40px}.video-edition h2{margin:0 0 12px}.video-frame{position:relative;aspect-ratio:16/9;background:#000;border-radius:var(--radius);overflow:hidden}.video-frame button,.video-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0;padding:0;margin:0;background:none;cursor:pointer}.video-frame button img{width:100%;height:100%;object-fit:cover;display:block}.video-frame .play{position:absolute;left:50%;top:50%;width:76px;height:54px;transform:translate(-50%,-50%);border-radius:14px;background:rgba(11,31,58,.88);box-shadow:0 0 0 2px #fff;display:grid;place-items:center}.video-frame .play svg{width:26px;height:26px;margin-left:4px;fill:#fff}.video-frame button:hover .play,.video-frame button:focus-visible .play{transform:translate(-50%,-50%) scale(1.06)}.video-note{font-size:.875rem;color:var(--muted);margin:10px 0 0}</style>"

# Click-to-play YouTube block: nothing loads from YouTube until the reader presses play,
# so the "no third-party trackers" privacy line holds on page load. Privacy-enhanced domain.
VIDEO_SCRIPT = """<script>
document.querySelectorAll(".video-frame button[data-yt]").forEach(function (b) {
  b.addEventListener("click", function () {
    var f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + b.dataset.yt + "?autoplay=1&rel=0";
    f.title = b.dataset.title;
    f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
    f.referrerPolicy = "strict-origin-when-cross-origin";
    f.allowFullscreen = true;
    b.replaceWith(f);
  });
});
</script>"""


ML_HEAD = """<script>
(function(w,d,e,u,f,l,n){w[f]=w[f]||function(){(w[f].q=w[f].q||[]).push(arguments);},l=d.createElement(e),l.async=1,l.src=u,n=d.getElementsByTagName(e)[0],n.parentNode.insertBefore(l,n);})(window,document,'script','https://assets.mailerlite.com/js/universal.js','ml');ml('account','2732749');
</script>
"""

def head(title, desc, canonical, og_image=None, og_type="website", noindex=False, alternate_md=False, jsonld=None, extra_style="", og_image_alt=None):
    ogi = og_image or "/assets/img/og-publications.jpg"
    ogu = SITE + ogi
    alt_md = '<link rel="alternate" type="text/markdown" href="/content.md">\n' if alternate_md else ""
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    ogalt = f'<meta property="og:image:alt" content="{esc(og_image_alt)}">\n' if og_image_alt else ""
    twalt = f'<meta name="twitter:image:alt" content="{esc(og_image_alt)}">\n' if og_image_alt else ""
    ld = f'<script type="application/ld+json">\n{jsonld}\n</script>\n' if jsonld else ""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{alt_md}{robots}<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ogu}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
{ogalt}<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{ogu}">
{twalt}<meta name="color-scheme" content="light">
<!-- ANALYTICS SLOT: privacy-friendly, cookieless analytics only (Plausible or Cloudflare Web Analytics). No third-party trackers. -->
<link rel="icon" href="/assets/logos/favicon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/logos/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/logos/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/web.css">
{ML_SCROLL_FIX}{extra_style}
{ML_HEAD}
{ld}</head>"""

def chrome(body_html, body_class="t-aba", title="", desc="", canonical="", og_image=None, og_type="website", campaign="publications-home", logo="/assets/logos/kubeai-logo-reverse.svg", logo_alt="kubeAI Publications", wrap="prose", noindex=False, alternate_md=False, jsonld=None, extra_style="", og_image_alt=None):
    h = head(title, desc, canonical, og_image=og_image, og_type=og_type, noindex=noindex, alternate_md=alternate_md, jsonld=jsonld, extra_style=extra_style, og_image_alt=og_image_alt)
    nav = f"""
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="container">
    <a class="logo" href="/" aria-label="kubeAI Publications home"><img src="{logo}" alt="{esc(logo_alt)}"></a>
    <nav aria-label="Site">
      <ul>
        <li><a href="/" {"aria-current='page'" if canonical == SITE + "/" else ""}>Magazines</a></li>
        <li><a href="/smb-ai-accelerator/" {"aria-current='page'" if canonical == SITE + "/smb-ai-accelerator/" else ""}>SMB AI Accelerator</a></li>
        <li><a href="/ai-business-advantage/" {"aria-current='page'" if canonical == SITE + "/ai-business-advantage/" else ""}>AI Business Advantage</a></li>
        <li><a href="/contact/">Contact</a></li>
        <li><a class="subscribe" href="{SITE}/subscribe/">Subscribe free</a></li>
      </ul>
    </nav>
  </div>
</header>"""
    footer = f"""
<footer class="site-foot">
  <div class="container">
    <img src="/assets/logos/kubeai-logo-reverse.svg" alt="kubeAI">
    <p>kubeAI publishes two free monthly magazines. <a href="/privacy/">Privacy</a> &middot; <a href="/contact/">Contact</a> &middot; <a href="{utm(SERVICES_URL, campaign)}">kubeai.info</a></p>
    <p>RSS: <a href="/feeds/smb-ai-accelerator.xml">SMB AI Accelerator</a> &middot; <a href="/feeds/ai-business-advantage.xml">AI Business Advantage</a></p>
    <p>&copy; 2026 kubeAI. Both magazines are free, every month.</p>
  </div>
</footer>"""
    if wrap == "prose":
        inner = f'<main id="main">\n<div class="container">\n<div class="prose">\n{body_html}\n</div>\n</div>\n</main>'
    else:
        inner = body_html
    return f"""{h}
<body class="{body_class}">
{nav}
{inner}
{footer}
</body>
</html>"""

def latest_issue(slug):
    ks = [k for k, v in sorted(ISSUES.items()) if v["title"] == slug and not v.get("unlisted")]
    return ISSUES[ks[-1]]

def issues_for(slug):
    return [ISSUES[k] for k in sorted(ISSUES) if ISSUES[k]["title"] == slug and not ISSUES[k].get("unlisted")]

def issue_url(iss): return f"/{iss['title']}/{iss['volume']}/"
def issue_pdf(iss): return f"/{iss['title']}/{iss['volume']}/{iss['title']}-{iss['volume']}.pdf"
def headline(iss): return f"{iss['headline_main']} {iss['headline_italic']}"
def show_headline(iss):
    """Headlines appear in pointers (home, landing, feeds, meta) only once the publisher has
    confirmed them; until then the month alone is the fallback (December brief, 28 Dec 2026).
    Placeholder issues keep their October behaviour."""
    return iss.get("placeholder") or iss.get("headline_confirmed")
def latest_line(iss):
    return f"{period_name(iss)} · {headline(iss)}" if show_headline(iss) else period_name(iss)
def pub_date(iss): return iss.get("pub_date") or iss["report_date"]
def period_name(iss): return datetime.strptime(iss["volume"], "%Y-%m").strftime("%B %Y")
def next_period(iss):
    y, m = map(int, iss["volume"].split("-"))
    y += (m == 12); m = m % 12 + 1
    return datetime(y, m, 1).strftime("%B %Y")

# --- subscribe slot (MailerLite embed replaces this block; double opt-in) ---
MAG_PRETICK = """
<script>
(function () {
  var params = new URLSearchParams(location.search);
  var want = (params.get("mag") || "").toLowerCase();
  var GROUPS = { smb: "202041563274020695", aba: "202041601412826941" };
  function prep(form) {
    if (form.dataset.kubeMag) return;
    form.dataset.kubeMag = "1";
    if (want && GROUPS[want]) {
      var box = form.querySelector('input[type="checkbox"][value="' + GROUPS[want] + '"]');
      if (box) box.checked = true;
    }
    form.addEventListener("submit", function (e) {
      var any = form.querySelector('input[type="checkbox"][value]:checked');
      if (any) { var n = document.getElementById("kube-mag-note"); if (n) n.hidden = true; return; }
      var boxes = form.querySelectorAll('input[type="checkbox"][value]');
      if (!boxes.length) return;
      e.preventDefault();
      var note = document.getElementById("kube-mag-note");
      if (note) note.hidden = false;
      boxes[0].focus();
    });
  }
  function scan() {
    document.querySelectorAll(".ml-embedded form").forEach(prep);
    var note = document.getElementById("kube-mag-note");
    if (note && !want) note.hidden = true;
  }
  if (document.body) {
    new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
  }
  document.addEventListener("DOMContentLoaded", scan);
})();
</script>"""

SUBSCRIBE_SLOT = """
<div class="subscribe-slot">
  <!-- MailerLite embedded form: kubeAI Publications subscribe (double opt-in) -->
  <div class="ml-embedded" data-form="LF22mS"></div>
  <p id="kube-mag-note" class="form-note" hidden>Choose at least one magazine before you subscribe.</p>
</div>
""" + MAG_PRETICK

PRIVACY_LINE = ('<p class="privacy-line">When you subscribe, we store your email address and the '
 "time you joined, nothing else. We use it only to send you the magazines you asked for. Each "
 f"subscription is confirmed with a double opt-in email, and you can unsubscribe from any issue. "
 f"Removing your address: write to {PRIVACY_EMAIL} and we will delete it.</p>")

PRODUCTS = [
    ("ScrollRSI", SCROLLRSI_URL, "Turn any scrolling screen into a clean text file, right on your phone."),
    ("12 Play Testers", PLAY_URL, "A human-in-the-loop QA crew for agents that ship Android apps."),
    ("Work with kubeAI", SERVICES_URL, "Advisory support for governance and data readiness."),
]

def product_links(campaign):
    items = "\n".join(
        f'<li><a href="{utm(url, campaign)}"><strong>{esc(name)}</strong></a><br>{esc(line)}</li>'
        for name, url, line in PRODUCTS)
    return f'<ul class="product-links">\n{items}\n</ul>'

def org_jsonld():
    """Home-page graph: Organization, WebSite and one Periodical per title (kept as on the live site)."""
    org = '{"@id": "https://kubeai.info/#organization"}'
    periodicals = ",\n".join(f"""    {{
      "@type": "Periodical",
      "name": "{t['name']}",
      "description": "{t['strapline']}",
      "url": "{SITE}/{slug}/",
      "publisher": {org}
    }}""" for slug, t in TITLES.items())
    return f"""{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "Organization",
      "@id": "https://kubeai.info/#organization",
      "name": "kubeAI",
      "url": "https://kubeai.info/",
      "email": "{CONTACT_EMAIL}",
      "sameAs": ["https://www.youtube.com/@KubeAI"]
    }},
    {{
      "@type": "WebSite",
      "url": "{SITE}/",
      "name": "{BRAND}",
      "publisher": {org}
    }},
{periodicals}
  ]
}}"""

def issue_jsonld(iss, desc):
    t = TITLES[iss["title"]]
    return json.dumps({"@context": "https://schema.org", "@type": "PublicationIssue",
        "name": f"{t['name']} · {period_name(iss)}", "datePublished": pub_date(iss),
        "url": SITE + issue_url(iss), "description": desc,
        "isPartOf": {"@type": "Periodical", "name": t["name"], "url": f"{SITE}/{iss['title']}/"},
        "publisher": {"@type": "Organization", "@id": "https://kubeai.info/#organization", "name": "kubeAI", "url": "https://kubeai.info/"}},
        indent=2, ensure_ascii=False)

# --- page bodies ------------------------------------------------------------
def home():
    cards = "\n".join(f"""
  <section class="title-card" aria-labelledby="h-{slug}">
    <h2 id="h-{slug}"><a href="/{slug}/">{esc(t['name'])}</a></h2>
    <p>{esc(t['strapline'])}</p>
    <p class="latest">Latest issue: <a href="{issue_url(latest_issue(slug))}">{esc(home_latest(latest_issue(slug)))}</a></p>
  </section>""" for slug, t in TITLES.items())
    body = f"""
<h1>Two monthly magazines, a kubeAI publication</h1>
<p>kubeAI publishes two free monthly magazines. SMB AI Accelerator is the plain, practical read
for owners of small firms and their advisors. AI Business Advantage is the strategic read for AI
consultants. Both arrive monthly, free, and every figure is sourced.</p>
<p><a class="cta" href="{SITE}/subscribe/">Subscribe free</a></p>
{cards}
<section aria-labelledby="h-products">
  <h2 id="h-products">From kubeAI</h2>
  {product_links('publications-home')}
</section>"""
    return chrome(body, title=f"{BRAND}: two monthly magazines", desc="kubeAI publishes two free monthly AI magazines: SMB AI Accelerator for small firms, AI Business Advantage for consultants. Subscribe free.", canonical=SITE + "/", alternate_md=True, jsonld=org_jsonld())

def home_latest(iss):
    return period_name(iss) if iss.get("placeholder") else latest_line(iss)

def landing(slug):
    t = TITLES[slug]; iss = latest_issue(slug)
    camp = campaign_for(slug)
    mag = "smb" if slug == "smb-ai-accelerator" else "aba"
    pdf_btn = (f'<p><a class="cta" href="{issue_pdf(iss)}">{pdf_label(iss)}</a></p>'
               if iss.get("pdf_published") else
               f'<p class="pending">The PDF edition arrives once the {datetime.strptime(iss["volume"], "%Y-%m").strftime("%B")} issue is approved.</p>')
    archive = "\n".join(
        f'<li><a href="{issue_url(i)}">{esc(period_name(i))}</a>'
        + (f' · <a href="{issue_pdf(i)}">PDF{" (review draft)" if i.get("pdf_draft", i.get("draft")) else ""}</a>' if i.get("pdf_published") else "") + "</li>"
        for i in reversed(issues_for(slug)))
    body = f"""
<h1>{esc(t['name'])}</h1>
<p class="strapline">{esc(t['strapline'])}</p>
<p><a class="cta" href="{SITE}/subscribe/?mag={mag}">Subscribe free</a></p>
<section aria-labelledby="h-latest">
  <h2 id="h-latest">Latest issue</h2>
  <p><a href="{issue_url(iss)}">{esc(latest_line(iss))}</a></p>
  {pdf_btn}
</section>
<section aria-labelledby="h-archive">
  <h2 id="h-archive">Archive</h2>
  <ol>
{archive}
  </ol>
</section>
<section aria-labelledby="h-products-{slug}">
  <h2 id="h-products-{slug}">From kubeAI</h2>
  {product_links(camp)}
</section>"""
    return chrome(body, body_class=t["theme"], title=f"{t['name']} · {BRAND}", desc=t["meta_desc"], canonical=f"{SITE}/{slug}/", campaign=camp)

def pdf_label(iss):
    return "Download the PDF edition (review draft)" if iss.get("pdf_draft", iss.get("draft")) else "Download the PDF edition"

def issue_page(iss):
    slug = iss["title"]; t = TITLES[slug]
    camp = f"{slug}-{iss['volume']}"   # each issue page keeps its own UTM campaign
    url = SITE + issue_url(iss)
    img = iss.get("og_image") or None
    pdf = (f'<p><a class="cta" href="{issue_pdf(iss)}">{pdf_label(iss)}</a></p>'
           if iss.get("pdf_published") else
           '<p class="pending">The PDF edition lands here once the issue is approved.</p>')
    if not iss.get("pdf_published") and not iss.get("placeholder"):
        pdf = f'<p class="pending">The PDF edition arrives once the {datetime.strptime(iss["volume"], "%Y-%m").strftime("%B")} issue is approved.</p>'
    # Numbered anchors (#s1, #s2, ...) in page order, beside the slug ids, for the email's contents links.
    sections = "\n".join(
        (f'<span id="s{n}" class="num-anchor"></span>\n' if not iss.get("placeholder") else "") + render_section(s, iss)
        for n, s in enumerate(iss.get("sections", []), 1))
    endorse = "endorsement-reverse.svg" if slug == "smb-ai-accelerator" else "endorsement-aba.svg"
    if iss.get("hero", {}).get("src"):
        hi = iss["hero"]
        hero_fig = f'  <figure><img src="{hi["src"]}" alt="{esc(hi["alt"])}" width="1200" height="668" loading="lazy"></figure>'
    else:
        cover = "smb-cover.svg" if slug == "smb-ai-accelerator" else "aba-cover.svg"
        ai_cap = '<figcaption class="ai-label">Image generated by AI.</figcaption>' if not iss.get("placeholder") else ""
        hero_fig = f'  <figure><img src="/assets/img/{cover}" width="1800" height="1000" alt="Cover art for {esc(t["name"])}, {esc(period_name(iss))}" loading="lazy">{ai_cap}</figure>'
    has_sources = any(s.get("component") == "sources" for s in iss.get("sections", []))
    toc = "\n".join(f'<li><a href="#s-{s["id"]}">{esc(s["heading"])}</a></li>' for s in iss.get("sections", []))
    if has_sources:
        toc += '\n<li><a href="#sources">Sources</a></li>'
    cta_cards = "\n      ".join(
        f'<a href="{utm(u, camp)}"><b>{esc(n)}</b><span>{esc(l)}</span><i>Learn more &rarr;</i></a>'
        for n, u, l in PRODUCTS)
    placeholder = ('\n    <p class="sample-note">Design sample &middot; placeholder copy. The October issue copy is '
        'compiled 25 to 28 October and will replace this page from the production pipeline. Issue text is '
        'never edited on the site.</p>') if iss.get("placeholder") else ""
    if iss.get("draft"):
        placeholder = ('\n    <p class="sample-note"><strong>Review draft: not for publication.</strong> This staging page '
            'carries the compiled draft for the publisher\'s review. It goes public only on the publisher\'s yes.</p>')
    real = not iss.get("placeholder")
    v = iss.get("video")
    video_block = ""
    if v:
        yt = f"https://www.youtube.com/watch?v={v['id']}"
        video_block = f"""
<section class="video-edition" aria-labelledby="video-h">
  <h2 id="video-h">Watch the video edition</h2>
  <div class="video-frame">
    <button type="button" data-yt="{esc(v['id'])}" data-title="{esc(v['title'])}" aria-label="Play video: {esc(v['title'])}">
      <img src="{v['poster']}" alt="" width="1280" height="720" loading="lazy"><span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 3l16 9-16 9z"/></svg></span>
    </button>
    <noscript><a href="{yt}">Watch on YouTube</a></noscript>
  </div>
  <p class="video-note">{esc(v['title'])}. Playing loads the video from YouTube. <a href="{yt}">Watch on YouTube</a>{' &middot; <a href="' + v['playlist'] + '">' + esc(v.get('playlist_title', 'Playlist')) + '</a>' if v.get('playlist') else ''}</p>
</section>"""
    # Issue-specific description: from the confirmed headline, or from the issue's Gist (meta_from_gist).
    desc = (iss.get("meta_desc") if real and iss.get("meta_desc") and (show_headline(iss) or iss.get("meta_from_gist")) else t["meta_desc"])
    credits = (f"""
<div class="container issue-credits">
  <div class="prose">
    <p>{esc(DISCLOSURE)}</p>
    <p>{esc(iss.get("credit") or "Credit: " + CREDIT)}. Corrections: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>
  </div>
</div>""" if real else "")
    body = f"""
<div class="hero">
  <div class="container">
    <div class="copy">
      <p class="endorse"><img src="/assets/logos/{endorse}" alt="a kubeAI publication"></p>
      <p class="kicker">{esc(iss['kicker'])}</p>
      <h1>{esc(iss['headline_main'])} <em>{esc(iss['headline_italic'])}</em></h1>
      <p class="standfirst">{esc(iss['standfirst'])}</p>
    </div>
{hero_fig}
  </div>
</div>
<div class="report-meta">
  <div class="container">
    <dl>
      <div><dt>Report date</dt><dd>{esc(iss['report_date'])}</dd></div>
      <div><dt>Reporting period</dt><dd>{esc(iss['period'])}</dd></div>
      <div><dt>Focus</dt><dd>{esc(iss.get('focus',''))}</dd></div>
    </dl>
  </div>
</div>
<div class="container layout">
  <nav class="toc" aria-labelledby="toc-h">
    <h2 id="toc-h">In this issue</h2>
    <ol>
      {toc}
    </ol>
  </nav>
  <main id="main">
    <article class="article">{placeholder}{video_block}
{sections}
    </article>
  </main>
</div>
<div class="container">
  {pdf}
</div>{credits}
<section class="cta-band" id="subscribe" aria-labelledby="cta-h">
  <div class="container">
    <h2 id="cta-h">Put this issue to work <em>this week.</em></h2>
    <div class="cta-grid">
      {cta_cards}
    </div>
  </div>
</section>""" + (VIDEO_SCRIPT if v else "")
    return chrome(body, body_class=t["theme"], title=f"{t['name']} · {period_name(iss)}", desc=desc, canonical=url, og_image=img, og_type="article", campaign=camp, wrap=None,
                  noindex=bool(iss.get("draft") or iss.get("unlisted")), jsonld=issue_jsonld(iss, desc) if real else None,
                  extra_style=ISSUE_STYLE if real else "", og_image_alt=iss.get("og_image_alt"))

def render_section(s, iss):
    c = s.get("component"); sid = s["id"]
    if c == "article":
        return f'<section aria-labelledby="s-{sid}">\n<div class="section-head"><h2 id="s-{sid}">{esc(s["heading"])}</h2></div>\n<div class="prose">\n{s["body_html"]}\n</div>\n</section>'
    if c == "recs":
        items = "".join(f"<li>{r['html']}</li>" for r in s["items"])
        cls = "recs bold-lead" if s.get("bold_lead") else "recs"
        return f'<section class="{cls}" aria-labelledby="s-{sid}">\n<h2 id="s-{sid}">{esc(s["heading"])}</h2>\n<ol>{items}</ol>\n</section>'
    if c == "blueprint":
        steps = "".join(f"<li>{st['html']}</li>" for st in s["steps"])
        meta = "".join(f"<li>{esc(m)}</li>" for m in s.get("meta", []))
        return (f'<section class="stack" aria-labelledby="s-{sid}">\n<div class="blueprints">\n<article class="blueprint" aria-labelledby="s-{sid}">\n<h3 id="s-{sid}">{esc(s["heading"])}</h3>\n<ul class="meta">{meta}</ul>\n<ol class="steps">{steps}</ol>\n</article>\n</div>\n</section>')
    if c == "angle":
        return f'<aside class="angle" aria-labelledby="s-{sid}">\n<p class="label" id="s-{sid}">{esc(s["heading"])}</p>\n<p>{s["html"]}</p>\n</aside>'
    if c == "warn":
        cls = "warn privacy" if s.get("variant") == "privacy" else "warn"
        svg = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 23 21H1z" fill="var(--accent)"/>'
               '<path d="M12 9v5" stroke="var(--on-accent)" stroke-width="2.4" stroke-linecap="round"/>'
               '<circle cx="12" cy="17.3" r="1.4" fill="var(--on-accent)"/></svg>')
        return f'<div class="{cls}" role="note" aria-labelledby="s-{sid}">\n{svg}\n<p><strong id="s-{sid}">{esc(s["heading"])}</strong>{esc(s["text"])}</p>\n</div>'
    if c == "tools":
        cards = "".join(
            f'<article class="tool"><p class="label">{esc(tl["category"])}</p><h3>{esc(tl["name"])}</h3><p>{esc(tl["what"])}</p><p class="price">{esc(tl["price"])}</p><p class="caveat">Caveat · {esc(tl["caveat"])}</p></article>'
            for tl in s["tools"])
        return f'<section aria-labelledby="s-{sid}">\n<h2 id="s-{sid}">{esc(s["heading"])}</h2>\n<div class="tools">{cards}</div>\n</section>'
    if c == "stats":
        stats = "".join(
            f'<div class="stat"><p class="n">{esc(st["n"])}</p><p class="label">{esc(st["label"])}</p><p class="source">Source · {esc(st["source"])}</p></div>'
            for st in s["stats"])
        return f'<section class="stats" aria-labelledby="s-{sid}">\n<h2 id="s-{sid}">{esc(s["heading"])}</h2>\n{stats}\n</section>'
    if c == "compare":
        return (f'<section class="compare" aria-labelledby="s-{sid}">\n<h2 id="s-{sid}">{esc(s["heading"])}</h2>\n'
                f'<div class="stat"><p class="n">{esc(s["a"]["n"])}</p><p class="label">{esc(s["a"]["label"])}</p></div>'
                f'<div class="stat"><p class="n">{esc(s["b"]["n"])}</p><p class="label">{esc(s["b"]["label"])}</p></div>'
                f'<p class="source">Source · {esc(s["source"])}</p>\n</section>')
    if c == "sources":
        groups = ""
        for g in s["groups"]:
            lis = "".join(f'<li><span class="src-n">{i:02d}</span> {it["html"]}</li>' for i, it in zip(range(g["start"], g["start"] + len(g["items"])), g["items"]))
            groups += f'<div class="sources-group"><h3>{esc(g["heading"])}</h3><ol class="sources" start="{g["start"]}">{lis}</ol></div>'
        return f'<section aria-labelledby="s-{sid}">\n<h2 id="s-{sid}">{esc(s["heading"])}</h2>\n{groups}\n</section>'
    raise SystemExit(f"Unknown component {c!r} in {iss['title']}-{iss['volume']}")

def subscribe():
    body = f"""
<h1>Subscribe</h1>
<p>Both magazines are free, every month. Pick your titles, confirm the double opt-in email,
and the next issue lands in your inbox.</p>
{SUBSCRIBE_SLOT}
{PRIVACY_LINE}"""
    return chrome(body, title=f"Subscribe · {BRAND}", desc="Subscribe free to SMB AI Accelerator and AI Business Advantage, the two monthly magazines from kubeAI.", canonical=SITE + "/subscribe/", og_image="/assets/img/aba-hero.jpg")

def privacy():
    body = f"""
<h1>Privacy policy</h1>
<p>This site does not use cookies, advertising trackers or third-party trackers. If we add
privacy-friendly analytics, which works without cookies, this page will say so before it goes live.</p>
<h2>Videos</h2>
<p>Some issue pages offer a video edition hosted on YouTube. Nothing loads from YouTube until you press play. When you do, the video plays from YouTube in its privacy-enhanced mode, and YouTube's privacy policy then applies.</p>
<h2>The magazines</h2>
<p>When you subscribe, we store your email address and the time you joined, nothing else. We use it
only to send you the magazines you asked for. Every subscription is confirmed with a double opt-in
email, and every issue carries an unsubscribe link.</p>
<h2>Removing your address</h2>
<p>Write to {PRIVACY_EMAIL} and we will delete it.</p>
<p><a href="/">Back to {esc(BRAND)}</a></p>"""
    return chrome(body, title=f"Privacy · {BRAND}", desc="Privacy policy for publications.kubeai.info: no cookies, no trackers, email used only to send the magazines you asked for.", canonical=SITE + "/privacy/", og_image="/assets/img/aba-hero.jpg")

def contact():
    body = f"""
<h1>Contact</h1>
<p>Questions about the magazines, corrections or story ideas: write to <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>
<p>Corrections to a published issue go back through the production pipeline; we never edit issue
text on the site.</p>
<p>Other public addresses, all at kubeai.info: support@, quotes@, privacy@ and hello@.</p>
<p>For everything else kubeAI does, see <a href="{utm(SERVICES_URL, 'publications-home')}">kubeai.info</a>.</p>"""
    return chrome(body, title=f"Contact · {BRAND}", desc="Contact kubeAI Publications: questions, corrections and story ideas.", canonical=SITE + "/contact/", og_image="/assets/img/aba-hero.jpg")

def notfound():
    body = '<h1>Page not found</h1>\n<p><a href="/">Back to the publications home page</a></p>'
    return chrome(body, title=f"Page not found · {BRAND}", desc="Page not found.", canonical=SITE + "/404.html", og_image="/assets/img/aba-hero.jpg")

def feeds():
    for slug, t in TITLES.items():
        items = ""
        for iss in reversed(issues_for(slug)):
            d = datetime.strptime(pub_date(iss), "%Y-%m-%d").replace(hour=9, tzinfo=timezone.utc)
            fdesc = (headline(iss) + ("" if iss.get("placeholder") else ".")) if show_headline(iss) else f"The {period_name(iss)} issue of {t['name']}."
            items += (f"<item><title>{esc(t['name'] + ' · ' + period_name(iss))}</title>"
                      f"<link>{SITE}{issue_url(iss)}</link>"
                      f'<guid isPermaLink="true">{SITE}{issue_url(iss)}</guid>'
                      f"<pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>"
                      f"<description>{esc(fdesc)}</description></item>")
        w(f"feeds/{slug}.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet href="/feeds/feed.xsl" type="text/xsl"?>
<?xml-stylesheet href="/feeds/feed.css" type="text/css"?>
<rss version="2.0"><channel>
<title>{esc(t['name'])}</title>
<link>{SITE}/{slug}/</link>
<description>{esc(t['feed_desc'])}</description>
<language>en-gb</language>
{items}
</channel></rss>
""")

def sitemap():
    urls = ["/", "/subscribe/", "/privacy/", "/contact/"] + [f"/{slug}/" for slug in TITLES]
    for iss in sorted((i for i in ISSUES.values() if not i.get("unlisted")), key=lambda i: (i["volume"], list(TITLES).index(i["title"]))):
        urls.append(issue_url(iss))
    newest = max(pub_date(i) for i in ISSUES.values() if not i.get("placeholder")) if any(not i.get("placeholder") for i in ISSUES.values()) else "2026-10-31"
    lastmod = {u: LASTMOD.get(u, "2026-10-22") for u in urls}
    for u in ["/"] + [f"/{slug}/" for slug in TITLES]:
        lastmod[u] = max(LASTMOD.get(u, "2026-10-22"), newest)
    for iss in ISSUES.values():
        if not iss.get("placeholder"):
            lastmod[issue_url(iss)] = pub_date(iss)
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{lastmod[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n")

# Last-modified dates of pages that did not change with an issue (kept stable across rebuilds).
LASTMOD = {"/": "2026-10-31"}

def main():
    w("index.html", home())
    w("subscribe/index.html", subscribe())
    w("privacy/index.html", privacy())
    w("contact/index.html", contact())
    w("404.html", notfound())
    for slug in TITLES:
        w(f"{slug}/index.html", landing(slug))
    for iss in ISSUES.values():
        w(f"{iss['title']}/{iss['volume']}/index.html", issue_page(iss))
    feeds(); sitemap()

if __name__ == "__main__":
    main()
