from pathlib import Path
import base64

root = Path('/vercel/share/v0-project')
assets = Path('/vercel/share/artifacts/wedding-html')
media = root / '.next/dev/static/media'
def data(path, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode('ascii')
css = (root / 'app/globals.css').read_text()
css = css[css.index(':root {'):]
css = css.replace("url('/wedding-storybook.png')", 'var(--storybook-image)').replace("url('/wedding-cover.png')", 'var(--cover-image)').replace("url('/book-cover.png')", 'var(--book-image)')
fonts = {'cormorant': '6f3ab718e3727c1a-s.p.3huc2loe0ie8a.woff2', 'script': '42b34334b62e1e5a-s.p.3rqg0w444aekk.woff2', 'devanagari': 'd6e334daf5b2c188-s.p.3rq1nctk1ht9e.woff2'}
font_css = ''.join('@font-face{font-family:%s;src:url(%s) format("woff2");font-display:swap;%s}' % (name, data(media / filename, 'font/woff2'), 'font-weight:400 700;' if name == 'cormorant' else 'font-weight:400;') for name, filename in fonts.items())
variables = ':root{--font-cormorant:cormorant;--font-script:script;--font-devanagari:devanagari;--storybook-image:url("%s");--cover-image:url("%s");--book-image:url("%s");}' % tuple(data(assets / name, 'image/jpeg') for name in ['storybook.jpg', 'scene.jpg', 'book.jpg'])
css = font_css + variables + css + '\nbody{font-family:var(--font-cormorant),Georgia,serif;}' + (assets / 'gallery.css').read_text()
petals = ''.join('<span style="left:%s%%;animation-delay:%ss;animation-duration:%ss"></span>' % ((i * 37 + 7) % 100, round((i * .73) % 8, 2), 7 + i % 5) for i in range(15))
html = (assets / 'template.html').read_text().replace('__STYLES__', css).replace('__PETALS__', petals).replace('__AUDIO__', data(root / 'public/wedding-music.mp3', 'audio/mpeg'))
for placeholder, filename in {'__VISHAL_PORTRAIT__': 'vishal-portrait-small.jpg', '__AMISHA_PORTRAIT__': 'amisha-portrait-small.jpg', '__VISHAL_TEMPLE__': 'vishal-temple-small.jpg', '__AMISHA_CLOSEUP__': 'amisha-closeup-small.jpg'}.items():
    html = html.replace(placeholder, data(assets / filename, 'image/jpeg'))
(assets / 'vishal-amisha-wedding.html').write_text(html)
print('HTML bytes:', len(html.encode()))
