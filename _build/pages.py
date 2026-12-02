"""Build the Wonderbowl concept site (English at /, Traditional Chinese at /zh/).
Run:  python3 _build/pages.py   then  python3 _build/fonts.py  (re-subsets the Chinese fonts)"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
V = '18'  # cache-bust: bump on every CSS/JS change

BUSINESS = {'en': 'Wonderbowl', 'zh': 'Wonderbowl'}
OFFICIAL_URL = 'https://maps.app.goo.gl/sCWmzcvtEZfXeiHs5'   # no website yet: their Google Maps listing
UXC_URL = 'https://ux-circles.com/restaurants'
PHONE = '07394 079586'
TEL = 'tel:+447394079586'
DELIVEROO = 'https://deliveroo.co.uk/menu/leicester/loughborough/wonderbowl-16-baxter-gate'
DIRECTIONS = 'https://www.google.com/maps/dir/?api=1&destination=Wonderbowl%2C+16+Baxter+Gate%2C+Loughborough+LE11+1TG'

def L(en, zh): return {'en': en, 'zh': zh}

# ---------- shared pieces ----------
ARROW = '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'

def concept_bar(lang):
    if lang == 'zh':
        return ('<div class="concept-bar" role="note">\n  <div class="concept-inner">\n'
                f'    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念設計展示，並非<a href="{OFFICIAL_URL}" target="_blank" rel="noopener">{BUSINESS["zh"]}官方網站</a>。</span></p>\n'
                f'    <a class="concept-credit" href="{UXC_URL}" target="_blank" rel="noopener"><span class="concept-by">設計：</span><strong>UX CIRCLES</strong>{ARROW}</a>\n'
                '  </div>\n</div>')
    return ('<div class="concept-bar" role="note">\n  <div class="concept-inner">\n'
            f'    <p class="concept-text"><span class="concept-tag">Concept</span><span class="concept-long">Redesign concept. Not the <a href="{OFFICIAL_URL}" target="_blank" rel="noopener">official {BUSINESS["en"]} website</a>.</span></p>\n'
            f'    <a class="concept-credit" href="{UXC_URL}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong>{ARROW}</a>\n'
            '  </div>\n</div>')

def concept_note(lang):
    if lang == 'zh':
        return f'<p class="concept-note">非官方概念設計：<a href="{UXC_URL}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    return f'<p class="concept-note">Unofficial redesign concept by <a href="{UXC_URL}" target="_blank" rel="noopener">UX CIRCLES</a></p>'

# the "o" of the shop sign: a bowl holding a red 正 seal
def bowl(cls='bowl-o', title=None):
    t = f'<title>{title}</title>' if title else ''
    hidden = '' if title else ' aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 40 40"{hidden} role="img">{t}'
            '<path d="M3 15h34a17 17 0 0 1-34 0z" fill="currentColor"/>'
            '<rect x="11.5" y="13" width="17" height="17" rx="2.5" fill="#cf2e28" stroke="#fff" stroke-width="1.6"/>'
            '<path d="M14.5 16.5h11M20 16.5v10.5M20 21.5h4.5M16.2 21.5v5.5M14 27h12" stroke="#fff" stroke-width="1.7" stroke-linecap="round" fill="none"/>'
            '</svg>')

def wordmark(lang, href):
    return (f'<a class="wordmark" href="{href}" aria-label="Wonderbowl!{" 首頁" if lang=="zh" else " home"}">'
            f'<span aria-hidden="true">Wonderb</span>{bowl()}<span aria-hidden="true">wl!</span></a>')


# ---------- line illustrations, drawn after the hands, sparkles and arrows on Wonderbowl's printed menu ----------
_HAND = ('<path class="fillbg" d="M196 10 C176 10 156 20 142 34 C130 46 116 60 104 70 C96 76 100 88 110 84 C122 78 134 70 144 64 '
         'C138 74 140 86 150 86 C156 86 160 82 164 78 C150 88 132 98 118 104 C108 108 112 120 122 116 C140 110 160 100 176 92 '
         'C190 88 204 82 216 76 Z"/>'
         '<path class="fillbg" d="M196 10 L216 76 L234 70 L214 4 Z"/>'
         '<path d="M134 44 C138 48 138 54 134 58"/><path d="M103 75 C107 74 110 77 109 81"/><path d="M115 107 C119 106 121 109 120 113"/>'
         '<path d="M160 34 C166 42 172 46 180 48"/><path d="M150 68 C154 70 156 74 156 78"/>')
_UTENSIL = {
    'chopsticks': '<path d="M190 20 L20 150"/><path d="M200 60 L30 180"/>',
    'spoon': '<path d="M200 50 L96 128"/><path class="fillbg" d="M98 127 C82 128 56 146 48 164 C42 178 54 188 68 180 C86 170 102 148 100 132 Z"/>',
    'fork': '<path d="M200 50 L84 137"/><path d="M76 128 L92 150"/><path d="M78 130 L56 147M82 135 L60 152M86 141 L64 158M90 146 L68 163"/>',
}
def hand(u, cls=''):
    return f'<svg class="ill hand {cls}" viewBox="0 0 240 200" aria-hidden="true" focusable="false">{_UTENSIL[u]}{_HAND}</svg>'
def sparkle(cls=''):
    return f'<svg class="ill sparkle {cls}" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M20 3 C21 14 26 19 37 20 C26 21 21 26 20 37 C19 26 14 21 3 20 C14 19 19 14 20 3Z"/></svg>'
def arrow(cls=''):
    return f'<svg class="ill arrow {cls}" viewBox="0 0 120 40" aria-hidden="true" focusable="false"><path d="M4 28 C30 34 70 34 112 22"/><path d="M100 14 L113 22 L101 31"/></svg>'

SEAL = '<span class="seal" lang="zh-Hant" title="正 (zhèng): the real thing">正</span>'

def head(lang, page, title, desc):
    base = '../' if lang == 'zh' else ''
    en_url = page if page != 'index.html' else './'
    alt_en = ('../' if lang == 'zh' else '') + (page if page != 'index.html' else '')
    alt_zh = ('' if lang == 'zh' else 'zh/') + (page if page != 'index.html' else '')
    fonts = ['baloo2-800', 'albert-400'] + (['huninn-400', 'notosanstc-400'] if lang == 'zh' else [])
    pre = ''.join(f'<link rel="preload" href="{base}assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in fonts)
    return f'''<!doctype html>
<html lang="{'zh-Hant' if lang=='zh' else 'en-GB'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#1b5ec7">
<link rel="alternate" hreflang="en-GB" href="{alt_en or './'}">
<link rel="alternate" hreflang="zh-Hant" href="{alt_zh or './'}">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
{pre}
<link rel="stylesheet" href="{base}styles.css?v={V}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}assets/img/og.jpg">
</head>'''

def header(lang, page):
    base = '../' if lang == 'zh' else ''
    other = ('../' if lang == 'zh' else 'zh/') + (page if page not in ('index.html', '404.html') else '')
    home = base + ('' if lang == 'en' else 'zh/') or './'
    home = './' if (lang == 'en' and page == 'index.html') else ('index.html' if lang == 'en' else ('./' if page == 'index.html' else 'index.html'))
    if page == '404.html': home = base + ('zh/' if lang == 'zh' else '') or './'
    t = L({'menu': 'Menu', 'visit': 'Visit', 'other': '中文', 'order': 'Order on Deliveroo', 'skip': 'Skip to content'},
          {'menu': '菜單', 'visit': '來店', 'other': 'English', 'order': 'Deliveroo 外送', 'skip': '跳到主要內容'})[lang]
    visit = ('#visit' if page == 'index.html' else 'index.html#visit')
    cur = ' aria-current="page"' if page == 'menu.html' else ''
    return f'''<body class="page-{page.split('.')[0]}">
<a class="skip" href="#main">{t['skip']}</a>
{concept_bar(lang)}
<header class="site-header">
  <div class="wrap header-inner">
    {wordmark(lang, home)}
    <nav class="nav" aria-label="{'主選單' if lang=='zh' else 'Main'}">
      <a href="menu.html"{cur}>{t['menu']}</a>
      <a href="{visit}">{t['visit']}</a>
      <a class="lang" href="{other or './'}" hreflang="{'en-GB' if lang=='zh' else 'zh-Hant'}" lang="{'en' if lang=='zh' else 'zh-Hant'}">{t['other']}</a>
      <a class="btn btn-small nav-order" href="{DELIVEROO}" target="_blank" rel="noopener">{t['order']}</a>
    </nav>
  </div>
</header>'''

def footer(lang):
    base = '../' if lang == 'zh' else ''
    t = L(dict(addr='16 Baxter Gate, Loughborough LE11 1TG', hours='Mon–Fri 4.30–9.30pm · Sat 11.30am–9.30pm · Sun closed',
               walk='Eat in or take away. Walk-ins welcome.', photos='Photos from Wonderbowl’s Google Maps listing.',
               other='中文', otherhref='zh/'),
          dict(addr='16 Baxter Gate, Loughborough LE11 1TG', hours='週一至週五 16:30–21:30 · 週六 11:30–21:30 · 週日公休',
               walk='內用、外帶都可以，不用訂位。', photos='相片取自 Wonderbowl 的 Google 地圖商家頁面。',
               other='English', otherhref='../'))[lang]
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-mark">{bowl('bowl-o big')}<span>Wonderbowl!</span></p>
      <p>{t['walk']}</p>
    </div>
    <div>
      <p><a href="{DIRECTIONS}" target="_blank" rel="noopener">{t['addr']}</a></p>
      <p><a href="{TEL}">{PHONE}</a></p>
      <p>{t['hours']}</p>
    </div>
    <div>
      <p><a href="{DELIVEROO}" target="_blank" rel="noopener">Deliveroo</a> · <a href="{t['otherhref']}" lang="{'en' if lang=='zh' else 'zh-Hant'}">{t['other']}</a></p>
      <p class="small">{t['photos']}</p>
    </div>
  </div>
  <div class="wrap">{concept_note(lang)}</div>
</footer>
<nav class="mobile-bar" aria-label="{'快速操作' if lang=='zh' else 'Quick actions'}">
  <a href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5 9 3l1.6 4.2-2 1.4a11 11 0 0 0 6.8 6.8l1.4-2L21 15l-.5 2.4A3 3 0 0 1 17.6 20 14.6 14.6 0 0 1 4 6.4a3 3 0 0 1 2.6-2.9z"/></svg>{'打電話' if lang=='zh' else 'Call'}</a>
  <a href="{DIRECTIONS}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21zm0-8.5a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/></svg>{'路線' if lang=='zh' else 'Directions'}</a>
  <a class="primary" href="{DELIVEROO}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 15h18a9 9 0 0 1-18 0zM7 4c0 2 2 2 2 4M12 3c0 2 2 2 2 4M17 4c0 2 2 2 2 4"/></svg>{'外送' if lang=='zh' else 'Order'}</a>
</nav>
<script src="{base}assets/main.js?v={V}" defer></script>
</body>
</html>
'''

def img(src, alt, w, h, cls='', lazy=True, base=''):
    c = f' class="{cls}"' if cls else ''
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img{c} src="{base}assets/img/{src}.webp" alt="{alt}" width="{w}" height="{h}"{ld}>'

# ---------- map data (walking routes from routing.openstreetmap.de, baked in) ----------
def map_data(lang):
    d = json.loads((ROOT / '_build' / 'routes.json').read_text())
    names = L({'station': 'Loughborough station', 'market': 'Market Place'}, {'station': 'Loughborough 火車站', 'market': 'Market Place 市集廣場'})[lang]
    walk = L('{} min walk', '步行 {} 分鐘')[lang]
    d['places'] = [dict(p, name=names[p['id']], walk=walk.format(p['mins'])) for p in d['places']]
    d['home']['label'] = 'Wonderbowl!'
    d['home']['note'] = '16 Baxter Gate'
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))

WINDOW_WORDS = ['rice', 'noodles', 'sushi', 'snacks']

def window_letters():
    cols = ''.join('<span class="col">' + ''.join(f'<span data-l="{c}"></span>' for c in w) + '</span>' for w in WINDOW_WORDS)
    return f'<div class="letters" aria-hidden="true">{cols}</div>'

# ---------- dishes ----------
DISHES = {
 'lurou': dict(img='b-lurou', size=190, sec='rice', name=L('Braised pork rice', '滷肉飯'), zh='滷肉飯',
               d=L('Soy-braised minced pork over rice, with a braised egg and pickled radish.', '醬油慢滷的肉燥淋在白飯上，配滷蛋和黃蘿蔔。')),
 'poke': dict(img='b-poke', size=215, sec='rice', name=L('Salmon poke bowl', '鮭魚波奇碗'), zh='鮭魚波奇碗',
               d=L('Salmon, edamame, avocado and cucumber, finished with fried shallots.', '鮭魚、毛豆、酪梨、小黃瓜，撒上油蔥酥。')),
 'curry': dict(img=None, sec='rice', name=L('Japanese curry', '日式咖哩'), zh='日式咖哩',
               d=L('On the menu alongside the Taiwanese dishes. Ask at the counter what’s in it today.', '台灣菜之外也有日式咖哩，今天的配料可以在櫃台問。')),
 'beef': dict(img='b-beef-noodle-top', size=295, sec='noodles', name=L('Beef noodle soup', '牛肉麵'), zh='牛肉麵',
               d=L('Braised beef, pak choi and pickled mustard greens in a dark, slow-cooked broth.', '紅燒牛肉、青江菜、酸菜，湯頭慢熬。')),
 'ramen': dict(img='b-ramen', size=368, sec='noodles', name=L('Tonkotsu ramen', '豚骨拉麵'), zh='豚骨拉麵',
               d=L('Pork bone broth, rolled pork belly, a soft-boiled egg, nori and spring onion.', '豚骨湯底、叉燒、溏心蛋、海苔和蔥花。')),
 'drynoodle': dict(img='b-dry-noodles', size=337, sec='noodles', name=L('Noodles with minced pork', '肉燥麵'), zh='肉燥麵',
               d=L('Noodles tossed with braised minced pork, bean sprouts and chives.', '麵條拌肉燥、豆芽菜和韭菜。')),
 'don': dict(img='b-kaisendon', size=273, sec='sushi', name=L('Seafood don', '海鮮丼'), zh='海鮮丼',
               d=L('Salmon, tuna and white fish over sushi rice, with salmon roe and shiso.', '鮭魚、鮪魚、白肉魚鋪在醋飯上，加鮭魚卵和紫蘇葉。')),
 'sushi': dict(img=None, sec='sushi', name=L('Sushi', '壽司'), zh='壽司',
               d=L('Made in the kitchen for eating in or taking away.', '店裡現做，內用外帶都可以。')),
 'popcorn': dict(img='chicken-1', size=1200, h=675, sec='snacks', name=L('Taiwanese popcorn chicken', '鹽酥雞'), zh='鹽酥雞',
               d=L('Bite-size fried chicken with crisp fried basil, served in a paper boat.', '一口大小的炸雞配酥炸九層塔，裝在紙船裡。')),
 'kfc': dict(img=None, sec='snacks', name=L('Korean spicy fried chicken', '韓式辣炸雞'), zh='韓式辣炸雞',
               d=L('Fried chicken in a sweet, spicy glaze.', '甜辣醬汁裹上炸雞。')),
 'pickles': dict(img='b-pickles', size=172, sec='snacks', name=L('Taiwanese pickled cabbage', '台式泡菜'), zh='台式泡菜',
               d=L('Crunchy cabbage and carrot in a sweet-sour pickle, on the side.', '高麗菜和紅蘿蔔，酸甜爽脆的小菜。')),
}

NEW_DISHES = [
 dict(id='kimchi-fried-rice', img='new-friedrice', hand='spoon', price='£12', chilli=True,
      name=L('Kimchi & pork belly fried rice', '泡菜五花肉炒飯'), zh='泡菜五花肉炒飯',
      d=L('Kimchi with pork belly and eggs.', '泡菜、五花肉和蛋一起炒。')),
 dict(id='kung-pao-prawn', img='new-kungpao', hand='chopsticks', price=None, chilli=True,
      name=L('Kung pao prawn rice bowl', '宮保蝦仁飯'), zh='宮保蝦仁飯',
      d=L('King prawns, vegetables and peanuts in a tangy, sweet sauce, with or without chilli.', '大蝦、蔬菜和花生，酸甜醬汁，可選辣或不辣。')),
 dict(id='pork-chop', img='new-porkchop', hand='fork', price='£13.5', chilli=False,
      name=L('Taiwan thick-cut pork chop rice bowl', '台灣厚切排骨飯'), zh='台灣厚切排骨飯',
      d=L('Deep-fried thick-cut pork chop soaked in braised pork sauce, with a braised egg and wok-fried dried radish.', '酥炸厚切排骨浸滷肉汁，配滷蛋和炒菜脯。')),
]

SECTIONS = [('rice', L('Rice', '飯')), ('noodles', L('Noodles', '麵')), ('sushi', L('Sushi', '壽司')), ('snacks', L('Snacks', '小吃'))]

# ---------- pages ----------
def index(lang):
    b = '../' if lang == 'zh' else ''
    T = L(dict(
        title='Wonderbowl! · Taiwanese kitchen on Baxter Gate, Loughborough',
        desc='Beef noodle soup, braised pork rice, ramen, sushi and popcorn chicken at 16 Baxter Gate, Loughborough. Eat in or take away.',
        h1=f'Taiwanese bowls, the {SEAL} kind',
        lead='Beef noodle soup, braised pork rice, ramen and fried chicken on Baxter Gate, Loughborough.',
        b1='See the menu', b2=f'Call {PHONE}',
        proof='Food hygiene rating 5 · Closed Sundays',
        seal_note='正 (zhèng): the real thing',
        bowls_h='What comes out of the kitchen', bowls_more='Full menu',
        band_cap='Beef noodle soup with pickled mustard greens',
        snack_h='Popcorn chicken with fried basil',
        snack_p='Taiwan’s night-market snack, in a paper boat. Korean spicy fried chicken is on the menu too.',
        drink_h='Drinks from Taiwan and Japan',
        drink_p='Teas, juices, sodas and beer, in the fridge by the counter.',
        visit_h='Find us on Baxter Gate',
        visit_p='Three minutes’ walk from Market Place. Walk in, there’s no need to book.',
        days=[('Monday – Friday', '4.30 – 9.30pm'), ('Saturday', '11.30am – 9.30pm'), ('Sunday', 'Closed')],
        hours_h='Opening hours', call='Call', dir='Directions', maplink='Open in Google Maps',
        shop_alt='The Wonderbowl! shopfront on Baxter Gate, with rice, noodles, sushi and snacks lettered down the window',
        spread_alt='Wonderbowl dishes from above: ramen, beef noodle soup, braised pork rice, seafood don and a salmon bowl',
        band_alt='A steel bowl of beef noodle soup with braised beef, pak choi and pickled mustard greens',
        chick1_alt='Popcorn chicken with fried basil in a paper boat',
        chick2_alt='Fried chicken with basil and sliced onion',
        fridge_alt='The drinks fridge: Taiwanese teas, aloe drinks, beer and Japanese bottles',
        map_fallback='Map of Baxter Gate, Loughborough',
     ), dict(
        title='Wonderbowl! · Loughborough Baxter Gate 的台灣小館',
        desc='Loughborough Baxter Gate 16 號：牛肉麵、滷肉飯、拉麵、壽司、鹽酥雞，內用外帶都可以。',
        h1='一碗正港台灣味',
        lead='牛肉麵、滷肉飯、拉麵和炸雞，就在 Loughborough 的 Baxter Gate。',
        b1='看菜單', b2=f'打電話 {PHONE}',
        proof='食品衛生評級 5 分 · 週日公休',
        seal_note='',
        bowls_h='今天廚房端出來的', bowls_more='完整菜單',
        band_cap='酸菜牛肉麵',
        snack_h='鹽酥雞配炸九層塔',
        snack_p='台灣夜市的味道，裝在紙船裡。也有韓式辣炸雞。',
        drink_h='台灣和日本的飲料',
        drink_p='茶飲、果汁、汽水和啤酒，就在櫃台旁的冰箱。',
        visit_h='在 Baxter Gate 找到我們',
        visit_p='從 Market Place 走路三分鐘。直接來就好，不用訂位。',
        days=[('週一至週五', '16:30 – 21:30'), ('週六', '11:30 – 21:30'), ('週日', '公休')],
        hours_h='營業時間', call='打電話', dir='路線', maplink='用 Google 地圖開啟',
        shop_alt='Baxter Gate 上的 Wonderbowl! 店面，窗上直寫 rice、noodles、sushi、snacks',
        spread_alt='Wonderbowl 菜色俯拍：拉麵、牛肉麵、滷肉飯、海鮮丼和鮭魚碗',
        band_alt='不鏽鋼碗裝的牛肉麵，有紅燒牛肉、青江菜和酸菜',
        chick1_alt='紙船裝的鹽酥雞配炸九層塔',
        chick2_alt='炸雞配九層塔和洋蔥絲',
        fridge_alt='飲料冰箱：台灣茶飲、蘆薈飲料、啤酒和日本瓶裝飲料',
        map_fallback='Loughborough Baxter Gate 地圖',
     ))[lang]
    h1_extra = ''
    order = ['beef', 'lurou', 'ramen', 'don', 'drynoodle', 'poke']
    HANDS = {'beef': 'chopsticks', 'don': 'spoon', 'poke': 'fork'}
    bowls = ''.join(
        f'<li class="bowl b-{k}"><a href="menu.html#{k}">{hand(HANDS[k]) if k in HANDS else ""}{img(DISHES[k]["img"], "", DISHES[k]["size"], DISHES[k]["size"], base=b)}'
        f'<span class="bowl-name">{DISHES[k]["name"][lang]}{"" if lang=="zh" else f" <span lang=zh-Hant>{DISHES[k]["zh"]}</span>"}</span></a></li>'
        for k in order)
    hours = ''.join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in T['days'])
    main = f'''
<main id="main">
  <section class="window" aria-labelledby="h1">
    <div class="window-frame">
      <div class="frost"></div><div class="clear"></div>
      {window_letters()}
      <div class="window-text">
        {sparkle('sp-1')}{sparkle('sp-2')}
        <h1 id="h1">{T['h1']}</h1>
        {h1_extra}
        <p class="lead">{T['lead']}</p>
        <p class="actions"><a class="btn" href="menu.html">{T['b1']}</a> <a class="btn btn-ghost" href="{TEL}">{T['b2']}</a></p>
        <p class="proof">{T['proof']}</p>
      </div>
      <img class="sr-photo" src="{b}assets/img/spread.webp" alt="{T['spread_alt']}" width="1200" height="675" fetchpriority="high">
    </div>
  </section>

  <section class="table" aria-labelledby="bowls-h">
    <div class="wrap">
      <h2 id="bowls-h">{sparkle()}{T['bowls_h']}{sparkle()}</h2>
      <ul class="bowls">{bowls}</ul>
      <p class="more"><a class="btn btn-light" href="menu.html">{T['bowls_more']} →</a></p>
    </div>
  </section>

  <figure class="band">
    {img('beef-noodle', T['band_alt'], 1200, 800, base=b)}
    <figcaption><span lang="zh-Hant">牛肉麵</span>{'' if lang=='zh' else ' ' + T['band_cap']}</figcaption>
  </figure>

  <section class="snacks wrap" aria-labelledby="snack-h">
    <div class="snack-text">
      <h2 id="snack-h">{T['snack_h']}</h2>
      <p>{T['snack_p']}</p>
    </div>
    <div class="snack-photos">
      {img('chicken-1', T['chick1_alt'], 1200, 675, 'p1', base=b)}
      {img('chicken-2', T['chick2_alt'], 1200, 801, 'p2', base=b)}
    </div>
  </section>

  <section class="drinks" aria-labelledby="drink-h">
    <div class="wrap drinks-inner">
      {img('fridge', T['fridge_alt'], 900, 1200, 'fridge', base=b)}
      <div class="drink-text">
        <h2 id="drink-h">{T['drink_h']}</h2>
        <p>{T['drink_p']}</p>
      </div>
    </div>
  </section>

  <section class="visit" id="visit" aria-labelledby="visit-h">
    <div class="wrap">
      <h2 id="visit-h">{T['visit_h']}</h2>
      <p class="visit-lead">{T['visit_p']}</p>
      <div class="visit-grid">
        <figure class="shop">{img('shopfront', T['shop_alt'], 696, 490, base=b)}</figure>
        <div class="map-box" data-lib="{b}assets/vendor/maplibre/" data-map="{b}assets/map.js?v={V}">
          <div class="map-fallback" role="img" aria-label="{T['map_fallback']}">{bowl('bowl-o pin-fallback')}<span>16 Baxter Gate</span></div>
          <div class="map" id="map"></div>
          <script type="application/json" id="map-data">{map_data(lang)}</script>
        </div>
        <div class="info">
          <address>16 Baxter Gate<br>Loughborough<br>LE11 1TG</address>
          <ul class="walks" id="walks"></ul>
          <h3>{T['hours_h']}</h3>
          <table class="hours">{hours}</table>
          <p class="actions"><a class="btn" href="{TEL}">{T['call']} {PHONE}</a> <a class="btn btn-ghost" href="{DIRECTIONS}" target="_blank" rel="noopener">{T['dir']}</a></p>
        </div>
      </div>
    </div>
  </section>
</main>'''
    return head(lang, 'index.html', T['title'], T['desc']) + header(lang, 'index.html') + main + footer(lang)

def menu(lang):
    b = '../' if lang == 'zh' else ''
    T = L(dict(title='Menu · Wonderbowl! Loughborough', desc='Rice, noodles, sushi and snacks at Wonderbowl, 16 Baxter Gate, Loughborough.',
               h1='Rice, noodles, sushi, snacks',
               lead='Read down the window: the menu comes in the same four columns.',
               note='Prices for the rest of the menu are on Deliveroo or at the counter.', order='Order on Deliveroo',
               drink_h='Drinks', drink_p='Taiwanese and Japanese teas, juices, sodas and beer, in the fridge by the counter.',
               fridge_alt='The drinks fridge at Wonderbowl'),
          dict(title='菜單 · Wonderbowl! Loughborough', desc='Wonderbowl 菜單：飯、麵、壽司、小吃。Loughborough Baxter Gate 16 號。',
               h1='飯、麵、壽司、小吃',
               lead='跟店門口窗上寫的一樣，菜單分成四欄。',
               note='其他菜色的價格，請看 Deliveroo 或到櫃台問。', order='Deliveroo 外送',
               drink_h='飲料', drink_p='台灣和日本的茶飲、果汁、汽水和啤酒，就在櫃台旁的冰箱。',
               fridge_alt='Wonderbowl 的飲料冰箱'))[lang]
    secs = ''
    for sid, sname in SECTIONS:
        items = ''
        for k, d in DISHES.items():
            if d['sec'] != sid: continue
            pic = (img(d['img'], '', d['size'], d.get('h', d['size']), 'dish-img' + (' wide' if d.get('h') else ''), base=b) if d['img']
                   else f'<span class="dish-img empty">{bowl("bowl-o")}</span>')
            sub = '' if lang == 'zh' else f'<span class="zh" lang="zh-Hant">{d["zh"]}</span>'
            items += f'<li class="dish" id="{k}">{pic}<div><h3>{d["name"][lang]} {sub}</h3><p>{d["d"][lang]}</p></div></li>'
        secs += f'''<section class="menu-sec" id="{sid}" aria-labelledby="h-{sid}">
      <h2 id="h-{sid}"><span class="vert" aria-hidden="true">{''.join(f'<span data-l="{c}"></span>' for c in sid)}</span><span class="label">{sname[lang]}</span></h2>
      <ul class="dishes">{items}</ul>
    </section>'''
    tabs = f'<a href="#new">{"新菜" if lang=="zh" else "New"}</a>' + ''.join(f'<a href="#{sid}">{sname[lang]}</a>' for sid, sname in SECTIONS)
    new_items = ''
    for n in NEW_DISHES:
        price = f'<span class="price">{n["price"]}</span>' if n['price'] else ''
        sub = '' if lang == 'zh' else f'<span class="zh" lang="zh-Hant">{n["zh"]}</span>'
        chilli = (' <svg class="chilli" viewBox="0 0 24 24" role="img" aria-label="' + ('辣' if lang == 'zh' else 'spicy') + '"><path d="M4 21C11 20 17 14 17.5 7c.1-1.6 2.4-1.7 2.6 0C21 15 13 22 4 21z" fill="#cf2e28"/><path d="M18.8 6.5c-.2-2 .6-3.6 2.4-4.5" stroke="#2f8a3b" stroke-width="2" fill="none" stroke-linecap="round"/></svg>') if n['chilli'] else ''
        new_items += (f'<li class="new-dish" id="{n["id"]}"><div class="new-pic">{hand(n["hand"])}{img(n["img"], "", 320, 320, base=b)}{price}</div>'
                      f'<div class="new-text">{arrow()}<h3>{sub}{n["name"][lang]}{chilli}</h3><p>{n["d"][lang]}</p></div></li>')
    new_h = '新上菜單' if lang == 'zh' else 'New on our menu'
    new_sec = f'''<section class="new-sec" id="new" aria-labelledby="h-new">
      <h2 id="h-new">{sparkle()}{new_h}{sparkle()}</h2>
      <ul class="new-dishes">{new_items}</ul>
    </section>'''
    main = f'''
<main id="main">
  <section class="menu-hero">
    <div class="wrap">
      <h1>{T['h1']}</h1>
      <p class="lead">{T['lead']}</p>
      <nav class="tabs" aria-label="{'菜單分類' if lang=='zh' else 'Menu sections'}">{tabs}</nav>
    </div>
    {img('spread', '', 1200, 675, 'menu-spread', lazy=False, base=b)}
  </section>
  <div class="wrap menu-body">
    <p class="menu-note">{T['note']} <a href="{DELIVEROO}" target="_blank" rel="noopener">{T['order']} →</a></p>
    {new_sec}
    {secs}
    <section class="menu-sec drinks-sec" aria-labelledby="h-drinks">
      <h2 id="h-drinks"><span class="vert" aria-hidden="true">{''.join(f'<span data-l="{c}"></span>' for c in 'drinks')}</span><span class="label">{T['drink_h']}</span></h2>
      <div class="drinks-row">{img('fridge', T['fridge_alt'], 900, 1200, 'fridge', base=b)}<p>{T['drink_p']}</p></div>
    </section>
  </div>
</main>'''
    return head(lang, 'menu.html', T['title'], T['desc']) + header(lang, 'menu.html') + main + footer(lang)

def notfound():
    main = f'''
<main id="main" class="nf">
  <div class="wrap">
    <div class="nf-art">{sparkle('sp-a')}{bowl('bowl-o huge')}{hand('chopsticks')}{sparkle('sp-b')}</div>
    <h1>This bowl is empty</h1>
    <p lang="zh-Hant" class="zh-line">這一碗是空的</p>
    <p class="actions"><a class="btn" href="/wonderbowl/">Back to the home page</a> <a class="btn btn-ghost" href="/wonderbowl/menu.html">See the menu</a></p>
  </div>
</main>'''
    h = head('en', '404.html', 'Page not found · Wonderbowl!', 'Page not found').replace('href="assets', 'href="/wonderbowl/assets').replace('href="styles', 'href="/wonderbowl/styles').replace('href="favicon', 'href="/wonderbowl/favicon').replace('href="apple', 'href="/wonderbowl/apple')
    return h + header('en', '404.html').replace('href="menu.html"', 'href="/wonderbowl/menu.html"').replace('href="index.html#visit"', 'href="/wonderbowl/#visit"').replace('href="zh/"', 'href="/wonderbowl/zh/"').replace('href="./"', 'href="/wonderbowl/"') + main + footer('en').replace('src="assets', 'src="/wonderbowl/assets').replace('href="zh/"', 'href="/wonderbowl/zh/"')

if __name__ == '__main__':
    for lang, d in (('en', ROOT), ('zh', ROOT / 'zh')):
        (d / 'index.html').write_text(index(lang))
        (d / 'menu.html').write_text(menu(lang))
    (ROOT / '404.html').write_text(notfound())
    print('built')
