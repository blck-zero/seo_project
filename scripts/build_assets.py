"""Regenerate delivery assets after editing css/style.css or js/main.js.
Run from any directory with Python 3. No third-party dependencies required.
"""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
css = (ROOT / 'css/style.css').read_text()
# Conservative whitespace compression preserves strings and calc spacing.
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = '\n'.join(line.strip() for line in css.splitlines() if line.strip())
css = re.sub(r'\s*([{};])\s*', r'\1', css).strip()
css_hash = hashlib.sha256(css.encode()).hexdigest()[:12]
css_name = f'style.{css_hash}.css'
(ROOT / 'css' / css_name).write_text(css + '\n')
js = (ROOT / 'js/main.js').read_text()
js_hash = hashlib.sha256(js.encode()).hexdigest()[:12]
js_name = f'main.{js_hash}.js'
(ROOT / 'js' / js_name).write_text(js)
for page in ROOT.glob('**/index.html'):
    source = page.read_text()
    if page == ROOT / 'index.html':
        style = '<style id="homepage-styles">' + css + '</style>'
        if '<style id="homepage-styles">' in source:
            source = re.sub(r'<style id="homepage-styles">.*?</style>', lambda _: style, source, flags=re.S)
        else:
            source = re.sub(r'<link rel="stylesheet" href="/?css/style(?:\.[a-f0-9]+)?\.css">', lambda _: style, source)
    else:
        source = re.sub(r'href="/?css/style(?:\.[a-f0-9]+)?\.css"', f'href="/css/{css_name}"', source)
    source = re.sub(r'src="/?js/main(?:\.[a-f0-9]+)?\.js"', f'src="/js/{js_name}"', source)
    page.write_text(source)
print(f'Generated {css_name} ({len(css.encode())} bytes) and {js_name}.')
