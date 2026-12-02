"""Download self-hosted WOFF2 fonts. Chinese faces are subset to the characters the built pages use.
Run after pages.py:  python3 _build/fonts.py"""
import re, pathlib, urllib.request, urllib.parse, glob
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'fonts'
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36'}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read()

def latin(family, weight, name):
    css = get('https://fonts.googleapis.com/css2?family=%s:wght@%s&display=swap' % (family.replace(' ', '+'), weight)).decode()
    # take the block labelled /* latin */
    m = re.search(r'/\* latin \*/\s*@font-face\s*{[^}]*?url\((.*?)\)', css)
    (OUT / name).write_bytes(get(m.group(1)))

def chinese(family, weight, name, text):
    q = urllib.parse.quote(text)
    css = get('https://fonts.googleapis.com/css2?family=%s:wght@%s&text=%s' % (family.replace(' ', '+'), weight, q)).decode()
    url = re.search(r'url\((.*?)\)', css).group(1)
    (OUT / name).write_bytes(get(url))

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    latin('Baloo 2', 800, 'baloo2-800.woff2')
    latin('Gochi Hand', 400, 'gochi-400.woff2')
    latin('Albert Sans', 400, 'albert-400.woff2')
    latin('Albert Sans', 700, 'albert-700.woff2')
    text = ''
    for f in glob.glob(str(ROOT / 'zh' / '*.html')) + [str(ROOT / 'assets' / 'main.js')]:
        text += pathlib.Path(f).read_text()
    han = ''.join(sorted(set(c for c in text if ord(c) > 0x2e80))) + '正'
    print(len(han), 'CJK characters')
    chinese('Noto Sans TC', 400, 'notosanstc-400.woff2', han)
    chinese('Noto Sans TC', 700, 'notosanstc-700.woff2', han)
    chinese('Huninn', 400, 'huninn-400.woff2', han)
    for p in sorted(OUT.iterdir()): print(p.name, p.stat().st_size)
