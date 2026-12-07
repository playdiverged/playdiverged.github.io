# Writes index.html from the lists below, and the other pages from pages.py. Run: python build.py
import json, pages
LIVE = False  # True once the Steam page is public: shows the wishlist buttons

BIOMES = [
 ('jungle', 'Red jungle', 'NW', "The grass is crimson and the trees stand up on their roots. It glows at night. It's the prettiest place on the planet, and the rain is radioactive.", 7, 10, 'Bring pills'),
 ('dunes', 'The dunes', 'N', "Orange sand all the way down to the sea, with nothing on it but your own footprints.", 0, 10, 'Mind the spiders'),
 ('swamp', 'The swamp', 'NE', "Still black water, trees with swollen feet and a lot of fireflies. Go slowly, and keep your legs in the boat.", 0, 10, 'Leeches'),
 ('elderwood', 'Elderwood', 'E', "The trunks are too wide to see around, and the mist comes in at dusk. Some of the mushrooms light the way. They don't say where to.", 0, 10, "You're not the only one here"),
 ('sandwoods', 'Sandwoods', 'SE', "Where the forest meets the beach. Find a good root to sit on and watch the sun go into the water.", 0, 10, 'You may lose track of time'),
 ('island', 'The island in the sky', 'S', "It just hangs there. The waterfalls turn to mist before they reach the ground, and the view is worth the climb.", 0, 2, 'Bring a mask'),
]
CRAFT = [
 ('build', 'Building', 'hammer', 'Your first house will be made of sticks', "You'll be proud of it anyway. Later you can swap it for wood, concrete or metal, one wall at a time, until it's the sort of place people stop to look at.", ['build.tp.wall', 'build.wd.wall', 'build.cc.wall', 'build.mt.wall', 'shovel', 'blueprint.scroll']),
 ('power', 'Power', 'solar.large', 'Get the lights on', "It starts with one solar panel and one lamp. Point the panel at the sun, run a cable, and wait for the first evening you don't spend in the dark.", ['solar.large', 'wind.turbine', 'battery.medium', 'power.inverter', 'light.ceiling']),
 ('farm', 'Farming', 'seed.sunflower', 'Grow something', "Sow a few seeds, set up the water and the lights, and cross your best plants to get better ones. Put a beehive in the corner while you're at it.", ['seed.sunflower', 'seed.coilfruit', 'planter.box', 'farm.sprinkler', 'grow.light', 'beehive', 'honey.jar']),
 ('machines', 'Machines', 'constructor.small', 'Let the machines do it', "Ore goes in at one end and parts come out at the other. You'll stand there and watch it for longer than you planned to.", ['smelter', 'conveyor', 'conveyor.splitter', 'constructor.small', 'cobalt.ingot']),
 ('drones', 'Drones', 'drone.cargo', 'Send something else', "Pay for a drilling platform, point at it on the map and let your drones do the flying. They come home with the ore.", ['drone.cargo', 'drone.station', 'farm.drone.platform']),
 ('computers', 'Computers', 'server.rack', 'Write some code', "The computers in the game run real Lua. Watch your cameras, switch your lights, or wake yourself up when somebody walks through a laser. Not your thing? The lights have a switch too.", ['server.rack', 'display.large', 'camera.security', 'sensor.laser', 'network.extender']),
 ('home', 'Home', 'decor.scrap.throne', 'Make it yours', "Armchairs, a telescope, a robot gnome, a throne made of scrap. Put your favourite camera on the big screen and sit down for a bit.", ['decor.scrap.throne', 'decor.plush.kupolobrach', 'decor.robot.gnome', 'decor.telescope', 'decor.boombox', 'decor.snow.globe']),
 ('teleport', 'Teleport', 'teleporter', 'Skip the walk', "Step into the light in the dunes and step out in the red jungle. Give each one a good name, or you'll end up in the wrong place.", ['teleporter', 'part.circuit', 'power.inverter']),
]
RIDES = [
 ('buggy', 'Buggy', "Point it at a dune and don't lift your foot."),
 ('train', 'Train', "It goes all the way round the coast. Sit by the window."),
 ('boat', 'Boat', "Good for the swamp. Better at sunset."),
 ('vtol', 'VTOL', "Two tilting rotors and a lot of noise. Lands almost anywhere."),
 ('jetpack', 'Jetpack', "Hold space. Watch your fuel."),
 ('glider', 'Hang glider', "Jump off the island and see how far you get."),
 ('ferry', 'Sky ferry', "It flies itself. Pick a seat and look down."),
]


def vid(n, c=''):
    return f'<video class="{c}" muted loop playsinline preload="none" poster="img/poster-{n}.webp" data-src="video/{n}.mp4" aria-hidden="true" tabindex="-1"></video>'

def bar(label, n, cls):
    cells = ''.join('<i class="on"></i>' if i < n else '<i></i>' for i in range(10))
    return f'<div class="stat"><span>{label}</span><span class="cells {cls}" role="img" aria-label="{n} out of 10">{cells}</span></div>'

def on(i): return ' on' if i == 0 else ''
def yes(i): return 'true' if i == 0 else 'false'
def each(f, xs): return '\n'.join(f(i, x) for i, x in enumerate(xs))

def place(i, b):
    n, name, d, t, rad, oxy, note = b
    return f'''<article class="place{on(i)}" id="place-{n}" role="tabpanel" aria-labelledby="way-{n}">
  <div class="place-text"><h3>{name}</h3><p>{t}</p></div>
  <div class="card conditions"><h4>Conditions</h4>{bar('Radiation', rad, 'bad')}{bar('Oxygen', oxy, 'water')}<p class="note">{note}</p></div>
</article>'''

def way(i, b): return f'<button class="way" id="way-{b[0]}" role="tab" aria-selected="{yes(i)}" aria-controls="place-{b[0]}"><b>{b[2]}</b><span>{b[1]}</span></button>'
def cat(i, c): return f'<button class="cat" id="cat-{c[0]}" role="tab" aria-selected="{yes(i)}" aria-controls="make-{c[0]}"><img src="img/items/{c[2]}.webp" width="40" height="40" alt="" loading="lazy">{c[1]}</button>'

def make(i, c):
    slots = ''.join(f'<span class="slot"><img src="img/items/{k}.webp" width="56" height="56" alt="" loading="lazy"></span>' for k in c[5])
    return f'''<article class="make{on(i)}" id="make-{c[0]}" role="tabpanel" aria-labelledby="cat-{c[0]}">
  <div class="screen">{vid(c[0])}</div>
  <div class="detail"><h3>{c[3]}</h3><p>{c[4]}</p><div class="slots">{slots}</div></div>
</article>'''

def key(i, r): return f'<button class="slot key" aria-pressed="{yes(i)}" aria-label="{r[1]}"><kbd>{i + 1}</kbd><img src="img/slot-{r[0]}.webp" width="80" height="80" alt="" loading="lazy"></button>'
def ride(i, r): return f'<p class="ride{on(i)}"><b>{r[1]}</b>{r[2]}</p>'
def back(i, b): return vid(b[0], 'bg' + on(i))

STEAM = 'https://store.steampowered.com/app/2130270/Diverged/?utm_source=playdiverged&amp;utm_medium=web&amp;utm_campaign=website'  # tagged: Steamworks counts visits + wishlists from the site
# Cloudflare Web Analytics (account admin@playdiverged.com): visit counts, no cookies
STATS = '''<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "bdf943ebca494141a583fd3b884a1ee2"}'></script>'''
GAME = json.dumps({'@context': 'https://schema.org', '@type': 'VideoGame', 'name': 'Diverged', 'url': 'https://playdiverged.com/', 'image': 'https://playdiverged.com/img/share.jpg',
 'description': 'Open world survival on an alien planet. Land, explore, build a home, farm, wire up your base and meet the locals, on your own or with friends.',
 'genre': ['Survival', 'Open world', 'Base building'], 'gamePlatform': 'PC', 'operatingSystem': 'Windows', 'playMode': ['SinglePlayer', 'CoOp', 'MultiPlayer'],
 'author': {'@type': 'Organization', 'name': 'Hydrogen Games'}, 'publisher': {'@type': 'Organization', 'name': 'Hydrogen Games'}})  # for Google
TRAILER = 'href="video/diverged-trailer.mp4" data-trailer'
def cta(c=''):
    if LIVE: return f'<a class="btn {c}" href="{STEAM}">Wishlist on Steam</a>'
    return f'<a class="btn {c}" {TRAILER}>Watch the trailer</a>'
second = f'<a class="btn big ghost" {TRAILER}>Watch the trailer</a>' if LIVE else ''

HTML = f'''<!doctype html>
<!-- Made by build.py: change the text there. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Diverged: open world survival on an alien planet</title>
<meta name="description" content="Your ark ship reaches Kepler years after the colony there went quiet. Land on a strange and beautiful planet, and make a home.">
<link rel="canonical" href="https://playdiverged.com/">
<meta property="og:type" content="website">
<meta property="og:title" content="Diverged">
<meta property="og:description" content="Nobody has heard from Kepler in years. You're about to land there.">
<meta property="og:url" content="https://playdiverged.com/">
<meta property="og:image" content="https://playdiverged.com/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b1522">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/img/icon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/img/icon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="img/icon-180.png">
<link rel="preload" href="fonts/oxanium-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css?v=8">
<script type="application/ld+json">{GAME}</script>
<script src="site.js?v=8" defer></script>
</head>
<body>
<a class="skip" href="#world">Skip to content</a>
<header class="bar">
  <a class="home" href="#top" aria-label="Diverged, back to top"><img src="img/logo.webp" width="1280" height="250" alt=""></a>
  <button class="menu" aria-expanded="false" aria-controls="tabs">Menu</button>
  <nav id="tabs" aria-label="Main">
    <a href="#world">World</a><a href="#creatures">Creatures</a><a href="#crafting">Crafting</a><a href="#travel">Travel</a><a href="#servers">Servers</a><a href="#support">Support</a>
  </nav>
  {cta()}
</header>

<main>
<section class="hero full" id="top">
  <video class="bg" muted loop playsinline autoplay preload="auto" poster="img/poster-hero.webp" src="video/hero.mp4" aria-hidden="true" tabindex="-1"></video>
  <div class="hero-in">
    <h1><img src="img/logo.webp" width="1280" height="250" alt="Diverged" fetchpriority="high"></h1>
    <p class="lead">Nobody has heard from Kepler in years.<br>You're about to land there.</p>
    <div class="actions">{cta('big')}{second}</div>
    <p class="date">Early Access on Steam, July 2027</p>
  </div>
  <button class="pause" aria-pressed="false">Pause video</button>
</section>

<section class="fall" aria-label="How it starts">
  <div class="fall-in full">
    {vid('fall', 'bg')}{vid('landed', 'bg second')}
    <div class="lines">
      <p>You wake up strapped into a seat, falling, with fire outside the window.</p>
      <p>Then there's a hard thump, and it goes quiet.</p>
      <p>People used to live here. Nobody has come to meet you.</p>
    </div>
  </div>
</section>

<section class="world full" id="world">
  <div class="stack">{each(back, BIOMES)}</div>
  <div class="compass"><div class="strip" role="tablist" aria-label="Places">{each(way, BIOMES)}</div></div>
  <h2>Go for a walk</h2>
  <div class="places">{each(place, BIOMES)}</div>
  <button class="turn left" aria-label="Previous place"></button><button class="turn right" aria-label="Next place"></button>
</section>

<section class="creatures" id="creatures">
  <h2>Meet the locals</h2>
  <div class="split">
    <article>{vid('rays', 'bg')}<div><h3>Some will let you watch</h3><p>Big gentle rays glide over the beach in the evening. Giant domes drift past like jellyfish and hum to themselves.</p></div></article>
    <article class="danger">{vid('spider', 'bg')}<div><h3>Some are watching you</h3><p>The spiders crouch before they jump, so you get about half a second. If a worm rears up in front of you, back away slowly.</p></div></article>
  </div>
</section>

<section class="crafting" id="crafting">
  <div class="wrap">
    <h2>Make a home</h2>
    <div class="craft">
      <div class="cats card" role="tablist" aria-label="Crafting">{each(cat, CRAFT)}</div>
      <div class="makes card">{each(make, CRAFT)}</div>
    </div>
  </div>
</section>

<section class="travel full" id="travel">
  <div class="stack">{each(back, RIDES)}</div>
  <h2>Take the long way home</h2>
  <div class="hud">
    <div class="rides" aria-live="polite">{each(ride, RIDES)}</div>
    <div class="hotbar" role="group" aria-label="Vehicles">{each(key, RIDES)}</div>
    <p class="hint">Press 1 to 7</p>
  </div>
</section>

<section class="servers full" id="servers" data-mode="pve">
  <div class="stack">{vid('pve', 'bg on')}{vid('pvp', 'bg')}</div>
  <div class="wrap">
    <h2>Bring a friend, or keep it to yourself</h2>
    <div class="env" role="group" aria-label="Server type"><span>Environment</span><button aria-pressed="true">PvE</button><button aria-pressed="false">PvP</button></div>
    <div class="modes" aria-live="polite">
      <p class="on">Everybody against the planet. Share a farm, swap seeds, and build something silly together.</p>
      <p>Everybody against everybody. Build thick walls, lock your doors, and maybe write a program that watches them for you.</p>
    </div>
    <p class="always">The world carries on while you're asleep. Your crops keep growing, and that hole you dug is still there in the morning.</p>
  </div>
</section>

<section class="end full" id="support">
  {vid('night', 'bg')}
  <div class="wrap">
    <div class="last">
      <img src="img/logo.webp" width="1280" height="250" alt="Diverged" loading="lazy">
      <p>Early Access on Steam, July 2027</p>
      <div class="actions">{cta('big')}<a class="btn big ghost" href="{pages.DISCORD}">Join our Discord</a></div>
    </div>
    <div class="card help">
      <h2>Support</h2>
      <dl>
        <dt>When can I play?</dt><dd>Early Access opens on Steam in July 2027, for Windows.</dd>
        <dt>Is it finished?</dt><dd>Not yet. We think Early Access will take 12 to 18 months, and we'd love your help with it.</dd>
        <dt>How do I reach you?</dt><dd>Write to <a href="mailto:support@playdiverged.com">support@playdiverged.com</a>, or ask on <a href="{pages.DISCORD}">Discord</a>.</dd>
      </dl>
    </div>
  </div>
  <footer>{pages.FOOT}Made by Hydrogen Games. Everything you see here was filmed in the game. This website uses no cookies. We count visits with Cloudflare Web Analytics, which doesn't follow individual visitors. Steam is a trademark of Valve Corporation.</footer>
</section>
</main>

<dialog class="theatre" aria-label="Diverged trailer"><button class="btn" data-close>Close</button><video controls playsinline preload="none" poster="img/trailer-poster.webp"></video></dialog>
{STATS}
</body>
</html>
'''
open('index.html', 'w', encoding='utf8', newline='\n').write(HTML)
print('index.html', len(HTML))
pages.build(LIVE, STEAM, STATS)
