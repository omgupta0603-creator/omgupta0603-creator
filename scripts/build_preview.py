"""Builds the redesign preview (docs/preview/) from the same content as the live site.

Usage, from the repo root:  python3 scripts/build_preview.py

The content lists live in scripts/build_site.py; this script only lays them out in the new design
(reference: soravjain.com, in the orange and charcoal from Om's portfolio PDF). Styles and scripts
are in docs/preview/preview.css and preview.js. The pages are marked noindex until they go live.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "scripts" / "build_site.py"
_argv = sys.argv
sys.argv = [str(SITE), str(ROOT / "docs")]
C = {"__name__": "build_site", "__file__": str(SITE)}
exec(SITE.read_text(), C)  # content only; build_site writes pages only when run as a script
sys.argv = _argv

OUT = ROOT / "docs" / "preview"
A = "../assets/"
EMAIL, PHONE, PHONE_HREF, PORTFOLIO = C["EMAIL"], C["PHONE"], C["PHONE_HREF"], C["PORTFOLIO"]
NAV = [("index.html", "Home"), ("about.html", "About"), ("work.html", "Work"), ("skills.html", "Skills"), ("contact.html", "Contact")]

# Short lists for each service card (the live site has one line per service)
SERVICE_POINTS = {
    "Technical SEO": ["Site audits and Search Console coverage fixes", "Core Web Vitals and schema markup", "Internal linking plans"],
    "Content strategy": ["Keyword and content gap analysis", "Blog and product page optimization", "Snippet-ready FAQs"],
    "AI visibility": ["Prompt and citation tracking", "Pages written to be quoted by AI Overviews", "Monthly AI visibility reports"],
    "Local SEO &amp; GBP": ["Google Business Profile setup and clean-up", "Citations and reviews", "Map-pack visibility"],
    "Paid ads": ["Meta Ads messaging and lead campaigns", "Google Ads search campaigns", "Cost per result tracked for every campaign"],
    "Reporting": ["GA4 and Search Console dashboards", "Excel dashboards", "Clear next steps every month"],
}


def asset(path):
    return f"{path}?v={hashlib.md5((OUT / path).read_bytes()).hexdigest()[:8]}"


def head(light, bold, sub="", center=False):
    p = f"<p>{sub}</p>" if sub else ""
    return f'<div class="head{" center" if center else ""}"><h2>{light} <b>{bold}</b></h2>{p}</div>'


def pagehead(crumb, light, bold, sub, photo=None):
    art = f'<div class="arc"><img src="{A}{photo}" alt="" width="720" height="720"></div>' if photo else ""
    return f'''  <section class="pagehead"><div class="wrap">
    <div class="pagehead-copy"><p class="crumb"><a href="index.html">Home</a> / {crumb}</p><h1>{light} <b>{bold}</b></h1><p>{sub}</p></div>
    {art}
  </div></section>'''


def brands():
    return "".join(f'<li><img src="{A}brands/{f}.png" alt="{n}" loading="lazy"></li>' for f, n in C["BRANDS"])


def nums(items, cls=""):
    return f'<div class="nums{cls}">' + "".join(f'<div class="num"><b>{v}</b><span>{l}</span></div>' for v, l in items) + "</div>"


def proof(name, badge, keyword, alt):
    return (f'<figure class="proof card"><a href="{A}work/{name}.webp" data-view aria-label="View the full screenshot: {alt}">'
            f'<img src="{A}work/{name}-focus.webp" alt="{alt}" loading="lazy"></a>'
            f'<figcaption>{badge}<span class="kw">&ldquo;{keyword}&rdquo;</span></figcaption></figure>')


def pos(n, where="Google US"):
    return f'<span class="pos"><b>#{n}</b><small>{where}</small></span>'


def tool_card(letters, name, kind):
    logo = C["TOOL_LOGOS"].get(name)
    inner = f'<img src="{A}logos/{logo}" alt="" loading="lazy">' if logo else f"<span>{letters}</span>"
    return f'<div class="tool card"><div class="plate">{inner}</div><b>{name}</b><small>{kind}</small></div>'


def consult():
    return f'''  <section class="consult"><div class="wrap">
    <div class="consult-copy">
      <h2>Talk to Om about <b>your search plan</b></h2>
      <p>A call about your site, your competitors and what to fix first, on Google and in AI search.</p>
      <div class="actions"><a class="btn" href="contact.html?subject=Free%20SEO%20and%20AI%20visibility%20audit">Book a call</a><a class="phone" href="{PHONE_HREF}">{PHONE}</a></div>
    </div>
    <div class="consult-photo"><img src="{A}portrait.png" alt="" width="720" height="720" loading="lazy"></div>
  </div></section>'''


def layout(fname, title, desc, body, sticky=True):
    links = "".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    bar = f'''<aside class="sticky" id="sticky" aria-label="Free audit"><div class="wrap">
  <img src="{A}cta-portrait.png" alt="" width="148" height="240">
  <div><strong>Get a free SEO &amp; AI visibility audit</strong><span>See where you rank and whether AI tools mention you</span></div>
  <a class="btn line-white small" href="contact.html?subject=Free%20SEO%20and%20AI%20visibility%20audit">Get my audit</a>
  <button class="x" type="button" aria-label="Close">&times;</button>
</div></aside>''' if sticky else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700;800&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset("preview.css")}">
</head>
<body>
<div class="topbar"><div class="wrap">
  <div><span class="where">SEO &amp; Content Strategist, Delhi</span></div>
  <div><span><a href="{PHONE_HREF}">{PHONE}</a></span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
</div></div>
<header><div class="wrap">
  <a class="logo" href="index.html">om<i>.</i>gupta</a>
  <nav id="nav" aria-label="Main">
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav-list">Menu</button>
    <ul id="nav-list">{links}</ul>
  </nav>
  <a class="btn small header-cta" href="contact.html?subject=Free%20SEO%20and%20AI%20visibility%20audit">Get a free audit</a>
</div></header>
<main>
{body}
</main>
<footer>
  <div class="wrap cols">
    <div><span class="logo">om<i>.</i>gupta</span><p class="about">SEO &amp; Content Strategist at AdLift Marketing, Delhi. Helping brands get found on Google, cited by AI and seen on social.</p></div>
    <div><h3>Pages</h3><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    <div><h3>Services</h3><ul><li>Technical SEO</li><li>Content strategy</li><li>AI visibility</li><li>Local SEO</li><li>Paid ads</li></ul></div>
    <div><h3>Contact</h3><ul><li>Delhi, India</li><li><a href="{PHONE_HREF}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="../{PORTFOLIO}" download>Portfolio (PDF)</a></li></ul></div>
  </div>
  <div class="wrap copy"><span>&copy; 2026 Om Gupta</span><a href="#">Back to top</a></div>
</footer>
{bar}
<dialog class="viewer" id="viewer" aria-label="Screenshot"><button type="button" aria-label="Close">&times;</button><img alt=""><p></p></dialog>
<script src="{asset("preview.js")}"></script>
</body>
</html>
'''


def plain(html):
    return re.sub(r"<[^>]+>", "", html)


# ---------------------------------------------------------------- home
service_cards = "".join(
    f'<article class="service card"><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in SERVICE_POINTS.get(t, []))}</ul>'
    f'<a class="btn ghost small" href="contact.html?subject={plain(t).replace(" ", "%20")}">Discuss this</a></article>'
    for _, t, d, _h in C["SERVICES"])
industry_cards = "".join(
    f'<article class="industry card"><img src="{A}industries/{C["INDUSTRY_IMAGES"][n]}" alt="{C["INDUSTRY_ALTS"][n]}" loading="lazy">'
    f'<div><h3>{n}</h3><p>{", ".join(ch)}</p></div></article>'
    for n, _i, _c, _d, ch in C["INDUSTRY_DETAIL"])
home_jobs = "".join(
    f'<div class="job"><img src="{A}companies/{lg}.png" alt="{c}"><div><h3>{r}, {c}</h3><p class="when">{d}</p><p>{bs[0]}</p></div></div>'
    for r, c, lg, d, cur, bs in C["JOBS"])
home = f'''  <section class="hero"><div class="wrap">
    <div class="hero-copy">
      <h1>Delhi-based <b>SEO &amp; Content Strategist</b> helping brands get found on Google and in AI search</h1>
      <p class="proof">3.7 years, 16 brands, from FarEye and ICICI Home Finance to Apollo Hospitals</p>
      <p class="lede">I work on technical SEO, content and AI visibility at AdLift Marketing. Pages I've worked on rank on page one in Google US and India, and get named in Google's AI Overviews.</p>
      <div class="actions"><a class="btn" href="contact.html?subject=Free%20SEO%20and%20AI%20visibility%20audit">Get a free SEO audit</a><a class="btn ghost" href="work.html">See my results</a></div>
    </div>
    <div class="arc"><img src="{A}portrait.png" alt="Om Gupta" width="720" height="720"></div>
  </div></section>

  <div class="startbar"><div class="wrap">
    <h2>Not sure where you stand?</h2>
    <p>Send me your site. I'll show you where you rank and whether AI tools mention you.</p>
    <a class="btn" href="contact.html?subject=Free%20SEO%20and%20AI%20visibility%20audit">Check my site</a>
  </div></div>

  <section class="section"><div class="wrap">
    {head("Brands I've", "worked with")}
    <ul class="brands">{brands()}</ul>
  </div></section>

  <section class="band"><div class="wrap">
    <div class="band-photo"><img src="{A}portrait-suit.png" alt="Om Gupta in a navy blazer" width="720" height="720" loading="lazy"></div>
    <div class="band-copy">
      <h2>FarEye, last-mile delivery SaaS <b>Page one of Google US</b></h2>
      <p>At AdLift I lead SEO, content and AI visibility for FarEye: blog and product pages optimized for search and AI Overviews, snippet-ready FAQs, and citation tracking across ChatGPT, Gemini, Perplexity and Google.</p>
      <div class="figures"><div><b>2k</b><span>keywords in the top 10</span></div><div><b>9.1k</b><span>featured snippets won</span></div><div><b>100+</b><span>pages optimized</span></div></div>
      <a class="btn light" href="work.html#fareye">Read the case study</a>
    </div>
  </div></section>

  <section class="section"><div class="wrap">
    {head("How I can", "help your brand", "Pick one, or combine them into one plan for your brand.")}
    <div class="grid3">{service_cards}</div>
  </div></section>

  <section class="section tight"><div class="wrap">
    {head("Recent", "results")}
    <div class="grid3">
      <a class="result card" href="work.html#viraj-profiles"><div class="shot"><img src="{A}work/viraj-rank-wire-focus.webp" alt="Viraj Profiles ranking first on Google" loading="lazy"></div><div><h3>Viraj Profiles: #1 on Google for stainless steel wire and fasteners</h3><p>Three manufacturer keywords at position one, and named first in two AI Overviews.</p></div></a>
      <a class="result card" href="work.html#fareye"><div class="shot"><img src="{A}work/aio-3-focus.webp" alt="Google AI Overview naming FarEye" loading="lazy"></div><div><h3>FarEye: cited in Google's AI Overviews</h3><p>Named among the leading last-mile delivery platforms and cited for tracking queries.</p></div></a>
      <a class="result card" href="work.html#meta-ads"><div class="shot white"><img src="{A}work/meta-ad.webp" alt="A Meta ad for Sanddeep Bajaj" loading="lazy"></div><div><h3>Meta Ads: 3,382 conversations at &#8377;5.49 each</h3><p>14 messaging campaigns, with Reel ThruPlays at &#8377;0.01 each.</p></div></a>
    </div>
  </div></section>

  <section class="stats mist" aria-label="In numbers"><div class="wrap">
    <div class="stat"><b>3.7<i>+</i></b><span>Years in SEO</span></div>
    <div class="stat"><b>16<i>+</i></b><span>Brands</span></div>
    <div class="stat"><b>4</b><span>Companies</span></div>
    <div class="stat"><b>4</b><span>AI engines tracked</span></div>
  </div></section>

  <section class="section"><div class="wrap">
    {head("Industries I", "work in", "Search, social and AI visibility, adapted to how each sector's buyers search.")}
    <div class="industries">{industry_cards}</div>
  </div></section>

  <section class="section mist"><div class="wrap">
    {head("How I", "work", "From the first audit to the monthly report.")}
    <ol class="steps">{"".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in C["PROCESS"])}</ol>
  </div></section>

  <section class="section"><div class="wrap">
    {head("Tools I", "use", "For audits, research, tracking and reporting.")}
    <div class="tools">{"".join(tool_card(*t) for t in C["TOOLS"][:C["HOME_TOOLS"]])}</div>
    <div class="actions"><a class="btn ghost" href="skills.html">All skills and tools</a></div>
  </div></section>

  <section class="section mist"><div class="wrap">
    {head("Where I've", "worked")}
    <div class="jobs">{home_jobs}</div>
    <div class="actions"><a class="btn ghost" href="about.html">More about me</a></div>
  </div></section>

{consult()}'''

# ---------------------------------------------------------------- about
timeline = "".join(
    f'<div class="job"><img src="{A}companies/{lg}.png" alt="{c}"><div><h3>{r}{"<span class=now>Now</span>" if cur else ""}</h3>'
    f'<p class="when" style="color:var(--ink);font-weight:600">{c}</p><ul>{"".join(f"<li>{b}</li>" for b in bs)}</ul></div><p class="when">{d}</p></div>'
    for r, c, lg, d, cur, bs in C["JOBS"])
facts = [("Currently", "AdLift Marketing"), ("Experience", "3.7+ years"), ("Education", "BCA, IGNOU (2023&ndash;2026)"),
         ("Based in", "Delhi, India"), ("Languages", "English and Hindi"), ("Phone", f'<a href="{PHONE_HREF}">{PHONE}</a>')]
about = pagehead("About", "About", "Om Gupta", "The person behind the rankings and the AI citations.", "portrait-suit.png") + f'''

  <section class="section"><div class="wrap bio">
    <div class="bio-photo"><div class="arc"><img src="{A}portrait.png" alt="Om Gupta" width="720" height="720"></div></div>
    <div class="bio-text">
      {head("Hi, I'm", "Om. People call me OMG.")}
      <p>I'm an SEO &amp; Content Strategist at AdLift Marketing with 3.7+ years of experience across agency and in-house teams.</p>
      <p>I have worked with brands across logistics SaaS, medical education, home finance, infrastructure and D2C, helping them grow organic visibility on Google and in AI search.</p>
      <p>My work covers technical SEO, content strategy, AI visibility (GEO / AEO), Google and Meta Ads, and reporting built on GA4, Search Console and Semrush data. I track how brands get cited across ChatGPT, Gemini, Perplexity and Google AI Overviews, then shape content so it earns those citations as well as rankings.</p>
      <blockquote>Good SEO is clear answers on a technically sound site, measured honestly. Rankings and citations follow.</blockquote>
      <dl class="facts">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)}</dl>
      <div class="actions"><a class="btn" href="contact.html">Get in touch</a><a class="btn ghost" href="../{PORTFOLIO}" download>Download portfolio (PDF)</a></div>
    </div>
  </div></section>

  <section class="stats mist" aria-label="In numbers"><div class="wrap">
    <div class="stat"><b>3.7<i>+</i></b><span>Years of experience</span></div>
    <div class="stat"><b>16<i>+</i></b><span>Brands worked with</span></div>
    <div class="stat"><b>4</b><span>Companies</span></div>
    <div class="stat"><b>4</b><span>AI engines tracked</span></div>
  </div></section>

  <section class="section"><div class="wrap">
    {head("Where I've", "worked", "Most recent first. Each role added a layer: technical audits and backlinks, social and Facebook ads, paid ads for D2C, then AI search.")}
    <div class="timeline">{timeline}</div>
  </div></section>

  <section class="section mist"><div class="wrap">
    <div class="grid2">
      <div>{head("My", "education")}<div class="mini card"><span class="tag">2023 &ndash; 2026</span><h3>Bachelor of Computer Applications</h3><p>Indira Gandhi National Open University (IGNOU)</p></div>
      <div class="mini card" style="margin-top:20px"><span class="tag">Languages</span><h3>English and Hindi</h3><p>Works bilingually with clients and teams.</p></div></div>
      <div>{head("How I approach", "SEO")}<div style="display:grid;gap:20px">{"".join(f'<div class="mini card"><h3>{t}</h3><p>{d}</p></div>' for _i, t, d in C["APPROACH"])}</div></div>
    </div>
  </div></section>

{consult()}'''

# ---------------------------------------------------------------- work
rank_cards = "".join(proof(f"rank-{k + 1}", pos(p), kw, f"&lsquo;{kw}&rsquo; ranks at position {p} on Google (US)") for k, (kw, p) in enumerate(C["RANKINGS"]))
aio_cards = "".join(proof(f"aio-{k + 1}", f'<span class="tag-pill">{tag}</span>', kw, f"&lsquo;{kw}&rsquo; {what} in the AI Overview") for k, (kw, what, tag) in enumerate(C["AIO"]))
viraj_rank = "".join(proof(f, pos(p, "Google"), kw, f"&lsquo;{kw}&rsquo;: Viraj ranks at position {p} on Google") for f, kw, p in C["VIRAJ_RANKINGS"])
viraj_aio = "".join(proof(f, '<span class="tag-pill">Listed first</span>', kw, f"&lsquo;{kw}&rsquo;: Google&rsquo;s AI Overview names Viraj Profiles first") for f, kw in C["VIRAJ_AIO"])
meta_rows = "".join(f"<tr><td>{c}</td><td>&#8377;{a}</td><td>{r}</td><td>&#8377;{cpr}</td></tr>" for c, a, r, cpr in C["META_TABLE"])


def social(aid, name, intro, goal, stats, prefix, alts, tinted):
    imgs = "".join(f'<img class="p{k + 1}" src="{A}work/{prefix}-{k + 1}.webp" alt="{a}" loading="lazy">' for k, a in enumerate(alts))
    return f'''  <section class="section case{" mist" if tinted else ""}" id="{aid}"><div class="wrap split">
    <div class="phones">{imgs}</div>
    <div>
      {head("Social media:", name)}
      <p>{intro}</p>
      <h3 style="margin:24px 0 8px;font-size:1.15rem">Social media objectives</h3>
      <p style="color:var(--muted)">{goal}</p>
      <h3 style="margin:24px 0 14px;font-size:1.15rem">Result</h3>
      {nums(stats)}
    </div>
  </div></section>'''


work = pagehead("Work", "Work &amp;", "Results", "Real client work across SEO, AI search, social media and Meta Ads, with the numbers and screenshots behind it.", "portrait.png") + f'''

  <section class="section"><div class="wrap">
    {head("Brands I've", "worked on", "Across logistics, finance, healthcare, education, infrastructure and D2C.")}
    <ul class="brands">{brands()}</ul>
  </div></section>

  <section class="section mist case" id="fareye"><div class="wrap">
    <div class="case-head"><div class="case-logo"><img src="{A}brands/fareye.png" alt="FarEye"></div><div><h2>FarEye: <b>SEO &amp; AI visibility</b></h2><p>FarEye is a logistics and last-mile delivery SaaS platform. At AdLift Marketing I lead SEO, content optimization and AI visibility (GEO / AEO) for the account.</p></div></div>
    <div class="split">
      <div class="card" style="padding:22px 26px"><ul class="ticks">{"".join(f"<li>{b}</li>" for b in C["FAREYE_WORK"])}</ul></div>
      <div>{nums(C["FAREYE_STATS"])}</div>
    </div>
    <div class="subhead"><h3>Page one of Google US</h3><p>FarEye pages ranking for routing and last-mile keywords.</p></div>
    <div class="proofs">{rank_cards}</div>
    <div class="subhead"><h3>Cited by Google's AI</h3><p>AEO keywords where Google's AI Overview cites or names FarEye.</p></div>
    <div class="proofs">{aio_cards}</div>
    <p class="source">Google US, checked 13 Nov 2026. Click any card to see the full screenshot.</p>
  </div></section>

  <section class="section case" id="viraj-profiles"><div class="wrap">
    <div class="case-head"><div class="case-logo"><img src="{A}brands/viraj.png" alt="Viraj Profiles"></div><div><h2>Viraj Profiles: <b>#1 on Google</b></h2><p>Viraj Profiles Pvt. Ltd. is an Indian stainless steel manufacturer. Its product pages for wire, fasteners and flanges rank first on Google, and Google's AI Overview names Viraj first among manufacturers.</p></div></div>
    {nums(C["VIRAJ_STATS"])}
    <div class="subhead"><h3>Number one on Google</h3><p>Viraj product pages in the top organic position for manufacturer searches.</p></div>
    <div class="proofs">{viraj_rank}</div>
    <div class="subhead"><h3>Named first by Google's AI</h3><p>Viraj Profiles is the first manufacturer listed, and viraj.com the first source cited.</p></div>
    <div class="proofs two">{viraj_aio}</div>
    <p class="source">Google search, India. Click any card to see the full screenshot.</p>
  </div></section>

  <section class="section mist case" id="meta-ads"><div class="wrap">
    <div class="split">
      <div>
        {head("Meta Ads:", "3,382 conversations at &#8377;5.49 each")}
        <h3 style="font-size:1.15rem">Challenge</h3>
        <p style="margin-top:6px;color:var(--muted)">Bring in a steady flow of enquiries by message at a low cost per conversation.</p>
        <h3 style="font-size:1.15rem;margin-top:22px">Approach</h3>
        <ul class="ticks" style="margin-top:6px">{"".join(f"<li>{b}</li>" for b in C["META_APPROACH"])}</ul>
        <p style="margin-top:16px;color:var(--muted)">Tools used: Instagram, Facebook, Meta Ads Manager, ChatGPT and Photoshop.</p>
      </div>
      <div>{nums(C["META_STATS"], " two")}<div class="ad"><img src="{A}work/meta-ad.webp" alt="A Sanddeep Bajaj Numero ad on Meta with a Book now button" loading="lazy"></div></div>
    </div>
    <div class="table-wrap"><table><thead><tr><th>Campaign</th><th>Amount spent</th><th>Results</th><th>Cost per result</th></tr></thead><tbody>{meta_rows}</tbody></table></div>
    <div class="grid2" style="margin-top:24px">
      <div class="mini card"><span class="tag">Best cost</span><p>One engagement campaign brought 520 conversations at &#8377;3.87 each.</p></div>
      <div class="mini card"><span class="tag">Highest volume</span><p>The call-team campaign brought 927 conversations at &#8377;4.99 each.</p></div>
    </div>
    <p class="source">Source: Meta Ads Manager, lifetime data for 14 campaigns (13 Oct 2023 &ndash; 13 Nov 2026). Total spend &#8377;18,992.</p>
  </div></section>

{social("sanddeep-bajaj", "Sanddeep Bajaj", "Sanddeep Bajaj is a numerology and Vastu Shastra trainer with 123K Instagram followers. I supported his Reel-led content, built around short educational videos with bold on-screen hooks.", "Reel-led content on numerology and Vastu, with clear hooks and on-screen text, to grow reach, build trust and bring in consultation enquiries.", C["SANDEEP_STATS"], "sandeep", ["A Reel titled Never make these 5 mistakes, 1.3M views", "The sanddeepbajajnumero Instagram profile with 123K followers", "A Reel titled Avoid these 6 bedroom mistakes, 3.4M views"], False)}

{social("dr-mradul-gupta", "Dr. Mradul Gupta", "Dr. Mradul Gupta is a Noida dentist focused on preventive care and smile makeovers. I built and ran the clinic&rsquo;s social media, from Hindi Reels to Facebook ads, to grow reach and patient awareness.", "End-to-end social media management, including content planning, Hindi Reel scripting and Facebook ad campaigns, to drive reach, engagement and brand growth.", C["MRADUL_STATS"], "mradul", ["A Hindi Reel about children sleeping with their mouth open, 15.9K views", "The drmradulguptadentist Instagram profile with 48.9K followers", "A dental Reel with 2.9M views"], True)}

{consult()}'''

# ---------------------------------------------------------------- skills
LV = C["LEVELS"]
skill_cards = "".join(
    f'<article class="skill card" id="{k}"><h3>{t}</h3><ul>{"".join(f"<li><span>{n}</span><span class={chr(34)}lvl l{l}{chr(34)}>{LV[l]}</span></li>" for n, l in items)}</ul></article>'
    for k, _i, t, items in C["SKILL_CATS"])
skill_cards += f'<article class="skill card wide" id="ads"><h3>Paid Ads</h3><ul>{"".join(f"<li><span>{n}</span><span class={chr(34)}lvl l{l}{chr(34)}>{LV[l]}</span></li>" for n, l in C["PAID_ADS"])}</ul></article>'
skills = pagehead("Skills", "Skills &amp;", "Expertise", "SEO, local SEO, SMO, social media marketing and AI search: the work I do day to day, and how deep I go in each.", "portrait-suit.png") + f'''

  <section class="section"><div class="wrap">
    {head("What I", "do", "Each area, and how deep I go in it.")}
    <div class="grid3">{skill_cards}</div>
  </div></section>

  <section class="section mist"><div class="wrap">
    {head("Tools of", "the trade", "What I use to audit, optimize and measure search performance.")}
    <div class="tools">{"".join(tool_card(*t) for t in C["TOOLS"])}</div>
    <p class="also">Also: Bing Webmaster Tools</p>
  </div></section>

  <section class="section"><div class="wrap">
    {head("Industries I've", "worked in")}
    <div class="chips">{"".join(f"<span>{n}</span>" for n, _ in C["INDUSTRIES"])}</div>
  </div></section>

{consult()}'''

# ---------------------------------------------------------------- contact
info = [("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'), ("Phone", f'<a href="{PHONE_HREF}">{PHONE}</a>'), ("Location", "Delhi, India"),
        ("Time zone", "IST (UTC+5:30)"), ("Languages", "English and Hindi")]
contact = pagehead("Contact", "Get in", "touch", "Have a project in mind or want a second opinion on your SEO? Send a message and I'll reply by email.") + f'''

  <section class="section"><div class="wrap contact">
    <div>
      {head("Contact", "details")}
      <dl class="info">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in info)}</dl>
    </div>
    <form id="contact-form" class="card" novalidate>
      <h2>Send a message</h2>
      <label>Name<input id="name" name="name" autocomplete="name" placeholder="Your name" required></label>
      <label>Email<input id="email" name="email" type="email" autocomplete="email" placeholder="you@company.com" required></label>
      <fieldset class="full"><legend>I need help with</legend><div class="topics">{"".join(f'<label><input type="checkbox" name="topic" value="{t}">{t}</label>' for t in C["HELP_TOPICS"])}</div></fieldset>
      <label class="full">Subject<input id="subject" name="subject" placeholder="SEO audit, local SEO, social media, AI visibility" required></label>
      <label class="full">Message<textarea id="message" name="message" placeholder="Your site, your goals, and what's not working yet" required></textarea></label>
      <button class="btn" type="submit">Send message</button>
      <p class="note" aria-live="polite"></p>
    </form>
  </div></section>

  <section class="section mist"><div class="wrap">
    {head("What happens", "next")}
    <ol class="steps" style="grid-template-columns:repeat(3,minmax(0,1fr))">{"".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in C["NEXT_STEPS"])}</ol>
  </div></section>

  <section class="section"><div class="wrap">
    {head("Before you", "write")}
    <div class="faq">{"".join(f'<details{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(C["FAQ"]))}</div>
  </div></section>'''

PAGES = [
    ("index.html", "Om Gupta | SEO & Content Strategist", "Om Gupta is an SEO & Content Strategist in Delhi helping brands get found on Google, cited by AI search and seen on social.", home, True),
    ("about.html", "About | Om Gupta", "Background, experience and approach of Om Gupta, SEO & Content Strategist in Delhi.", about, True),
    ("work.html", "Work & Results | Om Gupta", "Case studies from Om Gupta: FarEye and Viraj Profiles SEO and AI Overview results, Meta Ads and social media growth.", work, True),
    ("skills.html", "Skills & Expertise | Om Gupta", "SEO, local SEO, SMO, social media marketing, AI visibility and the tools Om Gupta uses.", skills, True),
    ("contact.html", "Contact | Om Gupta", "Get in touch with Om Gupta about SEO, local SEO, social media or AI visibility.", contact, False),
]
for f, t, d, b, s in PAGES:
    (OUT / f).write_text(layout(f, t, d, b, s))
print("built preview:", ", ".join(p[0] for p in PAGES))
