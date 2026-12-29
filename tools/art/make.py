"""Draws the backgrounds of the swipe page into assets/backgrounds and lists them in src/feed/pictures.ts and src/feed/catalogue.ts.
Run: .tools/art/bin/python -B tools/art/make.py   (needs numpy and pillow, about a minute)
With names it only draws an overview of those into .cache/overview.png:   make.py gen-eden psa-deer"""
import json, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixel, story, kit
import scenes_law, scenes_prophets, scenes_new

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); OUT = os.path.join(ROOT, 'assets', 'backgrounds')
LIGHT, DARK = ('#FFF9EE', '#FFF1DA'), ('#22281F', '#33392C')     # the same inks as in src/feed/scenes.ts
TEXT_FROM = 73                                                    # the app never writes below this height (of 240)
def light(rgb): c = np.asarray(rgb, float) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); return c @ [.2126, .7152, .0722]
def contrast(a, b): return (np.maximum(a, b) + .05) / (np.minimum(a, b) + .05)
def readable(im, day, file):
    a = np.asarray(im)[:round(2160 * (1 - TEXT_FROM / 240)):3, ::3]
    for ink in DARK if day else LIGHT:
        ok = (contrast(light(a), light([int(ink[i:i + 2], 16) for i in (1, 3, 5)])) >= 4.5).mean()
        assert ok > .985, f'{file}: {ink} can only be read on {ok:.1%} of the sky'
def is_day(name): return story.DAY[name] if name in story.PICTURES else kit.day_of(name)

def make(name):
    """All files of one scene. Block prints have no sky and no grain, so dark and black share a file."""
    old, day, lines = name in story.PICTURES, is_day(name), []
    for look in (['day'] if day else []) + ['dark']:
        p = story.paint(name, look == 'dark', False) if old else kit.draw_story(name, look); im, file = p.flat(), f'story-{name}-{look}.webp'; assert im.size == (1080, 2160)
        for sky in (p.sky,) if look == 'day' else (p.sky, '#000000'): under = Image.new('RGBA', im.size, sky); under.alpha_composite(im); readable(under.convert('RGB'), look == 'day', file)
        im.save(f'{OUT}/{file}', lossless=True, method=4, quality=80); lines.append((f'story-{name}-{look}', file, p.sky))
    for look in (['day'] if day else []) + ['night', 'black']:
        im = (pixel.draw(name, look == 'night', look == 'black') if old else kit.draw_pixel(name, look)).convert('RGB'); file = f'pixel-{name}-{look}.webp'; assert im.size == (1080, 2160)
        readable(im, look == 'day', file); im.save(f'{OUT}/{file}', lossless=True, method=4, quality=80); lines.append((f'pixel-{name}-{look}', file, '#%02x%02x%02x' % im.getpixel((2, 2))))
        if look != 'black':
            im = pixel.draw(name, look == 'night', False, True) if old else kit.draw_pixel(name, look, True); file = f'clear-{name}-{look}.webp'; im.save(f'{OUT}/{file}', lossless=True, method=4, quality=80); lines.append((f'clear-{name}-{look}', file, ''))
    return lines
def small(name):
    look = 'day' if is_day(name) else 'night'; old = name in story.PICTURES
    a = (story.paint(name, look != 'day', False) if old else kit.draw_story(name, look)).finish(); b = pixel.draw(name, look != 'day', False) if old else kit.draw_pixel(name, look)
    return [x.convert('RGB').crop((0, 1080, 1080, 2160)).resize((270, 270), Image.LANCZOS if x is a else Image.BOX) for x in (a, b)]
def overview(names, file, columns=16):
    with Pool(12) as pool: ims = pool.map(small, names)
    o = Image.new('RGB', (min(columns, len(names)) * 274, -(-len(names) // columns) * 552), '#888')
    for i, pair in enumerate(ims): [o.paste(x, (i % columns * 274, i // columns * 552 + k * 274)) for k, x in enumerate(pair)]
    o.save(file)

if __name__ == '__main__':
    if sys.argv[1:]: overview(sys.argv[1:], os.path.join(ROOT, '.cache', 'overview.png'), 8); sys.exit()
    names = list(story.PICTURES) + list(kit.SCENES)
    with Pool() as pool: done = [l for ls in pool.map(make, names, 4) for l in ls]
    story.grain().save(f'{OUT}/grain.webp', lossless=True, method=6)
    keep = {f for _, f, _ in done} | {'grain.webp'}
    for f in os.listdir(OUT):
        if f not in keep and f.startswith(('story-', 'pixel-', 'clear-')): os.remove(f'{OUT}/{f}')
    with open(os.path.join(ROOT, 'src', 'feed', 'pictures.ts'), 'w') as f:
        f.write('/** Written by tools/art/make.py. `top` is the colour of the sky. Every picture is only looked up when it is shown, that saves time at the start. */\nexport const PICTURES: Record<string, { file: () => number; top: string }> = {\n' + ''.join(f"  '{k}': {{ file: () => require('../../assets/backgrounds/{file}'), top: '{top}' }},\n" for k, file, top in done if top) + '};\n/** The pixel pictures without their sky, 1080 x 657, for widgets with a clear background. */\nexport const CLEAR: Record<string, () => number> = {\n' + ''.join(f"  '{k[6:]}': () => require('../../assets/backgrounds/{file}'),\n" for k, file, top in done if not top) + '};\n')
    with open(os.path.join(ROOT, 'src', 'feed', 'catalogue.ts'), 'w') as f:
        f.write('/** Written by tools/art/make.py from the scenes in tools/art/scenes_*.py: name, book, chapters it tells (from, to), words that call it. */\nexport const CATALOGUE: [name: string, book: number, told: [number, number][], words: string][] = [\n'
                + ''.join('  ' + json.dumps([n, s['book'], s['told'], s['words']]) + ',\n' for n, s in kit.SCENES.items()) + '];\n/** These also have a bright version. */\nexport const BY_DAY = new Set(' + json.dumps([n for n in names if is_day(n)]) + ');\n')
    size = {k: sum(os.path.getsize(f'{OUT}/{x}') for x in keep if x.startswith(k)) / 1e6 for k in ('story', 'pixel', 'clear', 'grain')}
    print(len(names), 'scenes,', len(keep), 'files,', {k: round(v, 2) for k, v in size.items()}, 'MB')
