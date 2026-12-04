# makes kit/ (full-size files, thumbnails, the zip) from the game repo's marketing folder. Run: python make_press.py
import os, shutil, zipfile
from PIL import Image
G = os.path.expanduser('~/terrain/')
S = G + 'documents/game/marketing/steam/'
L = G + 'terrain-playground/Captures/DivergedLogos/'
SHOTS = ['01-buggy', '02-heli-planet', '05-mining3', '03-storm', '04-jetpack', '06-walls', '08-sunflowers', '15-rifle2', '10-heli-jungle', '18-snow', '22-island-swamp']
NAMES = ['dune-buggy', 'planet-and-vtol', 'mining-cobalt', 'red-jungle-storm', 'jetpack-sunset', 'home-power-room', 'sunflowers', 'night-hunt', 'vtol-red-jungle', 'snow', 'sky-island']
shutil.rmtree('kit', ignore_errors=True); os.makedirs('kit/thumb')
out = []
def jpg(im, n, q=90): im.convert('RGB').save(f'kit/{n}', quality=q, optimize=True, progressive=True); out.append(n)
def thumb(im, n, w): im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f'kit/thumb/{n}.webp', quality=80)
for s, n in zip(SHOTS, NAMES):
    im = Image.open(S + f'screenshots/shortlist/{s}.jpg'); n = 'diverged-' + n
    jpg(im, n + '.jpg'); thumb(im, n, 640)
im = Image.open(S + 'ingame/library_hero.png'); jpg(im, 'diverged-key-art.jpg', 92); thumb(im, 'diverged-key-art', 1200)
im = Image.open(L + 'diverged-logo-14-transparent.png'); im.save('kit/diverged-logo.png', optimize=True); out.append('diverged-logo.png'); thumb(im, 'diverged-logo', 900)
im = Image.open(L + 'diverged-symbol.png').convert('RGB'); im.save('kit/diverged-symbol.png', optimize=True); out.append('diverged-symbol.png'); thumb(im, 'diverged-symbol', 320)
with zipfile.ZipFile('kit/diverged-press-kit.zip', 'w', zipfile.ZIP_STORED) as z:
    for n in out: z.write('kit/' + n, 'Diverged press kit/' + n)
print(len(out), os.path.getsize('kit/diverged-press-kit.zip') // 1000000, 'MB')
