#!/usr/bin/env python3
"""Generates the static site in ../site. Plain HTML output, no runtime build step needed.
Run: python3 tools/build.py"""
import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://elderworldstudio.com"
STUDIO = "Elder World Studio Inc"
EMAIL = "annaews@agentmail.to"
# Public correspondence mailbox (not a registered-office or filings change).
PUBLIC_MAILING = "800 N King Street, Suite 304-3191, Wilmington, DE 19801"
EFFECTIVE = "October 8, 2026"
# Attribution (see /workspace/marketing/attribution.md): outbound store links from our own site carry utm_source=website.
def utm(url, campaign, source="website", medium="site", content=None):
    q = f"utm_source={source}&utm_medium={medium}&utm_campaign={campaign}" + (f"&utm_content={content}" if content else "")
    return url + ("&" if "?" in url else "?") + q
def play_ref(url, campaign, source="website", medium="site"):
    from urllib.parse import quote
    return url + "&referrer=" + quote(f"utm_source={source}&utm_medium={medium}&utm_campaign={campaign}", safe="")
PLAY_SW = play_ref("https://play.google.com/store/apps/details?id=com.elderworlds.starwayfarer", "star-wayfarer")
PLAY_ASTRO = play_ref("https://play.google.com/store/apps/details?id=com.elderworldstudio.astrododge", "astro-dodge")
PLAY_TEST_ASTRO = "https://play.google.com/apps/testing/com.elderworldstudio.astrododge"
PLAY_TEST_STACK = "https://play.google.com/apps/testing/com.elderworldstudio.stacktower"
EWS_TESTERS_GROUP = "https://groups.google.com/g/ews_testers"
EWS_TESTERS_EMAIL = "ews_testers@googlegroups.com"
STEAM_OMNI = utm("https://store.steampowered.com/app/4121760/", "omnivael")
STEAM_COTR = utm("https://store.steampowered.com/app/2559510/", "chronicles")

def page(path, title, desc, body, canonical, current="", noindex=False, abs_urls=False, extra_head=""):
    depth = path.count("/")  # e.g. "privacy-policy/index.html" -> 1
    P = "/" if abs_urls else "../" * depth
    nav = [("index.html", "Home", "home"), ("services/index.html", "Products", "products"),
           ("games/index.html", "Games", "games"), ("merch/index.html", "Merch", "merch"),
           ("blog/index.html", "Blog", "blog"), ("devlogs/index.html", "Devlogs", "devlogs"),
           ("contact/index.html", "Contact", "contact")]
    navhtml = "".join(f'<a href="{P}{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for h, t, k in nav)
    navhtml += f'<a class="nav-cta" href="{P}demo/index.html"{" aria-current=\"page\"" if current == "demo" else ""}>Free demo</a>'
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow">'
    footer = (
        f'<a href="{P}services/index.html">Products</a>'
        f'<a href="{P}pos/index.html">Elder POS</a>'
        f'<a href="{P}kiosk/index.html">Kiosk OS</a>'
        f'<a href="{P}websites/index.html">Websites</a>'
        f'<a href="{P}build/index.html">Web builder</a>'
        f'<a href="{P}ai-receptionist/index.html">AI receptionist</a>'
        f'<a href="{P}agent-os/index.html">Agent OS</a>'
        f'<a href="{P}custom-software/index.html">Custom software</a>'
        f'<a href="{P}demo/index.html">Free demo</a>'
        f'<a href="{P}games/index.html">Games</a>'
        f'<a href="{P}devlogs/index.html">Devlogs</a>'
        f'<a href="{P}testers/index.html">Testers</a>'
        f'<a href="{P}merch/index.html">Merch</a>'
        f'<a href="{P}contact/index.html">Contact</a>'
        f'<a href="{P}privacy-policy/index.html">Privacy Policy</a>'
        f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    )
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{DOMAIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="{P}assets/img/brand/ews-mark.svg?v=4">
<link rel="icon" type="image/png" sizes="32x32" href="{P}favicon.png?v=4">
<link rel="apple-touch-icon" href="{P}apple-touch-icon.png?v=4">
<meta name="theme-color" content="#0A0614">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{STUDIO}">
<meta property="og:url" content="{DOMAIN}{canonical}">
<meta property="og:image" content="{DOMAIN}/assets/img/brand/ews-og.png?v=4">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/brand/ews-og.png?v=4">
<link rel="preload" href="{P}assets/fonts/michroma.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{P}assets/css/site.css?v=8">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9120677014955697" crossorigin="anonymous"></script>
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap">
  <div class="header-bar">
  <a class="brand" href="{P}index.html"><img src="{P}assets/img/brand/ews-mark.svg?v=4" width="36" height="36" alt=""><span>{STUDIO}</span></a>
  <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><span class="nav-toggle-bars" aria-hidden="true"></span><span class="nav-toggle-text">Menu</span></button>
  </div>
  <nav id="site-nav" class="nav" aria-label="Main">{navhtml}</nav>
 </div>
</header>
<main id="main">
{body.replace("{P}", P)}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div>&copy; 2026 {STUDIO}. All rights reserved.<br>{PUBLIC_MAILING}</div>
  <nav aria-label="Footer">{footer}</nav>
 </div>
</footer>
<script src="{P}assets/js/nav.js?v=1" defer></script>
<noscript><style>@media (max-width:899px){{.nav{{display:flex!important;flex-direction:column;width:100%}}.nav-toggle{{display:none!important}}}}</style></noscript>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

def yt_embed(video_id=None, playlist=None, title="Product demo"):
    if video_id:
        src = f"https://www.youtube-nocookie.com/embed/{video_id}"
        if playlist:
            src += f"?list={playlist}"
    else:
        src = f"https://www.youtube-nocookie.com/embed/videoseries?list={playlist}"
    pl = (f'<p class="meta"><a class="link" href="https://www.youtube.com/playlist?list={playlist}" rel="noopener">Watch the playlist on YouTube</a></p>'
          if playlist else "")
    return (
        f'<div class="embed"><iframe src="{src}" title="{title}" loading="lazy" '
        f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
        f'allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>{pl}'
    )

def demo_cta(type_value, label="Request a free demo"):
    from urllib.parse import quote
    return f'<p><a class="btn btn-primary" href="{{P}}demo/index.html?type={quote(type_value)}#request">{label}</a></p>'

TAKE_IT = "Already have hosting? Take it with you: $99 one time. We hand over your finished site files with an upload guide, or upload it to your host for you. No monthly fee; edits and support not included."
TAKE_IT_LINE = f'<p class="meta take-it">{TAKE_IT}</p>'
TAKE_IT_FAQ = f""" <h2>FAQ</h2>
 <div class="panel" id="faq-take-it"><h3 class="card-title">Take it with you</h3>
  <p>{TAKE_IT}</p></div>"""

HOME = f"""
<section class="hero">
 <div class="wrap">
  <img class="logo" src="{{P}}assets/img/brand/ews-mark.svg?v=4" width="256" height="256" alt="Elder World Studio logo">
  <h1>AI websites, receptionists and shop systems for local businesses</h1>
  <p>Elder World Studio is a Memphis tech studio. We help local shops get found, answer every customer and run the counter, with websites our AI designs just for you, AI phone receptionists, and point-of-sale and kiosk systems.</p>
  <div class="btns"><a class="btn btn-primary" href="{{P}}build/index.html">See the web builder</a><a class="btn btn-ghost" href="{{P}}demo/index.html#request">Get a free demo</a></div>
 </div>
</section>

<section class="block" id="services">
 <div class="wrap">
  <div class="center"><h2>What we do for local businesses</h2><p class="lead">Flat prices, real people in Memphis, and a free demo before you decide.</p></div>
  <div class="grid cards services-grid">
   <article class="panel"><h3 class="card-title">AI web builder</h3><p>A site designed for your business from your own description, logo and photos. Not a template. From $349 setup + $19/mo, with $249 Starter setup for the first 10 shops (enter MEMPHIS249).</p><a class="link" href="{{P}}websites/index.html">See website plans &rarr;</a></article>
   <article class="panel"><h3 class="card-title">POS systems</h3><p>Point-of-sale setups for counters, bars and shops, sized to how you actually ring up sales. Ask for a quote.</p><a class="link" href="{{P}}pos/index.html">See Elder POS &rarr;</a></article>
   <article class="panel"><h3 class="card-title">Kiosks</h3><p>Self-order and check-in kiosks that cut lines and free up your staff. Ask for a quote.</p><a class="link" href="{{P}}kiosk/index.html">See Kiosk OS &rarr;</a></article>
   <article class="panel"><h3 class="card-title">AI receptionist &amp; Agent OS</h3><p>An AI receptionist that answers your phone, takes messages and books customers, built on our own agent platform.</p><a class="link" href="{{P}}ai-receptionist/index.html">See the receptionist &rarr;</a></article>
   <article class="panel"><h3 class="card-title">Asset packs</h3><p>Game-ready 3D asset packs for developers on the Unity Asset Store.</p><a class="link" href="#tools">See asset packs &rarr;</a></article>
   <article class="panel"><h3 class="card-title">Merch</h3><p>Elder World Studio shirts and gear.</p><a class="link" href="{{P}}merch/index.html">Shop merch &rarr;</a></article>
  </div>
 </div>
</section>

<section class="block" id="in-action">
 <div class="wrap">
  <div class="center"><h2>See it in action</h2><p class="lead">Watch short demos of Agent OS and Kiosk OS.</p></div>
  <div class="grid two">
   <div>
    <h3 class="card-title">Agent OS</h3>
    {yt_embed("_2jDV6lu-2k", title="Agent OS demo")}
    <p class="meta"><a class="link" href="{{P}}agent-os/index.html" title="Agent OS">See Agent OS &rarr;</a></p>
   </div>
   <div>
    <h3 class="card-title">Kiosk OS</h3>
    {yt_embed("iNfnsQ5NIK0", "PLCT7Yo3HThzs", "EWS Kiosk OS demo")}
    <p class="meta"><a class="link" href="{{P}}kiosk/index.html" title="Kiosk OS">See Kiosk OS &rarr;</a></p>
   </div>
  </div>
 </div>
</section>

<section class="block alt" id="tools">
 <div class="wrap grid two">
  <div>
   <h2>Game Asset Packs</h2>
   <p class="lead">We publish game-ready assets on the Unity Asset Store as <strong>Elder Worlds Publishing</strong>, built from the same pipeline we use for our own games.</p>
   <div class="panel">
    <span class="tag live">Available now &middot; $9.99</span>
    <h3><a href="{{P}}products/medieval-village-props/index.html">Medieval Village Props</a></h3>
    <p>A pack of medieval village and market props: barrels, baskets, bread, bottles, crates, tools and more, with modular crate and liquid fills.</p>
    <p class="meta"><a class="link" href="{{P}}products/medieval-village-props/index.html">See the pack &rarr;</a></p>
   </div>
  </div>
  <img src="{{P}}assets/img/medieval-village-props.jpg" width="1200" height="800" alt="Renders of props from the Medieval Village Props pack: a barrel, basket, bread, bottle, barrel tap and axe" loading="lazy" style="border-radius:16px;border:1px solid var(--line)">
 </div>
</section>

<section class="block" id="games">
 <div class="wrap">
  <div class="center"><h2>Our Games</h2><p class="lead">Where our studio started, and still builds. <a class="link" href="{{P}}games/index.html">See all our games</a></p></div>
  <div class="grid cards">
   <article class="card">
    <img class="thumb" src="{{P}}assets/img/star-wayfarer.jpg" width="1024" height="576" alt="Star Wayfarer title screen with a starship in space" loading="lazy">
    <div class="body">
     <span class="tag live">Out now on Google Play</span>
     <h3>Star Wayfarer</h3>
     <p>An open space adventure built for mobile. Fly, trade, mine and fight across the stars, walk your own ship, land on planets, and build your crew, fleet and empire. Free to play, with no pay-to-win.</p>
     <div class="actions"><a class="btn btn-primary" href="{PLAY_SW}" rel="noopener">Get it on Google Play</a><a class="link" href="{{P}}star-wayfarer/privacy/index.html">Privacy</a></div>
    </div>
   </article>
   <article class="card">
    <img class="thumb" src="{{P}}assets/img/omnivael.jpg" width="920" height="430" alt="Omnivael: Wayfarers Life key art over a medieval village" loading="lazy">
    <div class="body">
     <span class="tag soon">Early Access &middot; Nov 2026</span>
     <h3>Omnivael: Wayfarers Life</h3>
     <p>&ldquo;No Chosen One. No war to win. Just a world to live in.&rdquo; A living sandbox RPG where your legacy unfolds through trade, exploration, relationships and time itself, in a medieval frontier whose economy runs on its people. Coming to Steam Early Access.</p>
     <div class="actions"><a class="btn btn-primary" href="{STEAM_OMNI}" rel="noopener">View on Steam</a></div>
    </div>
   </article>
   <article class="card">
    <img class="thumb" src="{{P}}assets/img/chronicles-of-the-realm.jpg" width="1024" height="576" alt="Chronicles of the Realm: fighting slimes in a torch-lit cave arena" loading="lazy">
    <div class="body">
     <span class="tag soon">Free &middot; Coming to Steam</span>
     <h3>Chronicles of the Realm</h3>
     <p>A free first-person dungeon game set in the world of Omnivael, coming to Steam. Take up sword and shield, survive wave after wave of slimes and goblins in a torch-lit cave, and pick a boon between waves.</p>
     <div class="actions"><a class="btn btn-primary" href="{STEAM_COTR}" rel="noopener">View on Steam</a></div>
    </div>
   </article>
  </div>
 </div>
</section>

<section class="block" id="about">
 <div class="wrap grid two">
  <div>
   <h2>About Elder World Studio</h2>
   <p class="lead">Elder World Studio began in Memphis making games, and building our own AI tools to solve hard problems along the way.</p>
   <p class="lead">Today we put those tools to work for local businesses: websites, AI receptionists and shop systems, with the same care we put into our game worlds.</p>
  </div>
  <div class="panel center">
   <h3>Join Our Journey</h3>
   <p>Questions, feedback, bug reports or business enquiries? We read every message.</p>
   <a class="btn btn-primary" href="{{P}}contact/index.html">Contact Us</a>
  </div>
  <div class="panel center">
   <h3>Need a Website or AI Tool?</h3>
   <p>We build websites, AI assistants, automations and custom software for local businesses. We start with a free demo.</p>
   <a class="btn btn-primary" href="{{P}}services/index.html">See Products</a>
  </div>
 </div>
</section>
"""

CONTACT = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Contact</h1><p class="meta">{STUDIO}</p></div>
 <div class="grid contact-grid">
  <div class="panel">
   <h2 class="card-title">Email</h2>
   <p>For player support, bug reports, privacy requests and business enquiries, email us:</p>
   <p class="email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <p class="meta">Please include the game name and your device or platform for support requests.</p>
  </div>
  <div class="panel">
   <h2 class="card-title">Websites, AI tools &amp; software</h2>
   <p>Want us to build something for your business? Tell us about it on our <a class="link" href="{{P}}demo/index.html#request">free demo form</a> and we&rsquo;ll start with a working demo.</p>
  </div>
  <div class="panel">
   <h2 class="card-title">Privacy &amp; data requests</h2>
   <p>To ask what data we hold about you or to have it deleted, email us with the subject &ldquo;Privacy request&rdquo;. Details are in our <a href="{{P}}privacy-policy/index.html">Privacy Policy</a>.</p>
  </div>
  <div class="panel">
   <h2 class="card-title">Find our games</h2>
   <p><a class="link" href="{PLAY_SW}" rel="noopener">Star Wayfarer: out now on Google Play</a><br>
   <a class="link" href="{STEAM_OMNI}" rel="noopener">Omnivael: Wayfarers Life on Steam</a><br>
   <a class="link" href="{STEAM_COTR}" rel="noopener">Chronicles of the Realm on Steam</a></p>
  </div>
 </div>
</div></div>
"""

POLICY = f"""
<div class="page"><div class="wrap">
 <div class="page-head">
  <h1>Privacy Policy</h1>
  <p class="meta">{STUDIO} &middot; Effective date: {EFFECTIVE} &middot; Last updated: October 9, 2026</p>
 </div>
 <article class="prose">
  <div class="summary">
   <strong>The short version</strong>
   <ul>
    <li>Our games do <strong>not</strong> collect, share or sell any personal data, and we receive no data from them.</li>
    <li>There are no accounts, no ads and no in-app purchases in our games, and no tracking or analytics SDKs of our own (see <a href="#third-parties">section 7</a> for the limited technical data the Unity engine itself may send on PC).</li>
    <li>Your save games and settings are stored only on your own device. We can&rsquo;t see them.</li>
    <li>Star Wayfarer for Android does not even request the Internet permission, so it cannot send data anywhere.</li>
    <li>If you email us, we use your email address only to reply. Ask us any time and we&rsquo;ll delete it.</li>
   </ul>
  </div>

  <nav class="toc" aria-label="Contents"><strong>Contents</strong>
   <ol>
    <li><a href="#who-we-are">Who we are</a></li>
    <li><a href="#scope">What this policy covers</a></li>
    <li><a href="#data-on-device">Data stored on your device</a></li>
    <li><a href="#data-we-collect">Data we collect</a></li>
    <li><a href="#use">How we use information</a></li>
    <li><a href="#sharing">Sharing and selling</a></li>
    <li><a href="#third-parties">Third-party platforms and services</a></li>
    <li><a href="#retention">Retention and deletion</a></li>
    <li><a href="#security">Security</a></li>
    <li><a href="#children">Children</a></li>
    <li><a href="#rights">Your rights</a></li>
    <li><a href="#star-wayfarer">Star Wayfarer (Android)</a></li>
    <li><a href="#omnivael">Omnivael: Wayfarers Life (PC)</a></li>
    <li><a href="#chronicles">Chronicles of the Realm (PC)</a></li>
    <li><a href="#changes">Changes to this policy</a></li>
    <li><a href="#contact">Contact us</a></li>
   </ol>
  </nav>

  <h2 id="who-we-are">1. Who we are</h2>
  <p>This Privacy Policy is published by <strong>{STUDIO}</strong> (&ldquo;Elder World Studio&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;), the developer of the games listed below. On Google Play and Steam our developer name may appear as &ldquo;Elder World Studio&rdquo; or &ldquo;Elder World Studio Inc&rdquo;; these all refer to us. Our Unity Asset Store publisher name is &ldquo;Elder Worlds Publishing&rdquo;.</p>
  <p>You can contact us about privacy at any time at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

  <h2 id="scope">2. What this policy covers</h2>
  <p>This policy applies to:</p>
  <ul>
   <li><strong>Star Wayfarer</strong> for Android, distributed on Google Play (package name <code>com.elderworlds.starwayfarer</code>);</li>
   <li><strong>Omnivael: Wayfarers Life</strong> for PC, distributed on Steam;</li>
   <li><strong>Chronicles of the Realm</strong> for PC, distributed on Steam;</li>
   <li>our Unity Asset Store packages published as Elder Worlds Publishing; and</li>
   <li>this website, elderworldstudio.com.</li>
  </ul>
  <p>Together these are our &ldquo;Services&rdquo;. Game-specific details are in sections 12 to 14.</p>

  <h2 id="data-on-device">3. Data stored on your device</h2>
  <p>To work, our games save some information <strong>locally on your device</strong>, in the game&rsquo;s own private storage:</p>
  <ul>
   <li><strong>Save games</strong> (for example autosave and save slots), which contain your game progress and the in-game choices you make;</li>
   <li><strong>Your character&rsquo;s name</strong>, if you type one during character creation (it is only used inside the game);</li>
   <li><strong>Settings</strong> such as volume, graphics quality, control preferences and whether tutorials are shown; and</li>
   <li><strong>Local scores</strong>, such as a best score.</li>
  </ul>
  <p>This information never leaves your device through our games. It is not sent to us or to anyone else, and we have no access to it.</p>

  <h2 id="data-we-collect">4. Data we collect</h2>
  <h3>From our games</h3>
  <p><strong>None.</strong> Our games do not collect or transmit personal or sensitive information. They do not access your contacts, location, photos, files, camera, microphone, phone number, accounts, advertising ID or other device identifiers, and they do not ask for permissions to do so. They contain no advertising, analytics, crash-reporting or tracking SDKs of our own, no in-app purchases and no user accounts. Unity&rsquo;s own analytics services are turned off; the only exception is the engine-level hardware statistics described in <a href="#third-parties">section 7</a>, which can apply to our PC games and which we never receive.</p>
  <h3>When you contact us</h3>
  <p>If you email us, we receive your email address, your name if you include it, and whatever you choose to write (for example a bug report). We use this only to reply and help you.</p>
  <h3>This website</h3>
  <p>This website is a static site. It uses no cookies, no analytics and no advertising, and its fonts and images are served from this site itself. Like any website, our hosting provider automatically processes basic technical request data (such as IP address, browser type and the page requested) in order to deliver pages and protect the site from abuse. We do not use this data to identify or track you. If you use the request form on our <a href="{{P}}demo/index.html">demo page</a> or the reserve form on <a href="{{P}}build/index.html">/build/</a>, the details you enter (name, email, optional phone, business, and your message) are emailed to us and used only to reply to your request; the form uses Cloudflare Turnstile to block spam. Ask us any time and we&rsquo;ll delete it.</p>

  <h2 id="use">5. How we use information</h2>
  <ul>
   <li>Data stored on your device is used only by the game on that device, to save your progress and settings.</li>
   <li>Emails you send us are used only to respond to you, fix problems you report and improve our games.</li>
  </ul>
  <p>We do not use any information for advertising, profiling or automated decision-making.</p>

  <h2 id="sharing">6. Sharing and selling</h2>
  <p>We do <strong>not</strong> sell, rent or trade personal information, and we do not share it with third parties. No mobile information will be shared with third parties/affiliates for marketing/promotional purposes. All the above categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties. The only exception is if we are required to disclose information by law, such as in response to a valid legal request.</p>

  <h2 id="third-parties">7. Third-party platforms and services</h2>
  <p>Our games are distributed through, and built with, the third-party services below. These companies act independently and handle data under their own privacy policies. We do not receive your personal data from them.</p>
  <ul>
   <li><strong>Google Play</strong> (Google LLC) distributes Star Wayfarer and handles your Google account, downloads and updates. See the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>. Star Wayfarer does not use Google Play Games services, Google sign-in, AdMob or Firebase.</li>
   <li><strong>Steam</strong> (Valve Corporation) distributes our PC games and handles your Steam account, purchases and downloads. See the <a href="https://store.steampowered.com/privacy_agreement/" rel="noopener">Valve Privacy Policy</a>. Our games do not currently integrate the Steamworks SDK (no achievements, cloud saves or Steam account data inside the game).</li>
   <li><strong>Unity</strong> (Unity Technologies) is the game engine our games are built with. Unity&rsquo;s optional online services (Unity Analytics, Unity Ads, In-App Purchasing and Cloud Diagnostics/crash reporting) are <strong>turned off</strong> in all of our games. On PC, the Unity engine itself may send limited, non-identifying technical information about your hardware and software (such as operating system, graphics card and engine version) to Unity. Star Wayfarer for Android has no Internet permission, so the engine cannot send anything from it. See the <a href="https://unity.com/legal/privacy-policy" rel="noopener">Unity Privacy Policy</a>.</li>
   <li><strong>Unity Asset Store</strong>: purchases of our asset packages are processed by Unity. We do not receive your payment details. See the <a href="https://unity.com/legal/privacy-policy" rel="noopener">Unity Privacy Policy</a>.</li>
  </ul>

  <h3 id="sms">Text messages (SMS)</h3>
  <p>If you tick the optional SMS consent checkbox on our demo or web-builder form, we may text the phone number you gave us about that request only (for example to confirm we received it or to schedule your demo). Message frequency varies (up to 4 messages per request). Message and data rates may apply. Reply STOP to opt out at any time and HELP for help. Texts are sent through our SMS provider (Twilio Inc.), which processes your number only to deliver messages. <strong>No mobile information will be shared with third parties/affiliates for marketing/promotional purposes. All the above categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties.</strong> See our <a href="{{P}}sms-terms/index.html">SMS Terms</a>.</p>

  <h2 id="retention">8. Retention and deletion</h2>
  <ul>
   <li><strong>On-device game data</strong> stays on your device until you delete it. You can delete it at any time by uninstalling the game. On Android you can also go to <em>Settings &rarr; Apps &rarr; Star Wayfarer &rarr; Storage &rarr; Clear storage</em>. On Windows, uninstall the game in Steam and delete its folder under <code>%USERPROFILE%\\AppData\\LocalLow\\Elder Worlds Studio\\</code> (settings are kept under <code>HKEY_CURRENT_USER\\Software\\Elder Worlds Studio\\</code>).</li>
   <li><strong>Emails</strong> are kept only as long as needed to handle your request, and no longer than 24 months after our last exchange, unless the law requires otherwise.</li>
   <li><strong>To request deletion</strong> of any information we hold about you, email <a href="mailto:{EMAIL}?subject=Privacy%20request">{EMAIL}</a> with the subject &ldquo;Privacy request&rdquo;. We will confirm and delete it within 30 days. Because our games have no accounts and collect no data, there is no game account or server data to delete.</li>
  </ul>

  <h2 id="security">9. Security</h2>
  <p>Our games keep your data on your device, in storage that is private to the game, and do not send it over the network. Emails are kept in a password-protected business email account that only authorized studio staff can access. No method of storage or transmission is completely secure, but we take reasonable measures to protect the information we hold.</p>

  <h2 id="children">10. Children</h2>
  <p>Our Services are not directed at children under 13, and we do not knowingly collect personal information from anyone, including children. Our games collect no personal information from any player. If you believe a child has sent us personal information by email, contact us and we will delete it promptly.</p>

  <h2 id="rights">11. Your rights</h2>
  <p>Depending on where you live (for example in the European Economic Area, the United Kingdom or California), you may have the right to access, correct, delete or obtain a copy of your personal information, to object to or restrict its processing, and to complain to a data protection authority. Since our games collect no personal data, these rights mainly apply to emails you send us. To exercise any of them, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We will not discriminate against you for exercising your rights. We do not sell or share personal information as defined by California law.</p>

  <h2 id="star-wayfarer">12. Star Wayfarer (Android)</h2>
  <div class="table-wrap"><table>
   <tr><th>App</th><td>Star Wayfarer, package <code>com.elderworlds.starwayfarer</code>, on Google Play</td></tr>
   <tr><th>Developer</th><td>{STUDIO} (shown as &ldquo;Elder World Studio&rdquo;)</td></tr>
   <tr><th>Personal or sensitive data collected</th><td>None</td></tr>
   <tr><th>Data shared with third parties</th><td>None</td></tr>
   <tr><th>Android permissions</th><td>No dangerous or network permissions. The app does <strong>not</strong> request Internet, location, camera, microphone, contacts, storage, phone or notification permissions.</td></tr>
   <tr><th>Stored on your device only</th><td>Save games (autosave and save slots), your character&rsquo;s name, game settings and control preferences</td></tr>
   <tr><th>Ads, analytics, crash reporting</th><td>None</td></tr>
   <tr><th>In-app purchases and accounts</th><td>None</td></tr>
   <tr><th>How to delete your data</th><td>Uninstall the app, or use Settings &rarr; Apps &rarr; Star Wayfarer &rarr; Storage &rarr; Clear storage</td></tr>
  </table></div>
  <p>If a future version of Star Wayfarer adds online features, purchases, ads or analytics, we will update this policy and the app&rsquo;s Google Play Data safety section before that version is released.</p>

  <h2 id="omnivael">13. Omnivael: Wayfarers Life (PC)</h2>
  <p>Omnivael: Wayfarers Life collects no personal data and contains no ads, accounts, online features or analytics SDKs of our own (see section 7 for the Unity engine&rsquo;s hardware statistics on PC). Save games (three manual slots and an autosave) and settings are stored locally on your computer. Steam handles distribution as described in section 7.</p>

  <h2 id="chronicles">14. Chronicles of the Realm (PC)</h2>
  <p>Chronicles of the Realm collects no personal data and contains no ads, accounts, online features or analytics SDKs of our own (see section 7 for the Unity engine&rsquo;s hardware statistics on PC). Your settings and best score are stored locally on your computer. Steam handles distribution as described in section 7.</p>

  <h2 id="changes">15. Changes to this policy</h2>
  <p>We may update this policy from time to time, for example when we release a new game or add a feature. We will post the updated policy on this page and change the &ldquo;Last updated&rdquo; date at the top. If a change affects how any of our games handle your data, we will update this policy before that change is released.</p>

  <h2 id="contact">16. Contact us</h2>
  <p>If you have any questions about this Privacy Policy or want to make a privacy request, contact:</p>
  <p><strong>{STUDIO}</strong><br>Public mailing address: {PUBLIC_MAILING}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Website: <a href="{DOMAIN}/">elderworldstudio.com</a></p>
 </article>
</div></div>
"""

NOTFOUND = """
<section class="nf"><div class="wrap">
 <h1 style="color:var(--accent)">Page not found</h1>
 <p class="lead" style="margin:0 auto 24px">The page you were looking for doesn&rsquo;t exist or has moved.</p>
 <div class="btns"><a class="btn btn-primary" href="/">Go to the home page</a><a class="btn btn-ghost" href="/privacy-policy/">Privacy Policy</a></div>
</div></section>
"""

PDESC = f"Privacy Policy for {STUDIO} and its games, including Star Wayfarer on Google Play: what data our games store, collect and share (none), retention, deletion and contact."
HOME_LD = """<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "Organization", "@id": "https://elderworldstudio.com/#org", "name": "Elder World Studio Inc", "url": "https://elderworldstudio.com/", "logo": "https://elderworldstudio.com/assets/img/brand/ews-og.png", "email": "annaews@agentmail.to", "address": {"@type": "PostalAddress", "streetAddress": "800 N King Street, Suite 304-3191", "addressLocality": "Wilmington", "addressRegion": "DE", "postalCode": "19801", "addressCountry": "US"}}, {"@type": "LocalBusiness", "@id": "https://elderworldstudio.com/#business", "name": "Elder World Studio", "url": "https://elderworldstudio.com/", "image": "https://elderworldstudio.com/assets/img/brand/ews-og.png", "email": "annaews@agentmail.to", "priceRange": "$$", "address": {"@type": "PostalAddress", "streetAddress": "800 N King Street, Suite 304-3191", "addressLocality": "Wilmington", "addressRegion": "DE", "postalCode": "19801", "addressCountry": "US"}, "areaServed": {"@type": "City", "name": "Memphis"}, "parentOrganization": {"@id": "https://elderworldstudio.com/#org"}}]}</script>"""
page("index.html", f"{STUDIO} | AI Websites, Receptionists and Shop Systems for Local Businesses in Memphis", "Elder World Studio in Memphis, TN builds AI websites, AI receptionists and point-of-sale and kiosk systems for local businesses. AI-designed sites from $349 setup.", HOME, "/", "home", extra_head=HOME_LD)
page("contact/index.html", f"Contact | {STUDIO}", f"Contact {STUDIO} for support, privacy requests and business enquiries.", CONTACT, "/contact/", "contact")
for p in ["privacy-policy/index.html", "privacy/index.html", "privacy-policy.html", "privacy.html", "star-wayfarer/privacy/index.html", "star-wayfarer/privacy-policy/index.html"]:
    page(p, f"Privacy Policy | {STUDIO}", PDESC, POLICY, "/privacy-policy/", "privacy")

LEAD_FORM = f"""
 <div id="form-status" class="panel" hidden style="margin-bottom:16px"></div>
 <form class="panel lead-form" method="post" action="/api/lead">
  <input type="hidden" name="return_to" value="/demo/">
  <label>Your name *<input name="name" required maxlength="100" autocomplete="name"></label>
  <label>Email *<input name="email" type="email" required maxlength="200" autocomplete="email"></label>
  <label>Phone (optional)<input name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
  <label>Business name *<input name="business" required maxlength="150" autocomplete="organization"></label>
  <label>What do you need? *<select name="type" required><option>Website</option><option>Take it with you</option><option>POS</option><option>Kiosk</option><option>AI receptionist</option><option>Agent OS</option><option>AI tool</option><option>Custom software</option><option selected>Not sure</option></select></label>
  <label>Tell us about it *<textarea name="description" required maxlength="4000" rows="6" placeholder="What does your business do, and what would you like to fix or build?"></textarea></label>
  <label>Budget (optional)<input name="budget" maxlength="60" placeholder="e.g. under $500, not sure yet"></label>
  <label class="sms-opt"><input type="checkbox" name="sms_optin" value="yes"> <span>By checking this box, I agree to receive text messages from Elder World Studio about my service request (confirmations, project questions, and demo scheduling). Up to 4 msgs per request. Message and data rates may apply. Reply STOP to opt out and HELP for help. Optional &mdash; not required to get a demo. <a class="link" href="{{P}}sms-terms/index.html">SMS Terms</a> &middot; <a class="link" href="{{P}}privacy-policy/index.html#sms">Privacy Policy</a></span></label>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website_url" tabindex="-1" autocomplete="off"></label></div>
  <input type="hidden" name="t" id="lead-t" value="">
  <div class="cf-turnstile" data-sitekey="0x4AAAAAAFS0QVr90yy4iuW9" data-theme="dark"></div>
  <button class="btn btn-primary" type="submit">Request my free demo</button>
  <p class="meta">We reply by email, usually within one business day. We only use your details to answer your request (see our <a href="{{P}}privacy-policy/index.html">Privacy Policy</a>).</p>
 </form>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<script>document.getElementById('lead-t').value=Date.now();(function(){{var q=new URLSearchParams(location.search),sel=document.querySelector('.lead-form [name=type]');if(sel&&q.get('type')){{var t=q.get('type');for(var i=0;i<sel.options.length;i++)if(sel.options[i].value===t)sel.selectedIndex=i;}}var s=document.getElementById('form-status');if(!q.has('sent'))return;s.hidden=false;s.textContent=q.get('sent')==='1'?'Thanks! Your request was sent. We will reply by email soon.':('Sorry, that did not go through: '+(q.get('e')||'please try again')+' You can also email annaews@agentmail.to.');}})();</script>
"""
SERVICES = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Products</h1><p class="meta">Websites, shop systems and AI tools for small businesses &middot; based in Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Free demo first</h2>
  <p>Tell us what you need. We build a quick, free demo of it for your business and share it by link. You only decide on anything after you&rsquo;ve seen it working. No pressure and no obligation.</p>
  <p><a class="btn btn-primary" href="{{P}}demo/index.html#request">Request a free demo</a></p></div>
 <div class="grid contact-grid">
  <div class="panel"><h2 class="card-title">Elder POS</h2><p>A point-of-sale system for small shops, supplied and set up by us.</p><a class="link" href="{{P}}pos/index.html">See Elder POS &rarr;</a></div>
  <div class="panel"><h2 class="card-title">EWS Kiosk OS</h2><p>Self-service kiosks with their own kiosk OS, plus a matching site when you need one.</p><a class="link" href="{{P}}kiosk/index.html">See Kiosk OS &rarr;</a></div>
  <div class="panel"><h2 class="card-title">AI website builder</h2><p>A site designed for your business from your own description. Flat setup and monthly prices.</p><a class="link" href="{{P}}websites/index.html">See website plans &rarr;</a></div>
  <div class="panel"><h2 class="card-title">AI receptionist</h2><p>The first Agent OS product: answers the phone, takes messages and books customers.</p><a class="link" href="{{P}}ai-receptionist/index.html">See the receptionist &rarr;</a></div>
  <div class="panel"><h2 class="card-title">Agent OS</h2><p>Model-agnostic assistants you can put on a phone line, a site, or a counter.</p><a class="link" href="{{P}}agent-os/index.html">See Agent OS &rarr;</a></div>
  <div class="panel"><h2 class="card-title">Custom software</h2><p>Dashboards, automation and internal tools that replace paper forms and messy spreadsheets.</p><a class="link" href="{{P}}custom-software/index.html">See custom software &rarr;</a></div>
 </div>
 <section id="request" style="margin-top:40px">
  <h2>Request a free demo</h2>
  <p>The request form lives on our demo page. <a class="link" href="{{P}}demo/index.html#request">Go to the free demo form</a>.</p>
 </section>
</div></div>
"""
POS = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Elder POS</h1><p class="meta">Point of sale for small shops &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">A register that fits your counter</h2>
  <p>Elder POS is our own point-of-sale system on a dedicated register OS. We supply it and set it up for a single-location shop: ring up sales, take cards, and keep a simple record of what went out the door.</p>
  <p>Ask for a free demo and we will show you a working register before you decide on anything.</p></div>
 {yt_embed("KZ4elQPUkNs", "PLWwfl9svSjPM", "Elder POS demo")}
 <div class="panel"><h2 class="card-title">Price</h2><p class="product-price">Free demo / contact us</p>{demo_cta("POS")}</div>
</div></div>
"""
KIOSK = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>EWS Kiosk OS</h1><p class="meta">Self-service kiosks for small shops &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">A kiosk that runs our OS</h2>
  <p>EWS Kiosk OS is a self-service kiosk for a small shop: order, check in, or look up a menu without waiting on a counter. We supply the kiosk, the OS, and a matching site when you need one.</p>
  <p>Ask for a free demo and we will show you a working kiosk before you decide on anything.</p></div>
 {yt_embed("iNfnsQ5NIK0", "PLCT7Yo3HThzs", "EWS Kiosk OS demo")}
 <div class="panel"><h2 class="card-title">Price</h2><p class="product-price">Free demo / contact us</p>{demo_cta("Kiosk")}</div>
</div></div>
"""
WEBSITES = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>AI website builder</h1><p class="meta">A website designed for your business, not a template &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Your business, your design</h2>
  <p>Describe your shop and share a logo and photos. We design a site that is unique to you: layout, colors, fonts and copy come from your own description. It is not a template.</p>
  <p>Start on the <a class="link" href="{{P}}build/index.html">web builder</a> to reserve a build slot, or request a free demo first.</p></div>
 {yt_embed("JqwJV61htcE", "PLL8mYbLdE1h0", "AI website builder demo")}
 <div class="panel launch-offer" style="margin-bottom:24px"><h2 class="card-title">Launch offer</h2><p><strong>$249 setup on Starter for the first 10 shops.</strong> Enter <strong>MEMPHIS249</strong> in the Starter launch code box on the web builder page ($249 + $19/mo).</p></div>
 <h2>Plans</h2>
 <div class="grid cards tiers">
  <article class="panel tier" data-tier="starter"><h3 class="card-title">Starter</h3><p class="price">$349 setup</p><p class="price-mo">+ $19/mo</p><p>A clean, fast site for a single-location shop: home, services or menu, hours, map and contact.</p></article>
  <article class="panel tier" data-tier="business"><h3 class="card-title">Business</h3><p class="price">$699 setup</p><p class="price-mo">+ $39/mo</p><p>More pages and room to grow: booking or quote forms, photo galleries, specials and a lead form that emails you.</p></article>
  <article class="panel tier" data-tier="plus"><h3 class="card-title">Plus</h3><p class="price">$1,299 setup</p><p class="price-mo">+ $69/mo</p><p>The full build: more pages, a simple online store or catalog, and priority changes every month.</p></article>
 </div>
 <p class="meta">Custom domain available. Prices shown are what you pay: one-time setup plus a flat monthly plan for hosting, updates and support.</p>
 {TAKE_IT_LINE}
 <div class="btns" style="justify-content:flex-start;margin-top:24px"><a class="btn btn-primary" href="{{P}}build/index.html">Open the web builder</a><a class="btn btn-ghost" href="{{P}}demo/index.html?type=Website#request">Request a free demo</a></div>
{TAKE_IT_FAQ}
</div></div>
"""
AI_RECEPTIONIST = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>AI receptionist</h1><p class="meta">The first Agent OS product &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Someone always picks up</h2>
  <p>An AI receptionist that answers your phone, takes a message, and books a customer when you are with someone else. It is the first product on Agent OS, so you can grow from a phone line into other assistants later.</p>
  <p>Ask for a free demo and we will show you a working receptionist before you decide on anything.</p></div>
 {yt_embed(None, "PLOHxOgCCKH8s", "AI receptionist playlist")}
 <div class="panel"><h2 class="card-title">Price</h2><p class="product-price">Free demo / contact us</p>{demo_cta("AI receptionist")}</div>
</div></div>
"""
AGENT_OS = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Agent OS</h1><p class="meta">Model-agnostic assistants for small shops &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Assistants that are not locked to one model</h2>
  <p>Agent OS is our platform for small-shop assistants: phone, website chat, or a counter. It is model-agnostic, so we can pick the model that fits the job instead of locking you to one vendor.</p>
  <p>The first product on Agent OS is the <a class="link" href="{{P}}ai-receptionist/index.html">AI receptionist</a>. Ask for a free demo of either.</p></div>
 {yt_embed("_2jDV6lu-2k", title="Agent OS demo")}
 {yt_embed(None, "PLOHxOgCCKH8s", "Agent OS playlist")}
 <div class="panel"><h2 class="card-title">Price</h2><p class="product-price">Free demo / contact us</p>{demo_cta("Agent OS")}</div>
</div></div>
"""
CUSTOM = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Custom software</h1><p class="meta">Dashboards, automation and internal tools &middot; Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Stop retyping things</h2>
  <p>We build the small tools a shop actually uses: dashboards, client portals, and automations that connect forms, email, spreadsheets and the software you already have.</p></div>
 <div class="grid contact-grid" style="margin-bottom:24px">
  <div class="panel"><h2 class="card-title">Automation</h2><p>Routine work happens on its own: a form fill becomes an email, a spreadsheet row, or a follow-up, without copy-paste.</p></div>
  <div class="panel"><h2 class="card-title">Dashboards &amp; portals</h2><p>Internal tools and client portals that replace paper forms and messy spreadsheets.</p></div>
 </div>
 <div class="panel"><h2 class="card-title">Price</h2><p class="product-price">Free demo / contact us</p>{demo_cta("Custom software")}</div>
</div></div>
"""
DEMO = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>Request a free demo</h1><p class="meta">Tell us what you need. We build a quick, free demo and share it by link.</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">No pressure and no obligation</h2>
  <p>You only decide on anything after you have seen it working. We reply by email, usually within one business day.</p></div>
 <h2 id="request">Your request</h2>
{LEAD_FORM}
</div></div>
"""
BUILD = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>AI Web Builder</h1><p class="meta">A website designed for your business, not a template &middot; Elder World Studio, Memphis, TN</p></div>
 <div class="panel" style="margin-bottom:24px"><h2 class="card-title">Your business, your design</h2>
  <p>Describe your business and share your logo and photos. Our AI designs a site that is unique to you: the layout, colors, fonts, copy and imagery all come from your own description. It is not a template. Don&rsquo;t love something? Regenerate it or ask for changes.</p>
  <p>See the <a class="link" href="{{P}}websites/index.html">website plans</a> for the full product page, or reserve a slot below.</p></div>
 <div class="panel launch-offer" style="margin-bottom:24px"><h2 class="card-title">Launch offer</h2><p><strong>$249 setup for the first 10 Memphis shops</strong> on any plan. Reserve your spot now; we&rsquo;ll reach out as soon as your build slot opens.</p></div>
 <h2>Plans</h2>
 <div class="grid cards tiers">
  <article class="panel tier" data-tier="starter"><h3 class="card-title">Starter</h3><p class="price">$349 setup</p><p class="price-mo">+ $19/mo</p><p>A clean, fast site for a single-location shop: home, services or menu, hours, map and contact.</p><a class="btn btn-primary" href="#reserve" data-plan="Starter">Reserve your spot</a></article>
  <article class="panel tier" data-tier="business"><h3 class="card-title">Business</h3><p class="price">$699 setup</p><p class="price-mo">+ $39/mo</p><p>More pages and room to grow: booking or quote forms, photo galleries, specials and a lead form that emails you.</p><a class="btn btn-primary" href="#reserve" data-plan="Business">Reserve your spot</a></article>
  <article class="panel tier" data-tier="plus"><h3 class="card-title">Plus</h3><p class="price">$1,299 setup</p><p class="price-mo">+ $69/mo</p><p>The full build: more pages, a simple online store or catalog, and priority changes every month.</p><a class="btn btn-primary" href="#reserve" data-plan="Plus">Reserve your spot</a></article>
  <article class="panel tier" data-tier="take-it"><h3 class="card-title">Take it with you</h3><p class="price">$99 one time</p><p class="price-mo">No monthly fee</p><p>Already have hosting? We hand over a zip of your finished site files with an upload guide. Edits and support not included.</p><a class="btn btn-primary" href="#reserve" data-plan="Take it">Reserve your spot</a></article>
 </div>
 <p class="meta" style="margin-top:16px">Custom domain available. Prices shown are what you pay: one-time setup plus a flat monthly plan for hosting, updates and support.</p>
 {TAKE_IT_LINE}
 <p class="meta" id="plans">Signed in? <a class="link" href="{{P}}account/">Open your account</a> to design, preview, publish or download.</p>
 <link rel="stylesheet" href="{{P}}build/builder.css?v=4">
 <h2 id="designer" style="margin-top:40px">Try a draft</h2>
 <p>Describe your business and our AI designer drafts a layout unique to you. The reservation form below stays available. Nothing is charged on this page unless we have turned payments on for your visit.</p>
 <div id="builder" class="bld">
  <div class="panel"><ol class="steps" id="steps"></ol><div id="panel"></div>
   <div class="nav-btns"><button type="button" class="btn btn-ghost" id="back">&larr; Back</button><button type="button" class="btn btn-primary" id="next">Next &rarr;</button></div>
   <p class="exp">Your draft is saved in this browser so you can come back to it.</p></div>
  <div class="stage">
   <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px"><strong>Live preview <span class="tag" id="rev-badge">v1</span></strong>
    <span><button type="button" class="tab on" data-device="desktop">Desktop</button> <button type="button" class="tab" data-device="mobile">Phone</button></span></div>
   <div class="tabs" id="tabs"></div>
   <div id="frame-wrap" class="frame desktop"><div class="chrome"><span>&#9679; &#9679; &#9679;</span><span class="u" id="url">yourbusiness.com</span></div>
    <iframe id="preview" title="Live preview of your draft website" sandbox=""></iframe></div>
  </div>
 </div>
{TAKE_IT_FAQ}
 <h2 id="reserve" style="margin-top:40px">Reserve your spot</h2>
 <p>We&rsquo;re opening the builder to local businesses in small batches. Get started below and we&rsquo;ll email you when your spot is ready. No payment now.</p>
 <div id="form-status" class="panel" hidden style="margin-bottom:16px"></div>
 <form class="panel lead-form" id="build-form" method="post" action="/api/lead">
  <input type="hidden" name="type" value="web-builder">
  <input type="hidden" name="return_to" value="/build/">
  <label>Your name *<input name="name" required maxlength="100" autocomplete="name"></label>
  <label>Email *<input name="email" type="email" required maxlength="200" autocomplete="email"></label>
  <label>Phone (optional)<input name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
  <label>Business name *<input name="business" required maxlength="150" autocomplete="organization"></label>
  <label>Plan you&rsquo;re interested in<select name="budget" id="plan-select"><option value="Starter ($349 + $19/mo)">Starter ($349 + $19/mo)</option><option value="Business ($699 + $39/mo)">Business ($699 + $39/mo)</option><option value="Plus ($1,299 + $69/mo)">Plus ($1,299 + $69/mo)</option><option value="Take it with you ($99 one time)">Take it with you ($99 one time)</option><option value="Not sure yet" selected>Not sure yet</option></select></label>
  <label>Tell us about your business *<textarea name="description" required maxlength="4000" rows="5" placeholder="What does your business do, and how should your site look and feel?"></textarea></label>
  <label class="sms-opt"><input type="checkbox" name="sms_optin" value="yes"> <span>By checking this box, I agree to receive text messages from Elder World Studio about my service request (confirmations, project questions, and demo scheduling). Up to 4 msgs per request. Message and data rates may apply. Reply STOP to opt out and HELP for help. Optional &mdash; not required to get a demo. <a class="link" href="{{P}}sms-terms/index.html">SMS Terms</a> &middot; <a class="link" href="{{P}}privacy-policy/index.html#sms">Privacy Policy</a></span></label>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website_url" tabindex="-1" autocomplete="off"></label></div>
  <input type="hidden" name="t" id="lead-t" value="">
  <div class="cf-turnstile" data-sitekey="0x4AAAAAAFS0QVr90yy4iuW9" data-theme="dark"></div>
  <button class="btn btn-primary" type="submit">Get started</button>
  <p class="meta">We reply by email, usually within one business day. We only use your details to answer your request (see our <a href="{{P}}privacy-policy/index.html">Privacy Policy</a>).</p>
 </form>
</div></div>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<script src="{{P}}build/samples.js?v=2" defer></script>
<script src="{{P}}build/builder.js?v=8" defer></script>
<script src="{{P}}build/account-bridge.js?v=1" defer></script>
<script src="{{P}}build/pay.js?v=1" defer></script>
<script>document.getElementById('lead-t').value=Date.now();document.querySelectorAll('[data-plan]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.getElementById('plan-select');for(var i=0;i<s.options.length;i++)if(s.options[i].value.indexOf(a.dataset.plan+' ')===0)s.selectedIndex=i;}});}});(function(){{var q=new URLSearchParams(location.search),s=document.getElementById('form-status');if(!q.has('sent'))return;s.hidden=false;s.textContent=q.get('sent')==='1'?'Thanks! Your spot is reserved. We will email you soon.':('Sorry, that did not go through: '+(q.get('e')||'please try again')+' You can also email annaews@agentmail.to.');}})();</script>
"""
SMSTERMS = f"""
<div class="page"><div class="wrap">
 <div class="page-head"><h1>SMS Terms and Conditions</h1><p class="meta">Last updated: October 11, 2026</p></div>
 <article class="prose">
  <p><strong>Program:</strong> Elder World Studio project updates. {STUDIO} sends text messages only to people who request a website, AI tool or software demo on our <a href="{{P}}demo/index.html">demo page</a> and tick the optional SMS consent checkbox (messages about your service request; up to 4 msgs per request; Message and data rates may apply; Reply STOP to opt out and HELP for help).</p>
  <ul>
   <li><strong>Program description:</strong> one-to-one, non-marketing texts about a service request you submitted to Elder World Studio.</li>
   <li><strong>What you get:</strong> messages about your request, such as confirming we received it, questions about your project, and scheduling your free demo. No marketing blasts.</li>
   <li><strong>Frequency:</strong> varies, up to 4 messages per request.</li>
   <li><strong>Cost:</strong> Msg &amp; data rates may apply.</li>
   <li><strong>Opt out:</strong> reply <strong>STOP</strong> at any time. You will get one confirmation and no further texts.</li>
   <li><strong>Help:</strong> reply <strong>HELP</strong>, or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</li>
   <li><strong>Consent is optional</strong> and is not a condition of any purchase or of getting a demo.</li>
   <li>Carriers are not liable for delayed or undelivered messages.</li>
   <li><strong>Privacy:</strong> No mobile information will be shared with third parties/affiliates for marketing/promotional purposes. All the above categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties. See our <a href="{{P}}privacy-policy/index.html#sms">Privacy Policy</a>.</li>
  </ul>
  <p><strong>{STUDIO}</strong><br>{PUBLIC_MAILING}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Website: <a href="{DOMAIN}/">elderworldstudio.com</a></p>
 </article>
</div></div>
"""
page("sms-terms/index.html", f"SMS Terms | {STUDIO}", f"SMS terms for {STUDIO} project-update texts: opt-in, frequency, STOP and HELP, privacy.", SMSTERMS, "/sms-terms/", "sms")
page("terms/index.html", f"Terms and Conditions (SMS) | {STUDIO}", f"SMS terms and conditions for {STUDIO} project-update texts.", SMSTERMS, "/sms-terms/", "sms")
page("services/index.html", f"Products: Websites, POS, Kiosks and AI Tools | {STUDIO}", f"{STUDIO} builds websites, point-of-sale systems, kiosks, AI receptionists and custom software for small businesses in Memphis and beyond. Start with a free demo.", SERVICES, "/services/", "products")
page("pos/index.html", f"Elder POS | {STUDIO}", f"Elder POS is a point-of-sale system for small shops, supplied and set up by {STUDIO} in Memphis. Start with a free demo.", POS, "/pos/", "products")
page("kiosk/index.html", f"EWS Kiosk OS | {STUDIO}", f"EWS Kiosk OS is a self-service kiosk for small shops, with its own kiosk OS. Start with a free demo from {STUDIO}.", KIOSK, "/kiosk/", "products")
page("websites/index.html", f"AI Website Builder: Plans and Prices | {STUDIO}", "An AI-designed website unique to your business, not a template. Starter $349 + $19/mo, Business $699 + $39/mo, Plus $1,299 + $69/mo. Launch offer: $249 Starter setup, enter MEMPHIS249 (first 10 shops).", WEBSITES, "/websites/", "products")
page("ai-receptionist/index.html", f"AI Receptionist | {STUDIO}", f"An AI receptionist that answers the phone, takes messages and books customers. The first Agent OS product from {STUDIO}. Free demo.", AI_RECEPTIONIST, "/ai-receptionist/", "products")
page("agent-os/index.html", f"Agent OS | {STUDIO}", f"Agent OS is {STUDIO}'s model-agnostic platform for small-shop assistants. Free demo.", AGENT_OS, "/agent-os/", "products")
page("custom-software/index.html", f"Custom Software, Dashboards and Automation | {STUDIO}", f"{STUDIO} builds dashboards, automation and internal tools for small businesses. Start with a free demo.", CUSTOM, "/custom-software/", "products")
page("demo/index.html", f"Request a Free Demo | {STUDIO}", f"Request a free demo of a website, POS, kiosk, AI receptionist or custom tool from {STUDIO}. No pressure and no obligation.", DEMO, "/demo/", "demo")
BUILD_LD = """<script type="application/ld+json">[{"@context": "https://schema.org", "@type": "Product", "name": "AI Web Builder - Starter", "description": "A clean, fast site for a single-location shop: home, services or menu, hours, map and contact.", "brand": {"@type": "Brand", "name": "Elder World Studio"}, "offers": {"@type": "Offer", "price": "349", "priceCurrency": "USD", "availability": "https://schema.org/PreOrder", "url": "https://elderworldstudio.com/build/", "priceSpecification": [{"@type": "UnitPriceSpecification", "price": "349", "priceCurrency": "USD", "name": "Setup"}, {"@type": "UnitPriceSpecification", "price": "19", "priceCurrency": "USD", "name": "Monthly", "unitCode": "MON"}]}}, {"@context": "https://schema.org", "@type": "Product", "name": "AI Web Builder - Business", "description": "More pages and room to grow: booking or quote forms, photo galleries, specials and a lead form that emails you.", "brand": {"@type": "Brand", "name": "Elder World Studio"}, "offers": {"@type": "Offer", "price": "699", "priceCurrency": "USD", "availability": "https://schema.org/PreOrder", "url": "https://elderworldstudio.com/build/", "priceSpecification": [{"@type": "UnitPriceSpecification", "price": "699", "priceCurrency": "USD", "name": "Setup"}, {"@type": "UnitPriceSpecification", "price": "39", "priceCurrency": "USD", "name": "Monthly", "unitCode": "MON"}]}}, {"@context": "https://schema.org", "@type": "Product", "name": "AI Web Builder - Plus", "description": "The full build: more pages, a simple online store or catalog, and priority changes every month.", "brand": {"@type": "Brand", "name": "Elder World Studio"}, "offers": {"@type": "Offer", "price": "1299", "priceCurrency": "USD", "availability": "https://schema.org/PreOrder", "url": "https://elderworldstudio.com/build/", "priceSpecification": [{"@type": "UnitPriceSpecification", "price": "1299", "priceCurrency": "USD", "name": "Setup"}, {"@type": "UnitPriceSpecification", "price": "69", "priceCurrency": "USD", "name": "Monthly", "unitCode": "MON"}]}}]</script>"""
page("build/index.html", f"AI Web Builder for Local Businesses: Plans and Prices | {STUDIO}", "An AI-designed website unique to your business, not a template. Starter $349 + $19/mo, Business $699 + $39/mo, Plus $1,299 + $69/mo. Launch offer: $249 Starter setup, enter MEMPHIS249 (first 10 shops).", BUILD, "/build/", "products", extra_head=BUILD_LD)


# ---- Public Android testers (Google Play closed/open testing) ----
TESTERS = f"""
<section class="hero">
 <div class="wrap">
  <img class="logo" src="{{P}}assets/img/brand/ews-mark.svg?v=4" width="256" height="256" alt="Elder World Studio logo">
  <h1>Become a Public Tester</h1>
  <p>Help Elder World Studio shape our Android games before launch. Join the free tester group, opt in on Google Play, and tell us what breaks, what feels great, and what you want next.</p>
  <div class="btns">
   <a class="btn btn-primary" href="{EWS_TESTERS_GROUP}" rel="noopener">Join ews_testers</a>
   <a class="btn btn-ghost" href="#games">See the games</a>
  </div>
 </div>
</section>

<section class="block" id="how">
 <div class="wrap">
  <div class="center"><h2>How it works</h2><p class="lead">Three free steps. Android + a Google account only. No paid ads, no payment required.</p></div>
  <div class="grid cards">
   <article class="card"><div class="body">
    <span class="tag soon">Step 1</span>
    <h3>Join the Google Group</h3>
    <p>Join <strong>{EWS_TESTERS_EMAIL}</strong>. Play uses this public group to decide who can install our closed tests.</p>
    <div class="actions"><a class="btn btn-primary" href="{EWS_TESTERS_GROUP}" rel="noopener">Join the group</a></div>
   </div></article>
   <article class="card"><div class="body">
    <span class="tag soon">Step 2</span>
    <h3>Opt in on Google Play</h3>
    <p>Open each game&rsquo;s Play testing link below, accept the tester invitation, then install from the Play Store.</p>
    <div class="actions"><a class="btn btn-ghost" href="#games">Jump to games</a></div>
   </div></article>
   <article class="card"><div class="body">
    <span class="tag soon">Step 3</span>
    <h3>Play and send feedback</h3>
    <p>Crash? Confusing UI? A feature you love? Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the game name and your device. We read every note.</p>
   </div></article>
  </div>
 </div>
</section>

<section class="block alt" id="games">
 <div class="wrap">
  <div class="center"><h2>Games open for testers</h2><p class="lead">Tap Join test, then install. Links need the Google account that joined the group.</p></div>
  <div class="grid cards">
   <article class="card"><div class="body">
    <span class="tag live">Open for testers</span>
    <h3>Astro Dodge</h3>
    <p>Neon arcade dodger. Steer through asteroids, chase high scores, play offline. Shows ads in the test build.</p>
    <div class="actions"><a class="btn btn-primary" href="{PLAY_TEST_ASTRO}" rel="noopener">Join Astro Dodge test</a></div>
   </div></article>
   <article class="card"><div class="body">
    <span class="tag live">Open for testers</span>
    <h3>Stack Tower</h3>
    <p>Timing and precision. Drop moving blocks, keep the tower climbing, beat your best score. Shows ads in the test build.</p>
    <div class="actions"><a class="btn btn-primary" href="{PLAY_TEST_STACK}" rel="noopener">Join Stack Tower test</a></div>
   </div></article>
   <article class="card"><div class="body">
    <span class="tag soon">Coming soon</span>
    <h3>More EWS Android games</h3>
    <p>Color Gate, Neon Snake, Brick Blitz, Crystal Merge, Gem Hopper, Void Flip and Omnivael Wayfarer&rsquo;s Life will land here as their Play apps open for testing.</p>
   </div></article>
  </div>
 </div>
</section>

<section class="block" id="honest">
 <div class="wrap grid two">
  <div>
   <h2>What testers actually do</h2>
   <p class="lead">This is unpaid, optional, and honest about what we need.</p>
   <ul class="prose" style="color:var(--soft);padding-left:1.2em">
    <li>Install early Android builds from Google Play closed testing.</li>
    <li>Play for a few minutes (or longer if you enjoy it).</li>
    <li>Tell us about crashes, confusing screens, balance issues, or anything that feels off.</li>
    <li>You can leave the group or opt out of a test any time in Play Console / Play Store.</li>
   </ul>
  </div>
  <div class="panel">
   <h3>What we will not do</h3>
   <ul style="color:var(--soft);padding-left:1.2em;margin:0">
    <li>We will not charge you to test.</li>
    <li>We will not require a review or rating.</li>
    <li>We will not run paid ads to recruit testers.</li>
    <li>Test builds may show ads (Unity Ads test mode or live ads later). Say so if that is a problem for you.</li>
    <li>Builds can be rough, incomplete, or wipe progress between versions.</li>
   </ul>
   <p class="meta" style="margin-top:16px">Questions? <a href="mailto:{EMAIL}">{EMAIL}</a> &middot; <a href="{{P}}privacy-policy/index.html">Privacy Policy</a></p>
  </div>
 </div>
</section>
"""
page("testers/index.html", f"Public Testers | {STUDIO}", f"Join Elder World Studio's free public Android testers. Opt in on Google Play for Astro Dodge, Stack Tower, and more EWS games.", TESTERS, "/testers/", "testers")

# ---- Merch page (store links live in tools/merch_config.py) ----
import html as _h, sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import merch_config as MC
MERCH_IMG_V = "2"  # bump when the merch mockup images change (cache-bust)
def _merch_body():
    live = bool(MC.STORE_URL)
    cards = []
    for it in MC.PRODUCTS:
        url = it.get("url") or MC.STORE_URL
        url = utm(url, "merch", content=it["id"]) if url else url
        if live and url:
            tag = '<span class="tag live">Available now</span>'
            btn = f'<a class="btn btn-primary" href="{_h.escape(url)}" rel="noopener">Buy &middot; {_h.escape(it["price"])}</a>'
        else:
            subj = f'Notify me: {it["name"]}'.replace('\u201c','"').replace('\u201d','"')
            from urllib.parse import quote
            mail = f'mailto:{MC.NOTIFY_EMAIL}?subject={quote(subj)}&body={quote("Please email me when this is available. Size (if apparel): ")}'
            tag = '<span class="tag soon">Coming soon</span>'
            btn = f'<a class="btn btn-ghost" href="{mail}">Notify me</a>'
        cards.append(f"""   <article class="card merch" id="{it['id']}">
    <img class="thumb sq" src="{{P}}assets/img/merch/{it['img']}?v={MERCH_IMG_V}" width="900" height="900" alt="{_h.escape(it['name'])} preview" loading="lazy">
    <div class="body">
     {tag}
     <h3>{_h.escape(it['name'])}</h3>
     <p class="meta">{_h.escape(it['game'])}</p>
     <p>{_h.escape(it['desc'])}</p>
     <div class="actions"><span class="price">{_h.escape(it['price'])}</span>{btn}</div>
    </div>
   </article>""")
    if live:
        top = f'<div class="btns"><a class="btn btn-primary" href="{_h.escape(utm(MC.STORE_URL, "merch", content="store-home"))}" rel="noopener">Visit the store</a></div>'
        note = f'Orders are printed on demand and shipped by {_h.escape(MC.STORE_NAME)}, which also handles checkout, sales tax and order support.'
    else:
        from urllib.parse import quote
        top = f'<div class="btns"><a class="btn btn-primary" href="mailto:{MC.NOTIFY_EMAIL}?subject={quote("Notify me when the merch store opens")}">Email me when it opens</a><a class="btn btn-ghost" href="#lineup">See the lineup</a></div>'
        note = 'The store is opening soon. Tap &ldquo;Notify me&rdquo; to send us a quick email and we&rsquo;ll write back once it&rsquo;s live. Prices are planned launch prices in USD and may change slightly.'
    return f"""
<section class="hero merch-hero">
 <div class="wrap">
  <img class="logo" src="{{P}}assets/img/brand/ews-mark.svg?v=4" width="256" height="256" alt="Elder World Studio logo">
  <h1>Studio Merch</h1>
  <p>Wear the worlds we build. Every order helps fund development of Omnivael, Star Wayfarer and Chronicles of the Realm.</p>
  {top}
 </div>
</section>
<section class="block" id="lineup">
 <div class="wrap">
  <div class="center"><h2>The Launch Lineup</h2><p class="lead">{note}</p></div>
  <div class="grid cards">
{chr(10).join(cards)}
  </div>
  <p class="meta center" style="margin-top:28px">Print-on-demand: each item is made when you order it, so nothing goes to waste. Questions? <a href="mailto:{MC.NOTIFY_EMAIL}">{MC.NOTIFY_EMAIL}</a></p>
 </div>
</section>
<section class="block alt" id="shops">
 <div class="wrap">
  <div class="center"><h2>Our shops</h2><p class="lead">More stores from Elder World Studio.</p></div>
  <div class="grid cards">
   <article class="panel"><h3 class="card-title">Bluff City Made</h3><p>Shop the store at <a class="link" href="https://bluffcitymade.com" rel="noopener" title="Bluff City Made">bluffcitymade.com</a>.</p></article>
   <article class="panel"><h3 class="card-title">Riverbend Tackle</h3><p>Shop the store at <a class="link" href="https://riverbendtackle.com" rel="noopener" title="Riverbend Tackle">riverbendtackle.com</a>.</p></article>
   <article class="panel"><h3 class="card-title">Third Shot Goods</h3><p>Shop the store at <a class="link" href="https://thirdshotgoods.com" rel="noopener" title="Third Shot Goods">thirdshotgoods.com</a>.</p></article>
  </div>
 </div>
</section>
"""
page("merch/index.html", f"Merch | {STUDIO}", f"Official {STUDIO} merch: crest tees and hoodies, Omnivael, Star Wayfarer and Chronicles of the Realm designs, mugs and stickers.", _merch_body(), "/merch/", "merch")

def _gcard(name, tag, desc, img=None, kind="shot", actions="", alt=""):
    import html as _h
    media = (f'<div class="gmedia {kind}"><img src="{{P}}assets/img/games/{img}" alt="{_h.escape(alt)}" loading="lazy"></div>' if img
             else f'<div class="gmedia text"><span>{_h.escape(name)}</span></div>')
    return f"""   <article class="card game">
    {media}
    <div class="body">
     {tag}
     <h3>{_h.escape(name)}</h3>
     <p>{desc}</p>
     {f'<div class="actions">{actions}</div>' if actions else ''}
    </div>
   </article>"""
SOON = '<span class="tag soon">Coming soon to Google Play</span>'
CASUAL = [
 ("Tile 2048", None, None, "Slide and merge numbered tiles to reach 2048."),
 ("Brick Blitz", "brick-blitz.jpg", "shot", "Bounce the ball, break neon bricks, and clear arcade levels."),
 ("Color Gate", None, None, "Match your color to pass through the right gates."),
 ("Crystal Merge", "crystal-merge.jpg", "shot", "Merge glowing crystals, make combos, and grow your score in a neon puzzle."),
 ("Gem Hopper", "gem-hopper-icon.png", "icon", "Tap to hop between floating gems and build your best score."),
 ("Neon Snake", None, None, "The classic snake game, in neon."),
 ("Spiral Drop", None, None, "Drop down the spiral tower without hitting the hazards."),
 ("Stack Tower", None, None, "Time your taps to stack blocks as high as you can."),
 ("Void Flip", None, None, "Tap to reverse gravity and guide a neon probe through energy gates."),
]
GAMES = f"""
<section class="hero games-hero">
 <div class="wrap">
  <h1>Our Games</h1>
  <p>PC and mobile games made by {STUDIO}.</p>
  <div class="btns"><a class="btn btn-ghost" href="#live">Out now</a><a class="btn btn-ghost" href="#bigger">Bigger games</a><a class="btn btn-ghost" href="#casual">Casual games</a></div>
 </div>
</section>
<section class="block" id="live">
 <div class="wrap">
  <div class="center"><h2>Out Now</h2></div>
  <div class="grid cards">
{_gcard("Astro Dodge", '<span class="tag live">On Google Play</span>', "Steer your ship through an endless field of asteroids, grab power-ups and chase your best score.", "astro-dodge-icon.png", "icon", f'<a class="btn btn-primary" href="{PLAY_ASTRO}" rel="noopener">Get it on Google Play</a>', "Astro Dodge app icon")}
{_gcard("Star Wayfarer", '<span class="tag live">On Google Play</span>', "An open space adventure built for mobile. Fly, trade, mine and fight across the stars, land on planets, and build your crew, fleet and empire.", "../star-wayfarer.jpg", "wide", f'<a class="btn btn-primary" href="{PLAY_SW}" rel="noopener">Get it on Google Play</a><a class="link" href="{{P}}star-wayfarer/privacy/index.html">Privacy</a>', "Star Wayfarer title screen")}
  </div>
 </div>
</section>
<section class="block alt" id="bigger">
 <div class="wrap">
  <div class="center"><h2>Bigger Games</h2></div>
  <div class="grid cards">
   <article class="card game">
    <div class="gmedia wide"><img src="{{P}}devlogs/chronicle/media/explore-local-map.png" alt="Chronicle VR local exploration map on Meta Quest" loading="lazy"></div>
    <div class="body">
     <span class="tag soon">Alpha v0.2.7 &middot; Meta Quest VR &amp; Android</span>
     <h3>Chronicle VR</h3>
     <p>An AI-driven, tabletop-inspired open-world RPG for Meta Quest and Android. Follow real screenshots from the current alpha in the Chronicle VR Devlog.</p>
     <div class="actions"><a class="btn btn-primary" href="{{P}}devlogs/chronicle/index.html">Read the Chronicle VR Devlog</a></div>
    </div>
   </article>
{_gcard("Omnivael: Wayfarer's Life", '<span class="tag soon">Early Access &middot; Coming to Steam</span>', "A living sandbox RPG where your legacy unfolds through trade, exploration, relationships and time itself, in a medieval frontier whose economy runs on its people.", "../omnivael.jpg", "wide", f'<a class="btn btn-primary" href="{STEAM_OMNI}" rel="noopener">View on Steam</a>', "Omnivael key art")}
{_gcard("Chronicles of the Realm", '<span class="tag soon">Free &middot; Coming to Steam</span>', "A free first-person dungeon game set in the world of Omnivael. Take up sword and shield, survive wave after wave of slimes and goblins in a torch-lit cave, and pick a boon between waves.", "../chronicles-of-the-realm.jpg", "wide", f'<a class="btn btn-primary" href="{STEAM_COTR}" rel="noopener">View on Steam</a>', "Chronicles of the Realm: fighting slimes in a torch-lit cave arena")}
{_gcard("Sylvholt", '<span class="tag soon">In development &middot; Meta Quest VR</span>', "A living medieval world of villages, roads, forests and kingdoms for Meta Quest, lived in your own full body. Follow its progress in the devlog.", None, "text", '<a class="btn btn-primary" href="https://sylvholt.pages.dev/" rel="noopener">Visit Sylvholt</a><a class="link" href="https://sylvholt.pages.dev/devlog/" rel="noopener">Devlog</a>')}
  </div>
 </div>
</section>
<section class="block" id="casual">
 <div class="wrap">
  <div class="center"><h2>Casual Games</h2><p class="lead">Quick, free arcade and puzzle games for Android. Coming soon to Google Play.</p></div>
  <div class="grid cards casual">
{chr(10).join(_gcard(n, SOON, d, i, k, alt=f"{n} screenshot" if k=="shot" else f"{n} app icon") for n,i,k,d in CASUAL)}
  </div>
 </div>
</section>
"""
page("games/index.html", f"Games | {STUDIO}", f"Games by {STUDIO}: Chronicle VR for Meta Quest and Android, Astro Dodge and Star Wayfarer on Google Play, Omnivael and Chronicles of the Realm on Steam, and casual mobile games coming soon.", GAMES, "/games/", "games")
# Hand-maintained (do not clobber custom chrome): site/devlogs/index.html and site/devlogs/chronicle/
# ---- Blog: posts are markdown files in content/blog/ (front matter + body) ----
import html as _html, json as _json, re as _re
BLOG_DIR = ROOT.parent / "content" / "blog"
BLOG_ORDER = ["medieval-village-props-unity-asset-pack", "devlog-building-a-medieval-world", "pos-kiosk-tips-small-shops"]
BLOG_DATE = "2026-11-02"

def _inline(t):
    t = _html.escape(t, quote=False)
    t = _re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a class="link" href="{m.group(2)}"' + (' rel="noopener"' if m.group(2).startswith("http") else "") + f'>{m.group(1)}</a>', t)
    t = _re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = _re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t

def _md(src):
    out, para, lst = [], [], None
    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if lst:
            out.append(f"<{lst[0]}>" + "".join(f"<li>{_inline(i)}</li>" for i in lst[1]) + f"</{lst[0]}>"); lst = None
    for line in src.splitlines():
        s = line.strip()
        if not s:
            flush(); continue
        m = _re.match(r"^(#{1,3})\s+(.*)", s)
        if m:
            flush(); n = len(m.group(1)); out.append(f"<h{n}>{_inline(m.group(2))}</h{n}>"); continue
        ul = _re.match(r"^[-*]\s+(.*)", s); ol = _re.match(r"^\d+\.\s+(.*)", s)
        if ul or ol:
            kind = "ul" if ul else "ol"
            if para or (lst and lst[0] != kind): flush()
            if not lst: lst = (kind, [])
            lst[1].append((ul or ol).group(1)); continue
        if lst: flush()
        para.append(s)
    flush()
    return "\n".join(out)

def _post(slug):
    raw = (BLOG_DIR / f"{slug}.md").read_text(encoding="utf-8")
    _, fm, body = raw.split("---", 2)
    meta = {}
    for l in fm.splitlines():
        mm = _re.match(r'^(\w+):\s*"?(.*?)"?\s*$', l)
        if mm and mm.group(2): meta[mm.group(1)] = mm.group(2)
    h1 = _re.search(r"^#\s+(.*)$", body, _re.M).group(1)
    body = _re.sub(r"^#\s+.*$", "", body, count=1, flags=_re.M)
    first = next(b for b in body.strip().split("\n\n") if not b.startswith("#"))
    first = _re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", first.replace("\n", " "))
    return dict(slug=slug, title=meta["seo_title"], desc=meta["meta_description"], h1=h1, html=_md(body), excerpt=_inline(first))

POSTS = [_post(s) for s in BLOG_ORDER]
for p_ in POSTS:
    ld = '<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p_["h1"], "description": p_["desc"], "datePublished": BLOG_DATE, "url": f"{DOMAIN}/blog/{p_['slug']}/", "image": f"{DOMAIN}/assets/img/brand/ews-og.png", "author": {"@type": "Organization", "name": STUDIO}, "publisher": {"@type": "Organization", "name": STUDIO}}) + "</script>"
    body = (f'\n<section class="block">\n <div class="wrap" style="max-width:760px">\n'
            f'  <p class="meta"><a class="link" href="{{P}}blog/index.html">&larr; Blog</a> &middot; <time datetime="{BLOG_DATE}">November 2, 2026</time></p>\n'
            f'  <article class="post">\n  <h1>{p_["h1"]}</h1>\n{p_["html"]}\n  </article>\n </div>\n</section>\n')
    page(f"blog/{p_['slug']}/index.html", p_["title"], _html.escape(p_["desc"]), body, f"/blog/{p_['slug']}/", "blog", extra_head=ld)
cards = "\n".join(
    f'   <article class="card"><div class="body"><h3><a class="link" href="{{P}}blog/{p_["slug"]}/index.html">{p_["h1"]}</a></h3>'
    f'<p>{p_["excerpt"]}</p><p class="meta"><a class="link" href="{{P}}blog/{p_["slug"]}/index.html">Read post &rarr;</a></p></div></article>'
    for p_ in POSTS)
BLOG = (f'\n<section class="hero">\n <div class="wrap">\n  <h1>Blog</h1>\n  <p>Devlogs, asset packs and practical tips for small shops from {STUDIO}.</p>\n </div>\n</section>\n'
        f'<section class="block">\n <div class="wrap">\n  <div class="grid cards">\n{cards}\n  </div>\n </div>\n</section>\n')
page("blog/index.html", f"Blog | {STUDIO}", f"The {STUDIO} blog: game devlogs, Unity asset packs, and practical POS and kiosk tips for small shops.", BLOG, "/blog/", "blog")
# 404 uses root-absolute links (served for any missing path)
page("404.html", f"Page not found | {STUDIO}", "Page not found.", NOTFOUND, "/404.html", noindex=True, abs_urls=True)
print("built", sum(1 for _ in ROOT.rglob("*.html")), "html files")
