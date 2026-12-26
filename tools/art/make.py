"""Draws the backgrounds of the swipe page into assets/backgrounds and lists them in src/feed/pictures.ts.
Run: .tools/art/bin/python -B tools/art/make.py   (needs numpy and pillow)"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixel, story

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); OUT = os.path.join(ROOT, 'assets', 'backgrounds'); os.makedirs(OUT, exist_ok=True)
LIGHT, DARK = ('#FFF9EE', '#FFF1DA'), ('#22281F', '#33392C')     # the same inks as in src/feed/scenes.ts
TEXT_FROM = 73                                                    # the app never writes below this height (of 240)
def light(rgb): c = np.asarray(rgb, float) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); return c @ [.2126, .7152, .0722]
def contrast(a, b): return (np.maximum(a, b) + .05) / (np.minimum(a, b) + .05)

lines, size = [], 0
for kind, art in (('story', story), ('pixel', pixel)):
    for name in art.PICTURES:
        for look in ('day', 'night', 'black') if art.DAY[name] else ('night', 'black'):
            im = art.draw(name, look == 'night', look == 'black').convert('RGB'); file = f'{kind}-{name}-{look}.webp'
            assert im.size == (1080, 2160)
            a = np.asarray(im)[:round(2160 * (1 - TEXT_FROM / 240)):3, ::3]
            for ink in DARK if look == 'day' else LIGHT:
                ok = (contrast(light(a), light([int(ink[i:i + 2], 16) for i in (1, 3, 5)])) >= 4.5).mean()
                assert ok > .985, f'{file}: {ink} can only be read on {ok:.1%} of the sky'
            im.save(f'{OUT}/{file}', **(dict(lossless=True, method=6) if kind == 'pixel' else dict(quality=82, method=6)))
            size += os.path.getsize(f'{OUT}/{file}'); top = '#%02x%02x%02x' % im.getpixel((2, 2))
            lines.append(f"  '{kind}-{name}-{look}': {{ file: require('../../assets/backgrounds/{file}'), top: '{top}' }},")
open(os.path.join(ROOT, 'src', 'feed', 'pictures.ts'), 'w').write('/** Written by tools/art/make.py. `top` is the colour of the upper edge. */\nexport const PICTURES: Record<string, { file: number; top: string }> = {\n' + '\n'.join(lines) + '\n};\n')
print(len(lines), 'pictures,', round(size / 1e6, 2), 'MB')
