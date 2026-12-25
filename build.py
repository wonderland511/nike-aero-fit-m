#!/usr/bin/env python3
"""Генератор index.html: Nike Aero-FIT Stride в размере M — что есть в наличии.
Запуск: python3 build.py  (пишет index.html рядом)."""
import html, os
from decimal import Decimal, ROUND_HALF_UP

def r2(x): return Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP)

RATE = Decimal("0.17702")   # 1 BRL -> USD, ЕЦБ через api.frankfurter.dev, курс на 24.12.2026
RATE_DATE = "24.12.2026"
RATE_URL = "https://api.frankfurter.dev/v1/latest?from=BRL&to=USD"
CHECKED = "25.12.2026"

def usd(brl): return r2(Decimal(str(brl)) * RATE)
def _grp(x, sep):
    s = f"{r2(x):,.2f}".replace(",", "#").replace(".", ",")
    return s.replace("#", "\u00a0" if sep == "nb" else sep)
def fbrl(x): return "R$ " + _grp(x, ".")
def fusd(x): return "$" + _grp(x, "nb")
e = html.escape

SW = {"black": "#111114", "blue": "#5c9fb5", "green": "#3f5f4e", "yellow": "#d9ec7a", "cream": "#ece3da"}

ITEMS = [
 dict(id="longsleeve", kind="Лонгслив беговой", ru="Лонгслив Aero-FIT Stride",
      orig="Camiseta Manga Longa Nike Aero-FIT Stride Masculina", code="IM5214-010",
      color="Чёрный", color_pt="Preto", sw="black", img="longsleeve", order=[1, 2, 3, 4, 5],
      sizes=[("PP", 0), ("P", 1), ("M", 1), ("G", 1), ("GG", 1), ("GGG", 1)],
      offers=[dict(store="Nike Brasil", url="https://www.nike.com.br/camiseta-manga-longa-nike-aero-fit-stride-masculina-106285.html?cor=ID",
                   pix=522.49, card=549.99, inst="или 4× R$ 137,49 без процентов", pix_note="по Pix (−5%)",
                   stock="M в наличии", low=False, presel=False)],
      facts=["Отверстия для больших пальцев — рукава не съезжают и закрывают кисть.",
             "Aero-FIT — самая «дышащая» ткань Nike: воздух проходит у кожи в нужных зонах.",
             "Посадка стандартная («Modelagem padrão»); модель ростом 1,85 м — в M."]),
 dict(id="shorts-black", kind="Шорты беговые", ru="Шорты Aero-FIT Stride 5″",
      orig="Shorts Nike Aero-FIT Stride 5\" Masculino", code="IM5132-010",
      color="Чёрный", color_pt="Preto", sw="black", img="shorts-black", order=[2, 1, 3, 4, 5],
      sizes=[("P", 1), ("M", 1), ("G", 1), ("GG", 1), ("GGG", 1)],
      offers=[dict(store="Nike Brasil", url="https://www.nike.com.br/shorts-nike-aero-fit-stride-5-masculino-108091.html?cor=IE",
                   pix=474.99, card=499.99, inst="или 4× R$ 124,99 без процентов", pix_note="по Pix (−5%)",
                   stock="M в наличии", low=False, presel=False)],
      facts=["Короткие: 5″ — около 12,5 см по шаговому шву.",
             "Внутри — мягкие сетчатые трусы-подкладка.",
             "Эластичный пояс со шнурком; модель ростом 1,88 м — в M."]),
 dict(id="shorts-blue", kind="Шорты беговые", ru="Шорты Aero-FIT Stride 5″",
      orig="Shorts Nike Aero-FIT Stride 5\" Masculino", code="IM5132-008",
      color="Голубой", color_pt="на сайте — «Azul»", sw="blue", img="shorts-blue", order=[1, 4, 3, 2, 5],
      sizes=[("P", 1), ("M", 1), ("G", 1), ("GG", 1), ("GGG", 1)],
      offers=[dict(store="Nike Brasil", url="https://www.nike.com.br/shorts-nike-aero-fit-stride-5-masculino-108091.html?cor=ID",
                   pix=474.99, card=499.99, inst="или 4× R$ 124,99 без процентов", pix_note="по Pix (−5%)",
                   stock="M в наличии", low=False, presel=False)],
      facts=["Та же модель, что чёрные, — другой цвет.",
             "5″ (≈ 12,5 см по шаговому шву), сетчатая подкладка, пояс со шнурком.",
             "Посадка стандартная («Modelagem padrão»)."]),
 dict(id="tee-green", kind="Футболка беговая", ru="Футболка Aero-FIT Stride",
      orig="Camiseta Nike Aero-FIT Stride Masculina (AF Stride SS)", code="IH0745",
      color="Зелёный", color_pt="Verde", sw="green", img="tee-green", order=[1, 2, 3, 4, 5],
      sizes=[("P", 0), ("M", 1), ("G", 0), ("GG", 1)], sizes_store="Procorrer",
      offers=[dict(store="Procorrer", url="https://www.procorrer.com.br/produtos/camiseta-nike-af-stride-ss-masculino-verde-1m2rs/?variant=1650211901",
                   pix=449.91, card=499.90, inst="или 4× R$ 124,98 без процентов", pix_note="по Pix (−10%)",
                   stock="M — последняя штука", low=True, presel=True),
              dict(store="Luar Sports", url="https://www.luarsports.com.br/camiseta-nike-aero-fit-stride-masculina-ih0745-0/p?skuId=75349",
                   pix=499.99, card=499.99, inst="или 9× R$ 55,55 без процентов", pix_note="скидки по Pix нет",
                   stock="M в наличии", low=False, presel=True)],
      facts=["Та же футболка и тот же цвет в двух магазинах: в Procorrer дешевле, но M там последняя.",
             "Лёгкий жаккардовый трикотаж с сетчатыми зонами спереди и сзади, рукав реглан.",
             "Разрезы по бокам низа; 100% переработанный полиэстер; посадка Standard fit."]),
 dict(id="tee-yellow", kind="Футболка беговая", ru="Футболка Aero-FIT Stride",
      orig="Camiseta Nike AF Stride SS Masculino Amarelo", code="IH0745-736",
      color="Жёлтый", color_pt="Amarelo, светлый лаймовый оттенок", sw="yellow", img="tee-yellow", order=[4, 1, 2, 3, 5],
      sizes=[("P", 1), ("M", 1), ("G", 0), ("GG", 1)],
      offers=[dict(store="Procorrer", url="https://www.procorrer.com.br/produtos/camiseta-nike-af-stride-ss-masculino-amarelo-1ei46/?variant=1650211877",
                   pix=449.91, card=499.90, inst="или 4× R$ 124,98 без процентов", pix_note="по Pix (−10%)",
                   stock="M в наличии (2 шт.)", low=False, presel=True)],
      facts=["Та же модель, что зелёная и кремовая.",
             "Сетчатые зоны спереди и сзади, рукав реглан, разрезы по бокам.",
             "Яркий цвет — хорошо заметен на вечерней пробежке."]),
 dict(id="tee-cream", kind="Футболка беговая", ru="Футболка Aero-FIT Stride",
      orig="Camiseta Nike Aero-FIT Stride Masculina", code="IH0745",
      color="Кремовый", color_pt="LS Creme", sw="cream", img="tee-cream", order=[1, 2, 3, 4, 5],
      sizes=[("PP", 0), ("P", 0), ("M", 1), ("G", 1), ("GG", 1)],
      offers=[dict(store="Luar Sports", url="https://www.luarsports.com.br/camiseta-nike-aero-fit-stride-masculina-ih0745-0/p?skuId=75354",
                   pix=499.99, card=499.99, inst="или 9× R$ 55,55 без процентов", pix_note="скидки по Pix нет",
                   stock="M в наличии", low=False, presel=True)],
      facts=["Та же модель, что зелёная и жёлтая.",
             "100% переработанный полиэстер, лёгкий жаккард с сеткой.",
             "Светлый нейтральный цвет — сочетается и с чёрными, и с голубыми шортами."]),
]

def img_tag(src, alt, cls="", eager=False):
    return (f'<img src="img/{src}.jpg" alt="{e(alt)}" class="{cls}" loading="{"eager" if eager else "lazy"}" '
            f'decoding="async" referrerpolicy="no-referrer">')

def best(it): return min(it["offers"], key=lambda o: o["pix"])

def summary():
    rows, tot, nike, tot_u, nike_u = [], Decimal(0), Decimal(0), Decimal(0), Decimal(0)
    for it in ITEMS:
        o = best(it)
        tot += r2(o["pix"]); tot_u += usd(o["pix"])
        if o["store"] == "Nike Brasil": nike += r2(o["pix"]); nike_u += usd(o["pix"])
        warn = f' · <span class="warn">последняя M</span>' if o["low"] else ""
        first = f'{it["img"]}-{it["order"][0]}'
        rows.append(f'''<div class="srow">
  <a class="s-link" href="#{it["id"]}" aria-label="{e(it["ru"])}, {e(it["color"].lower())} — к фото">{img_tag(first, it["ru"] + " — " + it["color"].lower(), "sthumb", eager=True)}</a>
  <a class="sname" href="#{it["id"]}"><b>{e(it["ru"])}</b><small><i class="dot" style="background:{SW[it["sw"]]}"></i>{e(it["color"])} · {e(o["store"])}{warn}</small></a>
  <span class="ssize" title="Размер к заказу">M</span>
  <span class="sprice"><b>{fusd(usd(o["pix"]))}</b><small>{fbrl(o["pix"])}</small></span>
  <a class="sbuy" href="{e(o["url"])}" target="_blank" rel="noopener">Купить ↗</a>
</div>''')
    rows.append(f'''<div class="srow total">
  <span class="sname"><b>Итого за все 6 вещей</b><small>по лучшей цене · без доставки · только 3 вещи Nike — {fusd(nike_u)} ({fbrl(nike)})</small></span>
  <span class="sprice"><b>{fusd(tot_u)}</b><small>{fbrl(tot)}</small></span>
</div>''')
    return "".join(rows), tot, nike, tot_u, nike_u

def card(it, idx):
    parts = []
    for i, n in enumerate(it["order"]):
        src = "%s-%d" % (it["img"], n)
        alt = "%s, %s — фото %d" % (it["ru"], it["color"].lower(), i + 1)
        parts.append(f'<button class="g-item" data-group="{it["id"]}" data-i="{i}" aria-label="Увеличить фото {i+1}">'
                     + img_tag(src, alt, eager=(idx == 0 and i == 0)) + '</button>')
    gal = "".join(parts)
    o = best(it)
    stock_cls = "stock low" if o["low"] else "stock"
    btns = []
    for j, of in enumerate(it["offers"]):
        hint = "размер M уже выбран по ссылке" if of["presel"] else "откроется нужный цвет · выберите M"
        price = f'{fusd(usd(of["pix"]))} · {fbrl(of["pix"])}'
        cls = "btn primary" if j == 0 else "btn"
        label = f'Купить в {of["store"]}' if j == 0 else f'Запасной вариант: {of["store"]}'
        btns.append(f'<a class="{cls}" href="{e(of["url"])}" target="_blank" rel="noopener"><span>{label}<small>{price} · {hint}</small></span><i>↗</i></a>')
    alt = ""
    if len(it["offers"]) > 1:
        a = it["offers"][1]
        alt = f'<p class="alt-note">В {e(a["store"])}: {e(a["stock"])}, {fbrl(a["card"])} ({e(a["inst"])}; {e(a["pix_note"])}).</p>'
    return f'''
<article class="card" id="{it["id"]}">
  <div class="gwrap"><div class="gallery">{gal}</div><p class="ghint">{len(it["order"])} фото · листайте → · нажмите, чтобы увеличить</p></div>
  <div class="body">
    <p class="kicker">{e(it["kind"])} · {e(o["store"])}</p>
    <h3>{e(it["ru"])}</h3>
    <p class="orig">{e(it["orig"])} · арт. {e(it["code"])}</p>
    <p class="colorline"><i class="dot" style="background:{SW[it["sw"]]}"></i>{e(it["color"])} <small>({e(it["color_pt"])})</small></p>
    <div class="buyrow">
      <div class="rec"><small>Размер</small><strong>M</strong></div>
      <div><span class="usd">{fusd(usd(o["pix"]))}</span><span class="brl">{fbrl(o["pix"])} {e(o["pix_note"])} · картой {fbrl(o["card"])} ({fusd(usd(o["card"]))}), {e(o["inst"])}</span><span class="{stock_cls}">{e(o["stock"])}</span></div>
    </div>
    <ul class="facts">{"".join(f"<li>{e(f)}</li>" for f in it["facts"])}</ul>
    <div class="actions">{"".join(btns)}</div>
    {alt}
  </div>
</article>'''

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.js"), encoding="utf-8").read()
srows, TOT, NIKE, TOT_U, NIKE_U = summary()
rate_txt = str(RATE).replace(".", ",")

page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="googlebot" content="noindex, nofollow">
<meta name="color-scheme" content="dark light">
<title>Nike Aero-FIT для бега — размер M</title>
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <p class="eyebrow">Nike Aero-FIT · беговая коллекция · мужское</p>
  <h1>Беговой комплект<br>в размере M</h1>
  <p class="lead">Вещи из коллекции Nike Aero-FIT для бега (линейка Stride): лонгслив, двое шорт и футболки трёх цветов. Цены в долларах, фото и ссылки сразу на нужную вещь.</p>
  <div class="chips"><span class="chip">Размер <b>M</b></span><span class="chip">Проверено {CHECKED}</span><span class="chip">Итого {fusd(TOT_U)}</span></div>
</header>

<main>
<section class="sec">
  <div class="sec-head"><div><h2>Что заказать</h2><p>Нажмите на строку, чтобы увидеть фото; «Купить» сразу открывает магазин.</p></div></div>
  <div class="summary">{srows}</div>
  <p class="fine">Курс: 1 R$ = ${rate_txt} (ЕЦБ, <a href="{RATE_URL}" target="_blank" rel="noopener">Frankfurter API</a>, на {RATE_DATE}; 25.12 ЕЦБ курс не публикует). Цены и наличие M проверены на сайтах магазинов {CHECKED}; основная цена — по Pix.</p>
</section>

<section class="sec">
  <div class="fabric">
    <div>
      <h2>Что за ткань Aero-FIT</h2>
      <p class="fab-lead">Беговая технология Nike: ткань не только сушит пот, а сама гонит воздух к коже.</p>
      <ul class="facts">
        <li><b>Нить и вязка.</b> Извитая нить (high-crimp): дышит каждая петля. Это свойство самой ткани, а не пропитка.</li>
        <li><b>Сетка.</b> Овальные сетчатые зоны там, где бегун сильнее всего греется. Они приподнимают ткань — не липнет, даже мокрая.</li>
        <li><b>Куда дует.</b> Ни вертикально, ни горизонтально: воздух проходит сквозь ткань к коже и растекается по коже под одеждой. Чем быстрее бег, тем сильнее поток.</li>
      </ul>
    </div>
    <figure class="airfig">
      <svg viewBox="0 0 360 140" class="airsvg" role="img" aria-label="Схема: воздух проходит сквозь сетку ткани к коже и растекается вдоль кожи">
        <defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path class="ahead" d="M0,0 L10,5 L0,10 z"/></marker></defs>
        <text class="lbl" x="10" y="16">воздух снаружи</text>
        <rect class="fab" x="10" y="48" width="50" height="12" rx="6"/><rect class="fab" x="74" y="48" width="50" height="12" rx="6"/>
        <rect class="fab" x="138" y="48" width="50" height="12" rx="6"/><rect class="fab" x="202" y="48" width="50" height="12" rx="6"/>
        <rect class="fab" x="266" y="48" width="34" height="12" rx="6"/>
        <text class="lbl" x="308" y="58">ткань</text>
        <path class="arr" d="M67,24 L67,86 Q67,100 81,100 L112,100" marker-end="url(#ah)"/>
        <path class="arr" d="M131,24 L131,86 Q131,100 145,100 L176,100" marker-end="url(#ah)"/>
        <path class="arr" d="M195,24 L195,86 Q195,100 209,100 L240,100" marker-end="url(#ah)"/>
        <rect class="skin" x="10" y="110" width="290" height="18" rx="5"/>
        <text class="lbl" x="308" y="123">кожа</text>
      </svg>
      <figcaption>Сквозь сетку — к коже, дальше — вдоль кожи</figcaption>
    </figure>
  </div>
  <p class="fine">По данным Nike: «более чем вдвое больше воздуха», чем у прежней спортивной одежды Nike; ткань на 100% из текстильных отходов (переработанный полиэстер). Описание — <a href="https://www.nike.com/a/nike-aero-fit-for-running" target="_blank" rel="noopener">nike.com</a>, <a href="https://about.nike.com/en-GB/newsroom/releases/nike-unveils-aero-fit-performance-apparel-innovation-cooling-technology-for-a-hotter-world" target="_blank" rel="noopener">about.nike.com</a>.</p>
</section>

<section class="sec">
  <div class="sizebox">
    <div class="bigm">M</div>
    <div>
      <p><b>Почему M.</b> По вашим меркам и таблице Nike ваш обычный размер — M (грудь 100,5 см, бёдра 96,5 см).</p>
      <p class="muted">На карточках лонгслива и шорт Nike Brasil пишет: «Compre um tamanho menor que o usual» — берите на размер меньше обычного. M сядет чуть свободнее, чем задумал Nike, и не будет стеснять на бегу. Если нужно плотнее к телу — P тоже есть у всех трёх вещей Nike.</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="sec-head"><div><h2>Nike Brasil · 3 вещи</h2><p>Один магазин и одна доставка. Ссылка открывает нужный цвет, размер M выберите на странице.</p></div></div>
  <div class="cards">{"".join(card(it, i) for i, it in enumerate(ITEMS[:3]))}</div>
</section>

<section class="sec">
  <div class="sec-head">
    <div><h2>Футболки · 3 цвета</h2><p>Одна и та же модель Aero-FIT Stride (IH0745) в Procorrer и Luar Sports. По ссылкам размер M уже выбран.</p></div>
    <figure class="sticker">{img_tag("cat-jump", "Смешной котик в прыжке — тоже на пробежке")}</figure>
  </div>
  <div class="cards">{"".join(card(it, i + 3) for i, it in enumerate(ITEMS[3:]))}</div>
</section>

<footer class="foot">
  <p>Ссылки: Nike Brasil, Procorrer, Luar Sports. Наличие меняется: у зелёной футболки в Procorrer M — последняя штука, если её купят — берите в Luar Sports.</p>
  <p>Фото котика: Vengolis, <a href="https://commons.wikimedia.org/wiki/File:Cat_jump.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, CC BY-SA 3.0 (обрезано).</p>
</footer>
</main>

<div class="lb" id="lb" hidden>
  <button class="lb-x" aria-label="Закрыть">×</button>
  <button class="lb-nav prev" aria-label="Предыдущее фото">‹</button>
  <img alt="" id="lb-img">
  <button class="lb-nav next" aria-label="Следующее фото">›</button>
  <p class="lb-count" id="lb-count"></p>
</div>
<script>{JS}</script>
<script type="module">
(async () => {{
  try {{
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const {{ animate, stagger }} = await import('https://cdn.jsdelivr.net/npm/motion@11.18.2/+esm');
    const sp = {{ type: 'spring', stiffness: 380, damping: 26 }};
    document.querySelectorAll('.btn, .sbuy, .ssize, .rec, .sticker img').forEach(el => {{
      el.addEventListener('pointerenter', () => animate(el, {{ scale: 1.03 }}, sp));
      el.addEventListener('pointerleave', () => animate(el, {{ scale: 1 }}, sp));
      el.addEventListener('pointerdown', () => animate(el, {{ scale: 0.96 }}, sp));
      el.addEventListener('pointerup', () => animate(el, {{ scale: 1.03 }}, sp));
    }});
    animate('.ssize', {{ rotate: [0, -8, 6, 0] }}, {{ delay: stagger(0.07, {{ startDelay: 0.5 }}), duration: 0.6 }});
    const cat = document.querySelector('.sticker img');
    if (cat) cat.addEventListener('click', () => animate(cat, {{ y: [0, -26, 0], rotate: [5, -8, 5] }}, {{ duration: 0.7 }}));
  }} catch (err) {{ /* анимации — только украшение */ }}
}})();
</script>
</body>
</html>'''

import re as _re
_body = page.split("<body>",1)
_body[1] = _re.sub(r">([^<]*)<", lambda m: ">" + m.group(1).replace("Aero-FIT", "Aero\u2011FIT") + "<", _body[1])
page = "<body>".join(_body)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
open(out, "w", encoding="utf-8").write(page)
print("ok", out, len(page))
for it in ITEMS:
    for o in it["offers"]:
        print(f'{it["id"]:13} {o["store"]:12} pix {fbrl(o["pix"]):>12} = {fusd(usd(o["pix"])):>9} | card {fbrl(o["card"])} = {fusd(usd(o["card"]))}')
print("TOTAL", fbrl(TOT), fusd(TOT_U), "| NIKE", fbrl(NIKE), fusd(NIKE_U))
