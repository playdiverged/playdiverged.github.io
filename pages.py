# The press and privacy pages, robots.txt and sitemap.xml. build.py calls this.
import os
SHOTS = [
 ('dune-buggy', 'The buggy in the dunes'), ('planet-and-vtol', 'The VTOL under the big planet'), ('mining-cobalt', 'Mining cobalt'),
 ('red-jungle-storm', 'A storm in the red jungle'), ('jetpack-sunset', 'The jetpack at sunset'), ('home-power-room', 'Batteries and a smelter at home'),
 ('sunflowers', 'Sunflowers in a glass hall'), ('night-hunt', 'Dusk in the forest'), ('vtol-red-jungle', 'The VTOL over the red jungle'),
 ('snow', 'Snow in the forest'), ('sky-island', 'The island in the sky'),
]
MAIL = '<a href="mailto:support@playdiverged.com">support@playdiverged.com</a>'
DISCORD = 'https://discord.gg/avqZaAA9CA'  # never expires
FOOT = f'<div class="foot"><a href="/">Home</a><a href="/press">Press and creators</a><a href="/privacy">Privacy</a><a href="{DISCORD}">Discord</a></div>'

def page(path, title, desc, body, stats):
    return f'''<!doctype html>
<!-- Made by pages.py: change the text there. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Diverged</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://playdiverged.com/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title} | Diverged">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://playdiverged.com/{path}">
<meta property="og:image" content="https://playdiverged.com/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b1522">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/img/icon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/img/icon-48.png" type="image/png" sizes="48x48">
<link rel="preload" href="/fonts/oxanium-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=8">
</head>
<body class="sub">
<a class="skip" href="#main">Skip to content</a>
<header class="bar solid"><a class="home" href="/" aria-label="Diverged home page"><img src="/img/logo.webp" width="1280" height="250" alt=""></a><a class="btn ghost" href="/">Back to the game</a></header>
<main id="main" class="wrap {path}">
{body}
</main>
<footer>{FOOT}Made by Hydrogen Games. Steam is a trademark of Valve Corporation.</footer>
{stats}
</body>
</html>
'''

def build(live, steam, stats):
    size = os.path.getsize('kit/diverged-press-kit.zip') / 1e6
    shots = '\n'.join(f'<a href="/kit/diverged-{n}.jpg"><img src="/kit/thumb/diverged-{n}.webp" width="640" height="360" alt="{t}" loading="lazy"><span>{t}</span></a>' for n, t in SHOTS)
    where = f'<a href="{steam}">Steam</a>' if live else 'Steam'
    press = f'''<h1>Press and creators</h1>
<p class="intro">Everything you need to write about Diverged, or to make a video about it.</p>
<div class="actions"><a class="btn big" href="/kit/diverged-press-kit.zip" download>Download the press kit ({size:.0f} MB)</a><a class="btn big ghost" href="/video/diverged-trailer.mp4" download>Download the trailer (51 MB)</a></div>

<div class="two">
<section>
<h2>The game</h2>
<p>Every five years an ark ship brought more people from Earth to Kepler, until one day the colony stopped answering. Your ship was already on its way.</p>
<p>Diverged is an open world survival game for one player or many. You fall through the clouds, climb out of your lander and make a home on a strange and beautiful planet. You can build with over 150 parts, grow and cross your own crops, run power and conveyor belts, send drones out for ore and write real Lua code on the computers in the game. The world keeps going while you're asleep.</p>
<h2>Videos and streams</h2>
<p>Please do. You can stream Diverged, make videos about it and earn money from them, and you don't have to ask us first. You can use anything on this page in them.</p>
<p>We only ask that you don't say we paid for something when we didn't, and that you don't sell our art on its own, on a shirt for example.</p>
<p>We don't have keys to give out yet. If you'd like one when we do, write to us from the address shown on your channel or website, so we know it's really you.</p>
</section>
<section class="card facts">
<h2>Facts</h2>
<dl>
<dt>Made and published by</dt><dd>Hydrogen Games</dd>
<dt>Release</dt><dd>Early Access in July 2027</dd>
<dt>Where</dt><dd>{where}, for Windows</dd>
<dt>Price</dt><dd>Not decided yet</dd>
<dt>Players</dt><dd>Single-player, online co-op (PvE servers) and online PvP</dd>
<dt>Language</dt><dd>English</dd>
<dt>Contact</dt><dd>{MAIL}</dd>
<dt>Community</dt><dd><a href="{DISCORD}">Discord</a></dd>
</dl>
</section>
</div>

<h2>Trailer</h2>
<div class="screen trailer"><video controls playsinline preload="none" poster="/img/trailer-poster.webp" src="/video/diverged-trailer.mp4"></video></div>

<h2>Screenshots</h2>
<p>All taken in the game. Pick one to open it full size.</p>
<div class="shots">
{shots}
</div>

<h2>Logo and key art</h2>
<div class="art">
<a href="/kit/diverged-logo.png"><img src="/kit/thumb/diverged-logo.webp" width="900" height="176" alt="Diverged logo" loading="lazy"><span>Logo, transparent PNG</span></a>
<a href="/kit/diverged-symbol.png"><img src="/kit/thumb/diverged-symbol.webp" width="320" height="320" alt="Diverged symbol: three orange chevrons pointing up" loading="lazy"><span>Symbol</span></a>
<a href="/kit/diverged-key-art.jpg" class="wide"><img src="/kit/thumb/diverged-key-art.webp" width="1200" height="388" alt="Key art" loading="lazy"><span>Key art without the logo, 3840 x 1240</span></a>
</div>
'''
    privacy = f'''<h1>Privacy</h1>
<p class="intro">We collect as little as we can. This page covers playdiverged.com and the emails you send us. It was last changed on 4 December 2026.</p>
<h2>When you visit this website</h2>
<p>There are no cookies, no ads and no accounts here. We count visits with Cloudflare Web Analytics. It tells us which pages were opened, which website people came from, their country, the kind of browser and device, and how fast the page loaded. We only see totals. It saves nothing on your device and doesn't follow you to other websites.</p>
<p>The website is hosted on GitHub Pages. GitHub records visitors' IP addresses to keep its service safe. We can't see those records. You can read <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a> and <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare's privacy policy</a>.</p>
<h2>When you go to Steam</h2>
<p>Our links to Steam carry a label that says you came from this website. Steam shows us how many people that was, but not who they were. What you do on Steam is covered by <a href="https://store.steampowered.com/privacy_agreement/">Valve's privacy policy</a>.</p>
<h2>When you join our Discord</h2>
<p>We can see your Discord name and what you post there. Discord runs the service, so <a href="https://discord.com/privacy">Discord's privacy policy</a> applies.</p>
<h2>When you write to us</h2>
<p>We get your email address and whatever you put in the message. We use it to answer you and to fix the problem you wrote about, and for nothing else. Our email runs on Google Workspace. Ask us to delete your emails and we will.</p>
<h2>When you play the game</h2>
<p>The game isn't out yet. Before you can play the demo or the game, we'll add what it stores here, such as your player ID and your saved progress on our servers.</p>
<h2>What you can ask for</h2>
<p>You can ask what we have about you, and ask us to correct or delete it. Write to {MAIL}.</p>
<p>Hydrogen Games is responsible for the information described here. If we change how any of this works, we'll change this page and its date.</p>
'''
    for p, t, d, b in (('press', 'Press and creators', 'Screenshots, trailer, logo and facts about Diverged, an open world survival game on an alien planet.', press),
                       ('privacy', 'Privacy', 'What playdiverged.com collects, and what it does not.', privacy)):
        open(p + '.html', 'w', encoding='utf8', newline='\n').write(page(p, t, d, b, stats))
    open('robots.txt', 'w', newline='\n').write('User-agent: *\nAllow: /\n\nSitemap: https://playdiverged.com/sitemap.xml\n')
    open('sitemap.xml', 'w', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://playdiverged.com/{p}</loc></url>\n' for p in ('', 'press', 'privacy')) + '</urlset>\n')
