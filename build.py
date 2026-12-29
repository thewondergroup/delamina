# Generates the static pages. Run: python3 build.py
# Edit copy here (or in the generated HTML directly — both are fine).
import os

U = "https://www.delaminakitchen.co.uk/wp-content/uploads/"
XMAS_ON = False
XM = [("Christmas", "christmas")] if XMAS_ON else []     # the Christmas entry in every list of menus

IMG = {
    "hero": "images/hero.jpg",
    "mask": "images/mask.jpg",
    "logo": "images/logo.png",
    "mary_hero": "images/mary_hero.jpg",
    "east_hero": "images/east_hero.jpg",
    "town_hero": "images/town_hero.jpg",
    "brunch": "images/brunch.jpg",
    "group": "images/group.jpg",
    "east_1": "images/east_1.jpg",
    "east_2": "images/east_2.jpg",
    "green": "images/green.jpg",
    "family": "images/family.jpg",
    "garden": "images/garden.jpg",
    "town_1": "images/town_1.jpg",
    "town_2": "images/town_2.jpg",
    "town_3": "images/town_3.jpg",
    "drawing": "images/drawing.jpg",
    "snug": "images/snug.jpg",
    "arts": "images/arts.jpg",
    "spread": "images/spread.jpg",
    "xmas_table": "images/xmas-table.jpg",
    "xmas_cheers": "images/xmas-cheers.jpg",
    "mary_exterior": "images/mary-exterior.jpg",
    "mary_interior": "images/mary-interior.jpg",
    "wine": "images/wine.jpg",
    "cauliflower": "images/cauliflower.jpg",
    "limor": "images/limor.jpg",
    "founders": "images/founders.jpg",
    "founders_door": "images/founders-door.jpg",
    "cheers": "images/cheers.jpg",
    "prawns_spread": "images/prawns-spread.jpg",
    "table_overhead": "images/table-overhead.jpg",
    "lamb": "images/lamb.jpg",
    "beef": "images/beef.jpg",
    "burrata": "images/burrata.jpg",
    "window_table": "images/window-table.jpg",
    "pour": "images/pour.jpg",
    "limor_townhouse": "images/limor-townhouse.jpg",
    "dips": "images/dips.jpg",
    "prawns": "images/prawns.jpg",
    "fish_table": "images/fish-table.jpg",
    "prawns_blue": "images/prawns-blue.jpg",
    "wine_glass": "images/wine-glass.jpg",
    "art_dining": "images/art-dining.jpg",
    "art_reclining": "images/art-reclining.jpg",
    "art_seated": "images/art-seated.jpg",
    "art_rope": "images/art-rope.jpg", "art_east_rope": "images/art-east-rope.jpg",
    "east_rope": "images/east-rope.jpg",
    "family_tiberias": "images/family-tiberias.jpg",
    "family_tiberias_c": "images/family-tiberias-circled.jpg",   # same photograph with Limor, her mother and grandmother ringed
    "family_telaviv": "images/family-telaviv.jpg",
    "family_uruguay": "images/family-uruguay.jpg",
    "family_album": "images/family-album.jpg",
    "tuna": "images/tuna.jpg",
    "xmas_dish": "images/xmas-dish.jpg",
    # sorted by restaurant, 17 Dec (see README "Pictures by restaurant")
    "mary_exterior_2": "images/mary-exterior-2.jpg",
    "mary_busy": "images/mary-busy.jpg",
    "mary_prawns": "images/mary-prawns.jpg",
    "mary_wine": "images/mary-wine.jpg",        # still from "marylebone vibe 1"
    "mary_lights": "images/mary-lights.jpg",    # still from "marylebone vibe 2"
    "east_brunch": "images/east-brunch.jpg",    # still from the EAST brunch reel
    "east_dish": "images/east-dish.jpg",        # still from the EAST evening film ("Good montage")
    "east_fizz": "images/east-fizz.jpg",        # still from the EAST evening film
    "dessert": "images/dessert-parfait.jpg",    # sent 22 Dec; restaurant not known, so shared pages only
    "cookbook": "images/cookbook.jpg",
    "limor_table": "images/limor-table.jpg",
    # Round 4 (28 Dec): stills taken from the films
    "town_dining": "images/town-dining.jpg",      # Townhouse downstairs dining room with guests ("Delamina_16May_v2", 1.8s)
    "town_cheers": "images/town-cheers.jpg",      # cocktails raised at the Townhouse ("new years_1", 1.1s)
    "east_sharing": "images/east-sharing.jpg",    # a table full of dishes at EAST (Delamina-23.png; Charles confirmed EAST)
    # Sent by Amir, 29 Dec
    "book_salads": "images/book-salads.jpg",        # cookbook photo shoot (cookbook/IMG_6436)
    "book_shakshuka": "images/book-shakshuka.jpg",  # cookbook photo shoot (cookbook/IMG_6448)
    "book_shoot": "images/book-shoot.jpg",          # Limor styling a dish at the shoot (cookbook/IMG_6453)
    "book_signing": "images/book-signing.jpg",      # Limor signing copies (cookbook/IMG_9600)
    "book_chicken": "images/book-chicken.jpg", "book_lettuce": "images/book-lettuce.jpg", "book_couscous": "images/book-couscous.jpg",   # photographs from the book
    "limor_rope": "images/limor-rope.jpg",          # Limor behind one of her rope installations (IMG_6104)
    "east_chefs": "images/east-chefs.jpg",          # New_Delamina_East_The_Kitchen-12
    "brunch_table": "images/brunch-table.jpg",      # Delamina_Brunch_HR-14
    "sh_board": "images/shoreditch-house-board.jpg",   # the members' events board at Shoreditch House, unedited (IMG_7262)
    "mary_brunch": "images/mary-brunch.jpg",        # brunch on the terrace, still from "Vixer-2024-05-21"
}

BOOK = {
    "mary": "https://www.sevenrooms.com/explore/delaminamarylebone/reservations/create/search/?venues=delaminamarylebone,delaminatownhouse,delaminaeast",
    "east": "https://www.sevenrooms.com/explore/delaminaeast/reservations/create/search/?venues=delaminaeast,delaminatownhouse,delaminamarylebone",
    "town": "https://www.sevenrooms.com/explore/delaminatownhouse/reservations/create/search/?venues=delaminatownhouse,delaminamarylebone,delaminaeast",
}
GIFT = {
    "mary": "https://order.toasttab.com/egiftcards/delamina-marylebone",
    "east": "https://order.toasttab.com/egiftcards/delamina-east",
    "town": "https://order.toasttab.com/egiftcards/delamina-townhouse",
}
NEWSLETTER = "https://www.sevenrooms.com/explore/delaminagroup/subscription"
INSTAGRAM = "https://www.instagram.com/delaminakitchen/"

LOGO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "images", "delamina-logo.svg")).read().replace("<svg ", '<svg class="logo" ')

NAV = [
    ("restaurants", "restaurants.html", "Restaurants"),
    ("menus", "menus.html", "Menus"),
    ("private-dining", "private-dining.html", "Private Dining"),
    ("whats-on", "whats-on.html", "What's On"),
    ("story", "our-story.html", "Our Story"),
    ("gifts", "gift-cards.html", "Gift Cards"),
]

# Dropdowns in the phone menu (the last link in each is the "see all" link)
MOBILE_SUBS = {
    "restaurants": [("Delamina EAST", "east.html"), ("Delamina in Marylebone", "marylebone.html"), ("Delamina Townhouse", "townhouse.html"), ("All restaurants", "restaurants.html")],
    "menus": [("EAST menus", "menu-east.html"), ("Marylebone menus", "menu-marylebone.html"), ("Townhouse menus", "menu-townhouse.html"), ("All menus", "menus.html")],
    "private-dining": [("Shoreditch", "private-dining.html#shoreditch"), ("Marylebone", "private-dining.html#marylebone"), ("Covent Garden", "private-dining.html#covent-garden"), ("Make an enquiry", "private-dining.html#enquire"), ("Private dining overview", "private-dining.html")],
    "story": [("Limor &amp; Amir", "our-story.html"), ("Limor&rsquo;s art", "art.html"), ("The cookbook", "cookbook.html"), ("Join us", "join-us.html"), ("Our story", "our-story.html")],
    "whats-on": ([("Christmas at Delamina", "christmas.html")] if XMAS_ON else []) + [("Brunch at Delamina", "brunch.html"), ("Pour &amp; Plate", "pour-and-plate.html"), ("New Year's Eve", "new-years-eve.html"), ("Everything that's on", "whats-on.html")],
}

T = "images/thumb/"


def mcard(href, img, eyebrow, title, text, pos=""):
    st = f' style="object-position:{pos}"' if pos else ""
    return f'''<a class="mega-card" href="{href}"><span class="mega-img"><img src="{T}{img}.jpg" alt="" loading="lazy"{st}></span><span class="mega-eyebrow">{eyebrow}</span><span class="mega-title">{title}</span><span class="mega-text">{text}</span></a>'''


def mcol(img, eyebrow, title, page, links):
    lk = "".join(f'<a href="{page}#{h}">{l}</a>' for l, h in links)
    return f'''<div class="mega-col"><a class="mega-img" href="{page}"><img src="{T}{img}.jpg" alt="" loading="lazy"></a><span class="mega-eyebrow">{eyebrow}</span><a class="mega-title" href="{page}">{title}</a><div class="mega-links">{lk}</div></div>'''


MEGA = {
    "restaurants": '<div class="mega-grid mega-3">' + mcard("east.html", "east_2", "Shoreditch", "Delamina EAST", "151–153 Commercial Street, E1") + mcard("marylebone.html", "mary-exterior", "Marylebone", "Delamina in Marylebone", "56–58 Marylebone Lane, W1") + mcard("townhouse.html", "town-dining", "Covent Garden", "Delamina Townhouse", "13–15 Tavistock Street, WC2") + "</div>",
    "menus": '<div class="mega-grid mega-3">' + mcol("east-dish", "Shoreditch", "Delamina EAST", "menu-east.html", [("À la carte", "a-la-carte"), ("Weekend brunch", "weekend"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")]) + mcol("mary-prawns", "Marylebone", "Delamina in Marylebone", "menu-marylebone.html", [("À la carte", "a-la-carte"), ("Brunch", "brunch"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")]) + mcol("burrata", "Covent Garden", "Delamina Townhouse", "menu-townhouse.html", [("À la carte", "a-la-carte"), ("Lunch &amp; pre-theatre", "pre-theatre"), ("Sharing menu", "sharing"), *XM, ("Cocktails &amp; wine", "drinks")]) + "</div>",
    "private-dining": '<div class="mega-grid mega-4">' + mcard("private-dining.html#shoreditch", "garden", "Shoreditch", "Up to 70 guests", "Green Room, Family Room, Garden Room") + mcard("private-dining.html#marylebone", "mary-interior", "Marylebone", "Up to 120 guests", "The Family Room, or both floors") + mcard("private-dining.html#covent-garden", "snug", "Covent Garden", "Up to 34 guests", "Big Snug, Drawing Room, Arts Room") + '<div class="mega-cta"><span class="mega-title">Planning something?</span><span class="mega-text">Tell us the occasion and the numbers and we\'ll suggest the space.</span><a class="btn btn-solid btn-sm" href="private-dining.html#enquire">Make an enquiry</a><a class="btn btn-sm" href="private-dining.html#brochure">Get the brochure</a></div></div>',
    "story": '<div class="mega-grid mega-4">' + mcard("our-story.html", "founders", "Our story", "Limor &amp; Amir", "Wife and husband, and three London restaurants", "center 80%") + mcard("art.html", "art-dining", "Art", "Limor&rsquo;s art", "Every artwork in our restaurants was created by Limor for the room it lives in") + mcard("cookbook.html", "cookbook", "Cookbook", "My Tel Aviv Table", "Limor&rsquo;s debut cookbook") + mcard("join-us.html", "family-tiberias", "Join us", "Come and work with us", "Front of house and kitchen vacancies") + "</div>",
    "whats-on": ('<div class="mega-grid mega-4">' + mcard("christmas.html", "xmas-table", "Now booking", "Christmas at Delamina", "Feast menus from £64 per guest") if XMAS_ON else '<div class="mega-grid mega-3">') + mcard("new-years-eve.html", "cheers", "31 December", "New Year\'s Eve", "Marylebone &amp; Townhouse, à la carte") + mcard("brunch.html", "brunch-table", "Every weekend", "Weekend brunch", "Marylebone and EAST") + mcard("pour-and-plate.html", "wine", "Wine dinners", "Pour &amp; Plate", "Small producers, a menu to match") + "</div>",
}


def head(title, desc, body_class=""):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{IMG['logo']}">
<link rel="apple-touch-icon" href="{IMG['logo']}">
<link rel="preload" href="fonts/inconsolata.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body{(' class="' + body_class + '"') if body_class else ''}>
"""


BOOK_CHOICES = [("east", "Delamina EAST", "Shoreditch, E1"), ("mary", "Delamina", "in Marylebone, W1"), ("town", "Delamina Townhouse", "Covent Garden, WC2")]
# Set to ("christmas", "christmas.html", "Christmas") to give a seasonal page its own tab in the main menu
SEASONAL_TAB = None


def header(current="", book=None, announce=True):
    nav = list(NAV)
    if SEASONAL_TAB:
        nav.insert(2, SEASONAL_TAB)
    if book:
        book_btn = f'<a class="btn btn-dark hdr-cta" href="{book}" target="_blank" rel="noopener" aria-label="Book a table">Book<span>&nbsp;a table</span></a>'
        mbook = f'<a class="mn-book" href="{book}" target="_blank" rel="noopener">Book a table</a>'
    else:
        opts = "".join(f'<a href="{BOOK[k]}" target="_blank" rel="noopener"><span><b>{n}</b><small>{a}</small></span><i aria-hidden="true">&rarr;</i></a>' for k, n, a in BOOK_CHOICES)
        book_btn = (f'<div class="hdr-book"><button class="btn btn-dark hdr-cta" type="button" aria-expanded="false" aria-controls="book-menu" aria-label="Book a table">Book<span>&nbsp;a table</span></button>'
                    f'<div class="book-menu" id="book-menu" hidden><span class="eyebrow">Book a table at</span>{opts}</div></div>')
        mbook = '<div class="mn-books"><span>Book a table</span>' + "".join(f'<a href="{BOOK[k]}" target="_blank" rel="noopener">{n if k != "mary" else "Marylebone"}</a>'.replace("Delamina ", "") for k, n, a in BOOK_CHOICES) + '</div>'

    links = ""
    for k, h, t in nav:
        cur = ' aria-current="page"' if k == current else ""
        if k in MEGA:
            links += f'<div class="nav-item has-mega"><a class="nav-link" href="{h}"{cur} aria-haspopup="true">{t}</a><div class="mega"><div class="wrap">{MEGA[k]}</div></div></div>'
        else:
            links += f'<div class="nav-item"><a class="nav-link" href="{h}"{cur}>{t}</a></div>'
    mlinks = ""
    for k, h, t in nav:
        if k in MOBILE_SUBS:
            sub = "".join(f'<a href="{sh}">{st}</a>' for st, sh in MOBILE_SUBS[k])
            mlinks += f'<div class="mn-item"><button class="mn-top" type="button" aria-expanded="false">{t}<span class="mn-ico" aria-hidden="true"></span></button><div class="mn-sub"><div>{sub}</div></div></div>'
        else:
            mlinks += f'<div class="mn-item"><a class="mn-top" href="{h}">{t}</a></div>'
    ann = '<div class="announce">The Christmas Feast, 23 November to 24 December. Now booking <a href="christmas.html">See the Feast</a></div>\n' if announce and XMAS_ON else ''
    return ann + f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Delamina home">{LOGO}</a>
    <nav class="nav" aria-label="Main">{links}</nav>
    {book_btn}
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
  <nav class="mobile-nav" aria-label="Mobile"><div class="mn-list">{mlinks}</div>{mbook}</nav>
</header>
"""


FOOTER = f"""<footer class="site-footer" id="contact">
  <div class="wrap">
    <div class="foot-grid">
      <div class="col">
        <p style="max-width:300px">Seasonal dishes inspired by our Eastern Mediterranean home cooking. Family run, three London restaurants.</p>
        <div class="foot-links" style="margin-top:10px"><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a><a href="{NEWSLETTER}" target="_blank" rel="noopener">Newsletter</a></div>
        <nav class="foot-nav" aria-label="Footer"><a href="restaurants.html">Restaurants</a><a href="menus.html">Menus</a><a href="private-dining.html">Private dining</a><a href="whats-on.html">What's on</a>{'<a href="christmas.html">Christmas</a>' if XMAS_ON else ''}<a href="new-years-eve.html">New Year&rsquo;s Eve</a><a href="brunch.html">Brunch</a><a href="pour-and-plate.html">Pour &amp; Plate</a><a href="our-story.html">Our story</a><a href="art.html">Limor&rsquo;s art</a><a href="cookbook.html">Cookbook</a><a href="gift-cards.html">Gift cards</a><a href="faq.html">FAQs</a><a href="join-us.html">Join us</a></nav>
      </div>
      <div class="col">
        <h4>EAST</h4>
        <span>151–153 Commercial Street<br>London E1 6BJ</span>
        <a href="tel:+442070780770">020 7078 0770</a>
        <span class="hrs">Mon–Fri 12–9.30pm<br>Sat 11am–9.30pm<br>Sun 11am–8.30pm</span>
        <a href="east.html" class="small" style="text-decoration:underline;text-underline-offset:4px">Restaurant page</a>
      </div>
      <div class="col">
        <h4>Marylebone</h4>
        <span>56–58 Marylebone Lane<br>London W1U 2NX</span>
        <a href="tel:+442030266810">020 3026 6810</a>
        <span class="hrs">Mon–Fri 12–3.30pm, 5–9.30pm<br>Sat 10.30am–3.15pm, 5–9.30pm<br>Sun 10.30am–3.15pm, 5–9pm</span>
        <a href="marylebone.html" class="small" style="text-decoration:underline;text-underline-offset:4px">Restaurant page</a>
      </div>
      <div class="col">
        <h4>Townhouse</h4>
        <span>13–15 Tavistock Street<br>London WC2E 7PS</span>
        <a href="tel:+442045865555">020 4586 5555</a>
        <span class="hrs">Mon–Sat 12–9.30pm<br>Sun 12–4pm</span>
        <a href="townhouse.html" class="small" style="text-decoration:underline;text-underline-offset:4px">Restaurant page</a>
      </div>
    </div>
    <p class="foot-note"><b>Times shown are booking times.</b> We stay open for two hours after the last booking, and last orders are 15 minutes after the last booking time. Brunch is also served on bank holidays at EAST and in Marylebone.</p>
    <div class="foot-bottom">
      <span>© 2026 Delamina Kitchen</span>
      <span><a href="faq.html">FAQs</a><a href="privacy.html">Privacy</a><a href="index.html#contact">Contact</a></span>
    </div>
  </div>
</footer>
<aside class="nl-pop" aria-label="Newsletter" hidden>
  <button class="nl-x" type="button" aria-label="Close" title="Close"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M2 2l12 12M14 2L2 14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="square"/></svg></button>
  <div class="nl-img"><img src="images/thumb/cheers.jpg" alt="" loading="lazy"></div>
  <div class="nl-body">
    <span class="nl-eyebrow">The Delamina newsletter</span>
    <strong class="nl-title">Hear it first</strong>
    <p>New menus, events and first word on Christmas. Once or twice a month.</p>
    <form class="nl-form">
      <label class="sr-only" for="nl-name">Name</label><input id="nl-name" type="text" placeholder="Name" autocomplete="name" required>
      <label class="sr-only" for="nl-email">Email</label><input id="nl-email" type="email" placeholder="Email" autocomplete="email" required>
      <button class="nl-btn" type="submit">Subscribe <b aria-hidden="true">&rarr;</b></button>
    </form>
    <p class="nl-msg" role="status"></p>
  </div>
</aside>
<script src="js/main.js"></script>
</body>
</html>
"""


def venue_card(key, area, name, blurb, addr, hrs, img, page):
    return f"""<article class="card reveal">
  <a class="img" href="{page}"><img src="{img}" alt="{name}" loading="lazy"></a>
  <div class="body">
    <span class="eyebrow">{area}</span>
    <h3 style="font-size:26px">{name}</h3>
    <p>{blurb}</p>
    <p class="small muted">{addr}<br>{hrs}</p>
    <div class="btn-row" style="padding-top:4px">
      <a class="btn btn-solid btn-sm" href="{BOOK[key]}" target="_blank" rel="noopener">Book</a>
      <a class="btn btn-sm" href="{page}">Menus &amp; more</a>
    </div>
  </div>
</article>"""


# ---------------------------------------------------------------- HOME (v3)
# Flow: hero -> what's on -> menus -> founders -> private dining -> restaurants
def _alt(t):
    """Plain text for an image description."""
    import re as _r, html as _h
    t = _h.unescape(_r.sub(r"<[^>]+>", "", t))
    if t.lower().endswith("delamina"):
        t = _r.sub(r"\s*(at)?\s*Delamina\s*$", "", t)
    return _h.escape(t, quote=True)


def wcard(cls, href, img, when, title, text, cta, pos="center"):
    return f"""<a class="wcard {cls}" href="{href}">
      <img src="{img}" alt="{_alt(title)} at Delamina" loading="lazy" style="object-position:{pos}">
      <div class="wcard-text">
        <span class="wcard-when">{when}</span>
        <h3>{title}</h3>
        <p>{text}</p>
        <span class="go">{cta} <b aria-hidden="true">&rarr;</b></span>
      </div>
    </a>"""


def mitems(rows):
    out = ""
    for name, desc, price in rows:
        d = f"<small>{desc}</small>" if desc else ""
        out += f'<div class="mi"><div class="mi-n"><span>{name}</span>{d}</div><div class="mi-p">{price}</div></div>'
    return out


def mpane(pid, hidden, blocks, note, links):
    secs = "".join(f'<div class="mblock"><h4>{t}</h4>{mitems(rows)}</div>' for t, rows in blocks)
    lk = "".join(f'<a class="mlink" href="{f}">{label}</a>' for label, f in links)
    return f"""<div class="mpane" data-menu-pane="{pid}"{' hidden' if hidden else ''}>
      {secs}
      <p class="mnote">{note}</p>
      <div class="mlinks"><span>Full menu</span>{lk}</div>
    </div>"""


MENU_TABS = {
    "mary": ("menu-marylebone.html", "Delamina in Marylebone", [("À la carte", "a-la-carte"), ("Brunch", "brunch"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")]),
    "east": ("menu-east.html", "Delamina EAST", [("À la carte", "a-la-carte"), ("Weekend brunch", "weekend"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")]),
    "town": ("menu-townhouse.html", "Delamina Townhouse", [("À la carte", "a-la-carte"), ("Lunch &amp; pre-theatre", "pre-theatre"), ("Sharing menu", "sharing"), *XM, ("Cocktails &amp; wine", "drinks")]),
}
_VSHORT = {"mary": ("Delamina", "in Marylebone"), "east": ("Delamina EAST", "Shoreditch"), "town": ("Delamina Townhouse", "Covent Garden")}


def menu_picker(fixed="", clamp=False, only=("east", "mary", "town")):
    """Choose a restaurant, then a menu; the page shows that restaurant's real menu.
    fixed: show only this menu (e.g. "christmas") and hide the menu buttons."""
    vb, mb, fall = "", "", ""
    for i, k in enumerate(only):
        page, name, tabs = MENU_TABS[k]
        n, a = _VSHORT[k]
        vb += f'<button class="mpick-v" type="button" data-venue="{k}" data-page="{page}" data-book="{BOOK[k]}" data-name="{name}" aria-pressed="{"true" if i == 0 else "false"}">{n}<small>{a}</small></button>'
        btns = "".join(f'<button class="mpick-m" type="button" data-pane="{h}" aria-pressed="{"true" if j == 0 else "false"}">{l}</button>' for j, (l, h) in enumerate(tabs))
        mb += f'<div class="mpick-menus" data-for="{k}"{"" if i == 0 else " hidden"}>{btns}</div>'
        fall += f'<a class="btn" href="{page}{"#" + fixed if fixed else ""}">{name} menus</a>'
    first = MENU_TABS[only[0]]
    return f"""<div class="mpick" data-mpick{f' data-fixed="{fixed}"' if fixed else ''}{' data-clamp' if clamp else ''}>
      <div class="mpick-row"><span class="mpick-lbl">Restaurant</span><div class="mpick-venues">{vb}</div></div>
      {'' if fixed else f'<div class="mpick-row"><span class="mpick-lbl">Menu</span>{mb}</div>'}
      <div class="mlive" aria-live="polite"><div class="mlive-fallback btn-row">{fall}</div></div>
      <div class="mlive-more" hidden><button class="btn btn-sm" type="button">Show the whole menu</button></div>
      <p class="mnote">Sample menus. Dishes and prices change with the seasons and may differ slightly on the day.</p>
      <div class="btn-row mpick-go"><a class="btn btn-solid" data-mpick-open href="{first[0]}{"#" + fixed if fixed else ""}">Open the full menus</a><a class="btn" data-mpick-book href="{BOOK[only[0]]}" target="_blank" rel="noopener">Book a table</a></div>
    </div>"""


def pd_card(img, name, sub, cap, href, pos="center"):
    return f"""<a class="room-card pd3-card" href="{href}">
      <div class="room-img"><img src="{img}" alt="Private dining at {name}" loading="lazy" style="object-position:{pos}"></div>
      <span class="room-name">{name}</span><span class="room-cap">{cap}</span><span class="room-venue">{sub}</span>
    </a>"""


def room(img, venue, name, cap):
    return f"""<figure class="room-card">
      <div class="room-img"><img src="{img}" alt="{name}, Delamina {venue}" loading="lazy"></div>
      <figcaption><span class="room-venue">{venue}</span><span class="room-name">{name}</span><span class="room-cap">{cap}</span></figcaption>
    </figure>"""


def find_card(key, area, name, img, addr, hrs, phone, page, pos="center"):
    return f"""<article class="fcard reveal">
      <a class="fcard-img" href="{page}"><img src="{img}" alt="{name}" loading="lazy" style="object-position:{pos}"></a>
      <span class="eyebrow">{area}</span>
      <h3>{name}</h3>
      <p>{addr}</p>
      <p class="fcard-hrs">{hrs}</p>
      <a class="fcard-tel" href="tel:{phone[1]}">{phone[0]}</a>
      <div class="btn-row"><a class="btn btn-solid btn-sm" href="{BOOK[key]}" target="_blank" rel="noopener">Book a table</a><a class="btn btn-sm" href="{page}">Menus &amp; details</a></div>
    </article>"""


home = head("Delamina — Eastern Mediterranean restaurants in Shoreditch, Marylebone & Covent Garden",
            "Seasonal Eastern Mediterranean home cooking from Limor and Amir, at three London restaurants: Delamina EAST in Shoreditch, Delamina in Marylebone and Delamina Townhouse in Covent Garden.",
            body_class="home")
home += header("", announce=False)
home += f"""
<main>
<section class="hx">
  <video class="hero-video" autoplay muted loop playsinline preload="auto" poster="images/hero-poster.jpg" aria-hidden="true"
    data-desktop="video/hero.mp4" data-mobile="video/hero-mobile.mp4" data-poster-mobile="images/hero-poster-mobile.jpg"></video>
  <div class="hx-shade"></div>
  <div class="hx-center">
    <h1 class="hx-logo"><span class="sr-only">Delamina: Eastern Mediterranean restaurants in London</span>{LOGO}</h1>
    <p class="hx-tag">Seasonal dishes inspired by our Eastern Mediterranean home cooking</p>
    <p class="hx-sub">Three sister restaurants from Limor &amp; Amir's family kitchen, each with a character of its own</p>
  </div>
  <nav class="bookbar" aria-label="Book a table">
    <a href="{BOOK['east']}" target="_blank" rel="noopener"><span class="bb-k">Book a table</span><span class="bb-v">Shoreditch</span><span class="bb-a">Delamina EAST, Commercial Street, E1</span><b aria-hidden="true">&rarr;</b></a>
    <a href="{BOOK['mary']}" target="_blank" rel="noopener"><span class="bb-k">Book a table</span><span class="bb-v">Marylebone</span><span class="bb-a">Delamina, 56–58 Marylebone Lane, W1</span><b aria-hidden="true">&rarr;</b></a>
    <a href="{BOOK['town']}" target="_blank" rel="noopener"><span class="bb-k">Book a table</span><span class="bb-v">Covent Garden</span><span class="bb-a">Delamina Townhouse, Tavistock Street, WC2</span><b aria-hidden="true">&rarr;</b></a>
  </nav>
</section>

<section id="whats-on" class="won">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">What's on</span><h2>This season at Delamina</h2></div>
      <a class="link" href="whats-on.html">Everything that's on</a>
    </div>
    <div class="won-grid{'' if XMAS_ON else ' won-4'}">
      {wcard('wcard-feature','christmas.html',IMG['xmas_table'],'Now booking','Christmas at Delamina','Feast sharing menus from £64 per guest, for tables of eight up to the whole restaurant.','Festive menus &amp; parties') if XMAS_ON else ''}
      {wcard('','brunch.html',IMG['brunch_table'],'Weekends &amp; bank holidays','Weekend brunch','Shakshukas and mazetim alongside house classics, at EAST and Marylebone.','Brunch at Delamina')}
      {wcard('','menu-townhouse.html#pre-theatre',IMG['town_3'],'At lunch and before the show','Lunch &amp; pre-theatre','Two courses at lunch or before the curtain at the Townhouse, in the middle of Theatreland.','See the menu')}
      {wcard('','pour-and-plate.html',IMG['wine'],'Wine dinners','Pour &amp; Plate','Small producers, their wines and the menu written to match.','Next edition')}
      {wcard('','new-years-eve.html',IMG['cheers'],'31 December','New Year\u2019s Eve','At Delamina in Marylebone and Delamina Townhouse, with the full à la carte menu.','New Year&rsquo;s Eve at Delamina','center 60%')}
    </div>
  </div>
</section>

<section id="menus" class="menus">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Menus</span><h2>Grilled over charcoal, fragrant with herbs and spice, made to share</h2></div>
      <p>Each restaurant has its own menu. Choose one to see what is on.</p>
    </div>
    {menu_picker()}
  </div>
</section>

<section id="story" class="storyx">
  <div class="storyx-img"><img src="{IMG['founders']}" alt="Limor and Amir, founders of Delamina" loading="lazy"></div>
  <div class="storyx-text">
    <span class="eyebrow">Our story</span>
    <h2 class="reveal">Delamina is Limor and Amir: a wife and husband cooking the food they grew up eating</h2>
    <p class="reveal">Limor is self-taught. Her cooking comes from her father's kitchen and her family's Middle Eastern and European roots: plenty of vegetables, a charcoal grill, herbs and spices used generously. It started with a residency at Shoreditch House. Ten years and three restaurants later, she still writes every menu, and they still run it together as a family.</p>
    <p class="reveal">Her cookbook, <em>My Tel Aviv Table</em>, brings the same recipes home.</p>
    <div class="btn-row reveal"><a class="btn btn-light" href="our-story.html">Read our story</a><a class="btn btn-light" href="cookbook.html">The cookbook</a></div>
  </div>
</section>

<section id="private-dining" class="pdx">
  <div class="wrap pdx-head">
    <span class="eyebrow">Private dining &amp; events</span>
    <h2 class="pdx-big reveal">A room of your own, and a table to share</h2>
    <div class="pdx-sub reveal">
      <p>From birthdays and baby showers to engagements, anniversaries and work events. Spaces for 8 to 120 guests in Shoreditch, Marylebone and Covent Garden.</p>
      <div class="btn-row"><a class="btn btn-dark" href="private-dining.html#brochure">Get the brochure</a><a class="btn" href="private-dining.html#enquire">Make an enquiry</a><a class="btn" href="private-dining.html">More information</a></div>
    </div>
  </div>
  <div class="wrap pd3">
    {pd_card(IMG['garden'], 'Delamina EAST', 'Shoreditch', 'up to 70', 'private-dining.html#shoreditch')}
    {pd_card(IMG['mary_interior'], 'Delamina', 'in Marylebone', 'up to 120', 'private-dining.html#marylebone')}
    {pd_card(IMG['drawing'], 'Delamina Townhouse', 'Covent Garden', 'up to 34', 'private-dining.html#covent-garden')}
  </div>
</section>

<section id="restaurants" class="find">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Our restaurants</span><h2>Find your Delamina</h2></div>
      <p>Eastern Mediterranean restaurants in Shoreditch, Marylebone and Covent Garden, open every day. Three sister restaurants: the cooking style is shared; the menu, the room and the mood are each restaurant's own.</p>
    </div>
    <div class="find-grid">
      {find_card('east','Shoreditch','Delamina EAST',IMG['east_2'],'151–153 Commercial Street, London E1 6BJ','Mon–Fri 12–9.30pm<br>Sat 11am–9.30pm · Sun 11am–8.30pm',('020 7078 0770','+442070780770'),'east.html','center 40%')}
      {find_card('mary','Marylebone','Delamina in Marylebone',IMG['mary_exterior'],'56–58 Marylebone Lane, London W1U 2NX','Mon–Fri 12–3.30pm &amp; 5–9.30pm<br>Sat &amp; Sun brunch from 10.30am, dinner from 5pm',('020 3026 6810','+442030266810'),'marylebone.html')}
      {find_card('town','Covent Garden','Delamina Townhouse',IMG['town_dining'],'13–15 Tavistock Street, London WC2E 7PS','Mon–Sat 12–9.30pm<br>Sun 12–4pm',('020 4586 5555','+442045865555'),'townhouse.html')}
    </div>
  </div>
</section>

<section class="newsx">
  <div class="wrap newsx-inner">
    <div><h2>Hear it first</h2><p>New menus, Pour &amp; Plate dates and first word on Christmas and New Year, once or twice a month.</p></div>
    <a class="btn btn-dark" href="{NEWSLETTER}" target="_blank" rel="noopener">Join the mailing list</a>
  </div>
</section>
</main>
"""
home += FOOTER


# ---------------------------------------------------------------- VENUE PAGES
import json as _json
_MENUS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "menus.json"), encoding="utf-8"))
_TAGNAME = {"VG": "Vegan and dairy free", "V": "Vegetarian", "GF": "Gluten free", "DF": "Dairy free"}


def bgvideo(name, cls="hero-video"):
    """Looping background video: wide cut on desktop, vertical cut on phones."""
    return (f'<video class="{cls}" autoplay muted loop playsinline preload="auto" poster="video/{name}.jpg" aria-hidden="true" '
            f'data-desktop="video/{name}.mp4" data-mobile="video/{name}-mobile.mp4" data-poster-mobile="video/{name}-mobile.jpg"></video>')


REEL_ALT = {"dessert": "A parfait with pomegranate, sesame crumble and syrup",
            "book_shoot": "Limor Chen styling a dish at the photo shoot for My Tel Aviv Table",
            "book_signing": "Limor Chen signing copies of My Tel Aviv Table at a restaurant table"}


def reel(name, caption):
    """Vertical clip that loads and plays only when scrolled into view. A name starting "img:" puts a still photograph in the strip."""
    if name.startswith("img:"):
        k = name[4:]
        return (f'<figure class="reel reel-still"><img src="{IMG[k]}" alt="{REEL_ALT.get(k, caption)}" loading="lazy" data-sizes="(max-width: 760px) 62vw, 25vw">'
                f'<figcaption>{caption}</figcaption></figure>')
    return (f'<figure class="reel"><video muted loop playsinline preload="none" poster="video/reel-{name}.jpg" data-lazy="video/reel-{name}.mp4" aria-hidden="true"></video>'
            f'<figcaption>{caption}</figcaption></figure>')


def reels(items, eyebrow="", title=""):
    head_ = f'<div class="wrap reels-head"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>' if title else ""
    return f'<section class="reels">{head_}<div class="reels-row">{"".join(reel(n, c) for n, c in items)}</div></section>'


def tour(name, label, length):
    """A film with sound: shows a still and a play button, plays with controls once clicked."""
    return (f'<figure class="tour reveal"><video playsinline preload="none" poster="video/{name}.jpg" src="video/{name}.mp4"></video>'
            f'<button class="tour-play" type="button" aria-label="Play: {label}"><span class="tour-ico" aria-hidden="true"></span>'
            f'<span class="tour-label">{label}<small>{length} &nbsp;·&nbsp; with sound</small></span></button></figure>')


def pick_dishes(venue, wanted):
    out = ""
    for sec in _MENUS[venue]["alc"]:
        for it in sec["items"]:
            if any(it["text"].startswith(w) for w in wanted):
                tg = "".join(f'<abbr class="tg" title="{_TAGNAME[t]}">{t}</abbr>' for t in it.get("tags", []))
                out += f'<div class="ml-item"><div class="ml-text"><span>{it["text"]} {tg}</span></div><div class="ml-price">{it.get("price", "")}</div></div>'
    return out


VENUES = {
    "mary": dict(
        slug="marylebone.html", menu="menu-marylebone.html", data="marylebone", video="hero-marylebone",
        area="Marylebone", name="Delamina in Marylebone",
        title="Delamina in Marylebone — Eastern Mediterranean restaurant, Marylebone Lane",
        desc="Delamina in Marylebone: Eastern Mediterranean brunch, lunch and dinner on Marylebone Lane, with private dining for 8 to 120.",
        tag="A Marylebone Village landmark, a step off the high street",
        statement="A buzzy restaurant over two floors on Marylebone Lane, with a charcoal grill and a table that fills up with plates",
        about="Come for a vibrant lunch, a candlelit dinner or brunch at the weekend, when the shakshukas and the mazetim take over until mid-afternoon.",
        facts=["Lunch &amp; dinner daily", "Brunch at weekends &amp; bank holidays", "Private rooms for 8 to 120", "Card payments only"],
        addr="56–58 Marylebone Lane", post="London W1U 2NX", phone=("020 3026 6810", "+442030266810"),
        hours=[("Monday – Friday", "12 – 3.30pm · 5 – 9.30pm"), ("Saturday", "Brunch 10.30am – 3.15pm · 5 – 9.30pm"), ("Sunday", "Brunch 10.30am – 3.15pm · 5 – 9pm")],
        today=["10.30am – 3.15pm and 5 – 9pm", "12 – 3.30pm and 5 – 9.30pm", "12 – 3.30pm and 5 – 9.30pm", "12 – 3.30pm and 5 – 9.30pm", "12 – 3.30pm and 5 – 9.30pm", "12 – 3.30pm and 5 – 9.30pm", "10.30am – 3.15pm and 5 – 9.30pm"],
        dishes=["Smokey aubergine", "Charred cauliflower", "House beef shawarma", "Lamb baharat", "Seabass chermoula", "Grilled tiger prawns"],
        menus=[("À la carte", "a-la-carte"), ("Brunch", "brunch"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")],
        reels=[("mary-room", "Evenings on Marylebone Lane"), ("cocktail-shake", "Something to start"), ("kitchen-grill", "From the charcoal grill"), ("mary-brunch", "Brunch on the terrace")],
        won=[("menu-marylebone.html#brunch", "mary_brunch", "Weekends &amp; bank holidays", "Weekend brunch", "From 10.30am: shakshukas and mazetim alongside house classics.", "Brunch menu", "center 72%"),
             ("menu-marylebone.html#christmas", "xmas_table", "Now booking", "Christmas feast", "A feast sharing menu at £67 per guest, for tables and private parties.", "Christmas menu", "center"),
             ("new-years-eve.html", "mary_lights", "31 December", "New Year’s Eve", "The full à la carte menu, at the time that suits you.", "Details", "center 35%")],
        pd_title="The Family Room downstairs, or both floors to yourselves",
        pd_text="Sample menus and floor plans are in the private dining brochure.",
        rooms=[("The Family Room", "25 – 30 guests", "Downstairs, with views of the semi-open kitchen. Mediterranean vibes and a flexible layout."),
               ("Exclusive hire", "75 seated · 120 standing", "Both floors, the bar and the kitchen.")],
        pd_img="mary_interior", pd_anchor="marylebone",
        find="A step off Marylebone High Street",
        travel="Bond Street station (Elizabeth, Central and Jubilee lines) is just two minutes' walk away. Baker Street is about ten minutes' walk.",
        mapq="Delamina+Marylebone+56-58+Marylebone+Lane+London+W1U+2NX",
    ),
    "east": dict(
        slug="east.html", menu="menu-east.html", data="east", video="hero-east",
        area="Shoreditch", name="Delamina EAST",
        title="Delamina EAST — Eastern Mediterranean restaurant, Shoreditch",
        desc="Delamina EAST on Commercial Street, Shoreditch: Eastern Mediterranean sharing plates, weekend brunch and three private rooms.",
        tag="Part of the Shoreditch landscape, on Commercial Street",
        statement="A long-standing East London favourite, between Spitalfields Market and Shoreditch High Street",
        about="Open from lunch to dinner, with brunch specials at the weekend.",
        facts=["Open from lunch to dinner", "Brunch specials at weekends", "Three private spaces", "Card payments only"],
        addr="151–153 Commercial Street", post="London E1 6BJ", phone=("020 7078 0770", "+442070780770"),
        hours=[("Monday – Friday", "12 – 9.30pm"), ("Saturday", "11am – 9.30pm"), ("Sunday", "11am – 8.30pm")],
        today=["11am – 8.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "11am – 9.30pm"],
        dishes=["Carpaccio of golden beetroot", "Lettuce cups", "Charred cauliflower", "Angus beef koftas", "House beef rump shawarma", "Whole crispy seabass"],
        menus=[("À la carte", "a-la-carte"), ("Weekend brunch", "weekend"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")],
        reels=[("east-evening", "Dinner at EAST"), ("coffee", "Behind the bar"), ("east-grill", "From the kitchen"), ("east-brunch", "Weekend brunch")],
        won=[("menu-east.html#weekend", "east_brunch", "Saturdays &amp; Sundays", "Weekend brunch", "Brunch specials until 3.30pm, alongside the full menu.", "Weekend menu", "center"),
             ("menu-east.html#christmas", "xmas_table", "Now booking", "Christmas feast", "A feast sharing menu at £64 per guest, for tables and private parties.", "Christmas menu", "center"),
             ("menu-east.html#sharing", "east_sharing", "For the table", "Sharing menus", "Set menus of sharing plates for the whole table.", "Sharing menus", "center")],
        pd_title="Three private spaces, or the whole restaurant",
        pd_text="Sample menus and floor plans are in the private dining brochure.",
        rooms=[("The Green Room", "up to 10 guests", "One large table, fully private."),
               ("The Family Room", "up to 14 guests", "Semi-private, one long table."),
               ("The Garden Room", "up to 30 guests", "Semi-private, plant-filled space for up to 30 seated guests or a larger canapé event. Can be hired with the front section for added privacy and more seating, or as a pre-dinner reception area."),
               ("The whole restaurant", "up to 70 seated guests", "A flexible space for a larger event.")],
        pd_img="garden", pd_anchor="shoreditch",
        find="Between Spitalfields Market and Shoreditch High Street",
        travel="Shoreditch High Street (Overground) is a minute's walk, just opposite. Liverpool Street (Elizabeth, Central, Circle and Metropolitan lines, National Rail) is about five minutes' walk.",
        mapq="Delamina+EAST+151-153+Commercial+Street+London+E1+6BJ",
    ),
    "town": dict(
        slug="townhouse.html", menu="menu-townhouse.html", data="townhouse", video="hero-townhouse",
        area="Covent Garden", name="Delamina Townhouse",
        title="Delamina Townhouse — Eastern Mediterranean restaurant, Covent Garden",
        desc="Delamina Townhouse: a listed Georgian townhouse on Tavistock Street, Covent Garden. Lunch, dinner and a pre-theatre menu, with elegant private dining spaces.",
        tag="A calm retreat in the middle of Covent Garden",
        statement="A listed Georgian townhouse moments from Covent Garden Piazza, in the middle of Theatreland",
        about="Lunch, dinner and a pre-theatre menu, with elegant private dining spaces and a highly curated wine list.",
        facts=["Lunch and pre-theatre menu", "Highly curated wine list", "Private spaces for up to 34", "Open Monday to Sunday"],
        addr="13–15 Tavistock Street", post="London WC2E 7PS", phone=("020 4586 5555", "+442045865555"),
        hours=[("Monday – Saturday", "12 – 9.30pm"), ("Sunday", "12 – 4pm")],
        today=["12 – 4pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm", "12 – 9.30pm"],
        dishes=["Kubaneh", "Roasted cauliflower", "Beef & lamb koftas", "Beef shawarma", "Whole crispy seabass", "Za’atar giant prawns"],
        menus=[("À la carte", "a-la-carte"), ("Lunch &amp; pre-theatre", "pre-theatre"), ("Sharing menu", "sharing"), *XM, ("Cocktails &amp; wine", "drinks")],
        reels=[("town-room", "A listed Georgian townhouse"), ("town-grill", "From the charcoal grill"), ("town-feast", "Kubaneh for the table"), ("town-snug", "The Big Snug")],
        won=[("menu-townhouse.html#pre-theatre", "town_3", "At lunch and before the show", "Lunch &amp; pre-theatre menu", "Two courses at lunch or before the curtain. Tell us your show time when you book.", "See the menu", "center"),
             ("menu-townhouse.html#christmas", "xmas_table", "Now booking", "Christmas feast", "A feast sharing menu at £69 per guest, for tables and private parties.", "Christmas menu", "center"),
             ("new-years-eve.html", "wine", "31 December", "New Year’s Eve", "The full à la carte menu, at the time that suits you.", "Details", "center 60%")],
        pd_title="Three private spaces in a listed Georgian townhouse",
        pd_text="Sample menus and floor plans are in the private dining brochure.",
        rooms=[("The Big Snug", "up to 16 guests", "Low light, one long table, curtains shut."),
               ("The Drawing Room", "up to 34 guests", "A Georgian masterpiece: large windows, panelled walls, a fireplace."),
               ("The Arts Room", "up to 22 guests", "Light-filled space. Period features meet modern art."),
               ("Both rooms together", "a flexible space", "The Drawing Room and the Arts Room, taken together.")],
        pd_img="drawing", pd_anchor="covent-garden", tour="tour-townhouse",
        find="Moments from Covent Garden Piazza",
        travel="Covent Garden station (Piccadilly line) is a few minutes' walk. Charing Cross and Temple are also close.",
        mapq="Delamina+Townhouse+13-15+Tavistock+Street+London+WC2E+7PS",
    ),
}


# Christmas is over by the time the site goes live. Set XMAS_ON = True next season and every Christmas card,
# link, menu tab and FAQ comes back. While it is off, christmas.html is a redirect to What's On.
# Menu cards on the restaurant pages. Every picture is from that restaurant (Christmas is the group's Christmas shoot).
MENU_IMG = {"a-la-carte": {"east": "east_dish", "mary": "mary_prawns", "town": "tuna"},
            "weekend": "east_brunch", "brunch": "mary_brunch",
            "sharing": {"east": "east_sharing", "mary": "mary_busy", "town": "spread"},
            "christmas": "xmas_table",
            "wine": {"east": "east_fizz", "mary": "pour"},
            "pre-theatre": "table_overhead", "drinks": "town_cheers"}
MENU_POS = {"lamb": "72% center"}   # where to centre a picture inside the tall menu card
if not XMAS_ON:
    for _v in VENUES.values():
        _v["won"] = [w for w in _v["won"] if "#christmas" not in w[0]]


FAMILY = {
    "mary": ("family_tiberias_c", "Limor&rsquo;s family in Tiberias in the 1960s",
             "Limor as a child, circled in white, with her family, including her mum and grandmother, also circled. This picture was taken in Tiberias in the 1960s, and it is the photograph on our business card."),
    "east": ("family_uruguay", "Amir&rsquo;s family in Uruguay in the 1940s",
             "Amir&rsquo;s family, with his dad and grandparents circled in white. This picture was taken in Uruguay in the 1940s, and it is the photograph on our business card."),
    "town": ("family_telaviv", "Amir&rsquo;s family in Tel Aviv in the 1960s",
             "Amir&rsquo;s grandfather and father with, in the middle, his great uncle, who is a survivor of Schindler&rsquo;s List. This picture was taken in Tel Aviv in the 1960s, and it is the photograph on our business card."),
}


def family_block(key):
    img, alt, text = FAMILY[key]
    return f"""<section class="fam">
  <div class="wrap fam-grid">
    <figure class="fam-photo reveal"><img src="{IMG[img]}" alt="{alt}" loading="lazy" data-sizes="(max-width: 860px) 90vw, 46vw"></figure>
    <div class="fam-body">
      <span class="eyebrow">From the family album</span>
      <h2>The photograph on our card</h2>
      <p>{text}</p>
      <a class="link" href="our-story.html#family">Our story</a>
    </div>
  </div>
</section>"""


def venue_page(key):
    v = VENUES[key]
    mcards = ""
    for l, hsh in v["menus"]:
        im = MENU_IMG[hsh]
        ik = im[key] if isinstance(im, dict) else im
        im = IMG[ik]
        mpos = f' style="object-position:{MENU_POS[ik]}"' if ik in MENU_POS else ""
        mcards += f'<a class="mcx" href="{v["menu"]}#{hsh}"><img src="{im}" alt="{l} menu at {v["name"]}" loading="lazy" data-sizes="(max-width: 860px) 50vw, 20vw"{mpos}><span>{l}<b aria-hidden="true">&rarr;</b></span></a>'
    bank = " Brunch is also served on bank holidays." if key in ("mary", "east") else ""
    hours_rows = "".join(f'<div class="hr-row"><span>{d}</span><span>{t}</span></div>' for d, t in v["hours"])
    today = _json.dumps(v["today"]).replace('"', "&quot;")
    facts = "".join(f"<li>{f}</li>" for f in v["facts"])
    mlinks = "".join(f'<a class="mlink" href="{v["menu"]}#{h}">{l}</a>' for l, h in v["menus"])
    cards = "".join(wcard("", href, IMG[img], when, ttl, txt, cta, pos) for href, img, when, ttl, txt, cta, pos in v["won"])
    rooms_ = "".join(f'<div class="rr"><div class="rr-top"><h3>{n}</h3><span>{c}</span></div><p>{d}</p></div>' for n, c, d in v["rooms"])
    others = "".join(find_card(k, o["area"], o["name"], IMG[{"mary": "mary_exterior", "east": "east_2", "town": "town_dining"}[k]], o["addr"] + ", " + o["post"], "<br>".join(f"{d}: {t}" for d, t in o["hours"]), o["phone"], o["slug"]) for k, o in ((x, VENUES[x]) for x in ("east", "mary", "town")) if k != key)
    short = "EAST" if key == "east" else ("the Townhouse" if key == "town" else "Marylebone")
    h = head(v["title"], v["desc"])
    h += header("restaurants", BOOK[key])
    h += f"""
<main class="vp">
<section class="hx vp-hero">
  {bgvideo(v["video"])}
  <div class="hx-shade"></div>
  <div class="hx-center">
    {"" if key == "mary" else f'<span class="vp-area">{v["area"]}</span>'}
    <h1 class="vp-name">{v["name"]}</h1>
    <p class="hx-sub">{v["tag"]}</p>
  </div>
  <nav class="bookbar infobar" aria-label="{v["name"]} essentials">
    <a href="{BOOK[key]}" target="_blank" rel="noopener"><span class="bb-k">Reserve</span><span class="bb-v">Book a table</span><b aria-hidden="true">&rarr;</b></a>
    <a href="#hours"><span class="bb-k">Booking hours</span><span class="bb-v bb-s" data-today="{today}" data-today-prefix="Today ">See booking hours</span><b aria-hidden="true">&rarr;</b></a>
    <a href="#find"><span class="bb-k">Find us</span><span class="bb-v bb-s">{v["addr"]}</span><b aria-hidden="true">&rarr;</b></a>
    <a href="tel:{v["phone"][1]}"><span class="bb-k">Call</span><span class="bb-v bb-s">{v["phone"][0]}</span><b aria-hidden="true">&rarr;</b></a>
  </nav>
</section>

<section class="vp-intro">
  <div class="wrap vp-intro-grid">
    <div class="vp-about">
      <span class="eyebrow">The restaurant</span>
      <h2 class="reveal">{v["statement"]}</h2>
      <p class="reveal">{v["about"]}</p>
    </div>
    <aside class="vp-hours reveal" id="hours">
      <span class="eyebrow">Booking hours</span>
      {hours_rows}
      <p class="vp-hours-note">We stay open for two hours after the last booking. Last orders are 15 minutes after the last booking time.{bank}</p>
      <div class="btn-row"><a class="btn btn-dark" href="{BOOK[key]}" target="_blank" rel="noopener">Book a table</a><a class="btn" href="tel:{v["phone"][1]}">{v["phone"][0]}</a></div>
    </aside>
  </div>
</section>

<section id="menus" class="vp-menu">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Menus</span><h2>On the menu at {short}</h2></div>
      <p>Sample menus. Dishes and prices change with the seasons.</p>
    </div>
  </div>
  <div class="mcx-row">{mcards}</div>
</section>

{reels(v["reels"])}

<section class="won vp-won">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">What's on</span><h2>Happening at {short}</h2></div><a class="link" href="whats-on.html">Everything that's on</a></div>
    <div class="won-grid won-{len(v["won"])}">{cards}</div>
  </div>
</section>

<section id="rooms" class="pdx vp-pd">
  <div class="wrap vp-pd-grid">
    <div>
      <span class="eyebrow">Private dining at {short}</span>
      <h2 class="pdx-big reveal">{v["pd_title"]}</h2>
      <p class="vp-pd-text">{v["pd_text"]}</p>
      <div class="rrs">{rooms_}</div>
      <div class="btn-row"><a class="btn btn-dark" href="private-dining.html#brochure">Get the brochure</a><a class="btn" href="private-dining.html#enquire">Make an enquiry</a><a class="btn" href="private-dining.html#{v["pd_anchor"]}">More information</a></div>
    </div>
    {tour(v["tour"], "Walk through with co-founder Amir", "1 min 28") if v.get("tour") else f'<div class="vp-pd-img"><img src="{IMG[v["pd_img"]]}" alt="Private dining at {v["name"]}" loading="lazy"></div>'}
  </div>
</section>

<section id="find" class="vp-find">
  <div class="wrap map">
    <div class="vp-find-text">
      <span class="eyebrow">Find us</span>
      <h2>{v["find"]}</h2>
      <p class="vp-addr">{v["addr"]}<br>{v["post"]}</p>
      <p>{v["travel"]}</p>
      <div class="btn-row"><a class="btn btn-solid btn-sm" href="https://www.google.com/maps/search/?api=1&query={v["mapq"]}" target="_blank" rel="noopener">Open in Maps</a><a class="btn btn-sm" href="tel:{v["phone"][1]}">{v["phone"][0]}</a></div>
    </div>
    <iframe title="Map — {v["name"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={v["mapq"]}&output=embed"></iframe>
  </div>
</section>

<section class="find vp-others">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">Our other restaurants</span><h2>Our sister restaurants</h2></div></div>
    <div class="find-grid find-2">{others}</div>
  </div>
</section>
</main>
"""
    return h + FOOTER


marylebone = venue_page("mary")
east = venue_page("east")
townhouse = venue_page("town")


# ---------------------------------------------------------------- RESTAURANTS (directory)
def rpanel(key):
    v = VENUES[key]
    img = IMG[{"mary": "mary_exterior", "east": "east_2", "town": "town_dining"}[key]]
    today = _json.dumps(v["today"]).replace('"', "&quot;")
    return f"""<article class="rpanel">
      <img src="{img}" alt="{v["name"]}" {'fetchpriority="high"' if key == "east" else 'loading="lazy"'} data-sizes="(max-width: 760px) 75vw, (max-width: 960px) 100vw, 60vw">
      <video muted loop playsinline preload="none" data-hover="video/{v["video"]}-mobile.mp4" aria-hidden="true"></video>
      <div class="rpanel-body">
        <span class="rpanel-area">{v["area"]}</span>
        <h2><a class="rpanel-link" href="{v["slug"]}">{v["name"]}</a></h2>
        <p class="rpanel-tag">{v["tag"]}</p>
        <dl class="rpanel-info">
          <div><dt>Address</dt><dd>{v["addr"]}, {v["post"]}</dd></div>
          <div><dt>Booking hours</dt><dd data-today="{today}" data-today-prefix="Today ">See the restaurant page</dd></div>
        </dl>
        <div class="rpanel-actions"><a class="btn btn-solid btn-sm" href="{BOOK[key]}" target="_blank" rel="noopener">Book a table</a><span class="go">Visit {v["name"].replace("Delamina ", "")} <b aria-hidden="true">&rarr;</b></span></div>
      </div>
    </article>"""


restaurants = head("Our restaurants — Delamina EAST, Marylebone and Townhouse", "Delamina's three London restaurants: EAST in Shoreditch, Marylebone and the Townhouse in Covent Garden. Addresses, booking times and links to each.")
restaurants += header("restaurants")
restaurants += f"""
<main class="rest">
<section class="rest-head">
  <div class="wrap">
    <div><span class="eyebrow">Our restaurants</span><h1>Three sister restaurants</h1></div>
    <p>The cooking style is shared. The menu, the room and the mood are each restaurant's own.</p>
  </div>
</section>
<section class="rpanels">
  {rpanel("east")}
  {rpanel("mary")}
  {rpanel("town")}
</section>
</main>
"""
restaurants += FOOTER


# ---------------------------------------------------------------- PRIVATE DINING
def pd_venue(anchor, key, area, name, intro, rooms, img, flip=False, extra="", pos="center"):
    """One restaurant on the private dining page: a green name block beside its photo, then its rooms."""
    v = VENUES[key]
    cards = ""
    for rn, cap, rd, im in rooms:
        pic = f'<div class="prc-img"><img src="{im}" alt="{rn}, {name}" loading="lazy"></div>' if im else ""
        cards += f'<article class="prc reveal">{pic}<div class="prc-body"><span class="prc-venue">{name}</span><h3>{rn}</h3><span class="cap">{cap}</span><p>{rd}</p></div></article>'
    return f"""
<section id="{anchor}" class="pdv{' flip' if flip else ''}">
  <div class="pdv-head">
    <div class="pdv-id">
      <span class="eyebrow">{area}</span>
      <h2>{name}</h2>
      <p>{intro}</p>
      <div class="btn-row"><a class="btn btn-dark btn-sm" href="#brochure">Get the brochure</a><a class="btn btn-sm" href="#enquire">Enquire</a><a class="btn btn-sm" href="tel:{v["phone"][1]}">{v["phone"][0]}</a><a class="btn btn-sm" href="{v["slug"]}">Restaurant page</a></div>
    </div>
    <div class="pdv-img"><img src="{img}" alt="{name}" loading="lazy" style="object-position:{pos}"></div>
  </div>
  <div class="wrap pdv-body">
    {extra}
    <div class="pdv-rooms n{len(rooms)}">{cards}</div>
  </div>
</section>"""


pd = head("Private Dining & Events — Delamina, London",
          "Private dining rooms and exclusive hire at Delamina EAST (Shoreditch), Delamina in Marylebone and Delamina Townhouse (Covent Garden). Nine spaces, 8 to 120 guests, menus built for sharing.")
pd += header("private-dining")
pd += f"""
<main>
<section class="venue-hero" style="min-height:56vh">
  {bgvideo("hero-private")}
  <div class="wrap">
    <span class="eyebrow">Private dining &amp; events</span>
    <h1>Three private dining destinations, one warm Eastern Mediterranean table</h1>
    <p class="lede" style="max-width:640px">Nine spaces across Shoreditch, Marylebone and Covent Garden, for 8 to 120 guests, with menus built for sharing and a team who'll tailor the details.</p>
    <div class="btn-row" style="margin-top:8px"><a class="btn btn-solid" href="#brochure">Get the brochure</a><a class="btn btn-light" href="#enquire">Make an enquiry</a></div>
  </div>
</section>

<section class="section-tight bg-light">
  <div class="wrap stats-row">
    <div class="stat"><b>9</b><span>Spaces</span></div>
    <div class="stat"><b>8 – 120</b><span>Guests</span></div>
    <div class="stat"><b>3</b><span>Neighbourhoods</span></div>
  </div>
</section>

<section id="occasions" class="section pd-occ">
  <div class="wrap">
    <div class="section-head" style="margin-bottom:0">
      <div class="stack"><span class="eyebrow">Occasions</span><h2>From birthdays and baby showers to engagements, anniversaries and work events</h2></div>
      <p class="lede" style="font-size:17px">Seated dinners served from our sharing menus, canapé parties, and exclusive hire for product launches and company events. Vegetarian, vegan and gluten-free guests are covered as standard. Tell us the occasion and the number and we'll suggest the space.</p>
    </div>
  </div>
</section>

<section id="brochure" class="bro">
  <div class="wrap bro-grid">
    <div class="bro-cover reveal" aria-hidden="true">
      <div class="bro-page">
        <img src="{IMG['drawing']}" alt="" loading="lazy">
        <div>{LOGO}<b>Private dining<br>&amp; events</b><span>Shoreditch &nbsp;·&nbsp; Marylebone &nbsp;·&nbsp; Covent Garden</span></div>
      </div>
    </div>
    <div>
      <span class="eyebrow">The private dining brochure</span>
      <h2>Download the brochure for detail on floor plans, sample menus and pricing</h2>
      <form data-demo class="bro-form">
        <label class="sr-only" for="b-name">Name</label><input id="b-name" type="text" placeholder="Name" autocomplete="name" required>
        <label class="sr-only" for="b-email">Email</label><input id="b-email" type="email" placeholder="Email" autocomplete="email" required>
        <label class="sr-only" for="b-phone">Phone</label><input id="b-phone" type="tel" placeholder="Phone" autocomplete="tel">
        <button class="btn btn-solid" type="submit">Send me the brochure</button>
        <p class="form-msg small"></p>
      </form>
    </div>
  </div>
</section>

{pd_venue('shoreditch', 'east', 'Shoreditch &nbsp;·&nbsp; 151–153 Commercial Street', 'Delamina EAST',
  'Three spaces: the Green Room for 10, the semi-private Family Room for 14 and the Garden Room for 30. Or the whole restaurant, for up to 70 seated guests.',
  [("The Green Room", "Up to 10 guests", "One large table, fully private.", IMG['green']),
   ("The Family Room", "Up to 14 guests", "Semi-private, one long table.", IMG['family']),
   ("The Garden Room", "Up to 30 guests", "Semi-private, plant-filled space for up to 30 seated guests or a larger canapé event. Can be hired with the front section for added privacy and more seating, or as a pre-dinner reception area.", IMG['garden']),
   ("The whole restaurant", "Up to 70 seated guests", "A flexible space for a larger event.", IMG['east_hero'])], IMG['east_rope'], pos="center 55%")}

{pd_venue('marylebone', 'mary', 'Marylebone &nbsp;·&nbsp; 56–58 Marylebone Lane', 'Delamina in Marylebone',
  'The Family Room downstairs seats 25 to 30. Take both floors and it is 75 seated or 120 standing, the largest space in the group.',
  [("The Family Room", "25 – 30 guests", "Downstairs, with views of the semi-open kitchen. Mediterranean vibes and a flexible layout.", ""),
   ("Exclusive hire", "75 seated · 120 standing", "Both floors, the bar and the kitchen, all yours.", "")], IMG['mary_interior'], flip=True)}

{pd_venue('covent-garden', 'town', 'Covent Garden &nbsp;·&nbsp; 13–15 Tavistock Street', 'Delamina Townhouse',
  'A listed Georgian townhouse in the centre of Covent Garden&rsquo;s Theatreland. The Big Snug for 16, the Drawing Room for 34 and the Arts Room for 22, or both rooms as a flexible space.',
  [("The Big Snug", "Up to 16 guests", "Low light, one long table, curtains shut.", IMG['snug']),
   ("The Drawing Room", "Up to 34 guests", "A Georgian masterpiece: large windows, panelled walls, a fireplace.", IMG['drawing']),
   ("The Arts Room", "Up to 22 guests", "Light-filled space. Period features meet modern art.", IMG['arts'])], IMG['town_2'],
  extra=f'''<div class="tour-row">{tour("tour-townhouse", "Walk through with co-founder Amir", "1 min 28")}<div class="tour-text"><span class="eyebrow">Video tour &nbsp;·&nbsp; Delamina Townhouse</span><h3>Let co-founder Amir walk you through the Townhouse</h3><p>From the front door on Tavistock Street and up through every space, in a minute and a half.</p><div class="btn-row"><a class="btn btn-solid" href="#enquire">Enquire about the Townhouse</a></div></div></div>''')}

<section id="menus" class="section-tight bg-olive band">
  <div class="wrap">
    <div class="stack" style="display:flex;flex-direction:column;gap:10px"><span class="eyebrow">Group menus</span><h2 style="color:var(--charcoal)">Menus built for sharing</h2><p style="max-width:600px;font-weight:400">Everything comes to the middle of the table: dips and warm bread, the cauliflower, salads, grills and desserts. Menus for every diet, and a drinks package if you'd like one. The sample menus are in the brochure.</p></div>
    <div class="btn-row"><a class="btn btn-dark" href="#brochure">Get the brochure</a><a class="btn" href="#enquire" style="border-color:var(--charcoal)">Ask for the menus</a></div>
  </div>
</section>

<section id="enquire" class="section">
  <div class="wrap grid-2" style="align-items:start">
    <div class="stack" style="display:flex;flex-direction:column;gap:20px">
      <span class="eyebrow">Enquire</span>
      <h2>Tell us about the occasion</h2>
      <p class="lede" style="font-size:17px">Choose a restaurant and your enquiry goes straight to its team. We'll come back within one working day with availability, the right space and the menus.</p>
      <div class="info" style="margin-top:8px">
        <div class="k"><span class="eyebrow">Delamina EAST</span><a href="tel:+442070780770">020 7078 0770</a><a href="mailto:info@delaminaeast.co.uk">info@delaminaeast.co.uk</a></div>
        <div class="k"><span class="eyebrow">Delamina in Marylebone</span><a href="tel:+442030266810">020 3026 6810</a><a href="mailto:info@delaminamarylebone.co.uk">info@delaminamarylebone.co.uk</a></div>
        <div class="k"><span class="eyebrow">Delamina Townhouse</span><a href="tel:+442045865555">020 4586 5555</a><a href="mailto:info@delaminatownhouse.co.uk">info@delaminatownhouse.co.uk</a></div>
      </div>
      <div class="panel bro-mini" style="margin-top:8px">
        <span class="eyebrow">Not ready to enquire?</span>
        <h3>Take the brochure first.</h3>
        <p>Floor plans, sample menus and pricing are in the brochure.</p>
        <form data-demo class="form-row" style="margin-top:4px">
          <label class="sr-only" for="b2-name">Name</label><input id="b2-name" type="text" placeholder="Name" autocomplete="name" required>
          <label class="sr-only" for="b2-email">Email</label><input id="b2-email" type="email" placeholder="Email" autocomplete="email" required>
          <label class="sr-only" for="b2-phone">Phone</label><input id="b2-phone" type="tel" placeholder="Phone" autocomplete="tel">
          <button class="btn btn-solid" type="submit" style="flex:1 1 100%">Send me the brochure</button>
          <p class="form-msg small" style="width:100%"></p>
        </form>
      </div>
    </div>
    <form data-demo class="form-grid panel panel-light" style="gap:16px">
      <div class="field"><label for="e-name">Your name</label><input id="e-name" type="text" required></div>
      <div class="field"><label for="e-email">Email</label><input id="e-email" type="email" required></div>
      <div class="field"><label for="e-phone">Phone</label><input id="e-phone" type="tel"></div>
      <div class="field"><label for="e-venue">Restaurant</label><select id="e-venue"><option>No preference — suggest one</option><option>Delamina EAST (Shoreditch)</option><option>Delamina in Marylebone</option><option>Delamina Townhouse (Covent Garden)</option></select></div>
      <div class="field"><label for="e-date">Date</label><input id="e-date" type="date"></div>
      <div class="field"><label for="e-guests">Number of guests</label><input id="e-guests" type="number" min="8" max="120" placeholder="8 – 120"></div>
      <div class="field full"><label for="e-occ">Occasion</label><select id="e-occ"><option>Birthday</option><option>Engagement or anniversary</option><option>Baby shower</option><option>Work event or team party</option><option>Product launch</option><option>Christmas party</option><option>Exclusive hire</option><option>Something else</option></select></div>
      <div class="field full"><label for="e-notes">Anything else</label><textarea id="e-notes" placeholder="Timings, dietary needs, budget, the vibe…"></textarea></div>
      <div class="full btn-row" style="align-items:center;gap:20px"><button class="btn btn-solid" type="submit">Send enquiry</button><span class="form-msg small muted"></span></div>
    </form>
  </div>
</section>
<a class="bro-float" href="#brochure" aria-label="Get the private dining brochure"><span>Private dining brochure</span><b aria-hidden="true">Get it &darr;</b></a>
</main>
"""
pd += FOOTER


# ---------------------------------------------------------------- SHARED PARTS FOR STORY + EVENT PAGES
EMAIL = {"mary": "info@delaminamarylebone.co.uk", "east": "info@delaminaeast.co.uk", "town": "info@delaminatownhouse.co.uk"}
VIMG = {"mary": "mary_exterior", "east": "east_2", "town": "town_dining"}


def kb_img(src, pos="center"):
    """Still photo for a hero, with a slow drift so it never sits dead."""
    return f'<img class="hero-video kb" src="{src}" alt="" fetchpriority="high" style="object-position:{pos}">'


def bar(cells):
    """Strip along the bottom of a hero. cells: (label, value, href, small?)"""
    out = ""
    for k, v, href, small in cells:
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        out += f'<a href="{href}"{ext}><span class="bb-k">{k}</span><span class="bb-v{" bb-s" if small else ""}">{v}</span><b aria-hidden="true">&rarr;</b></a>'
    return f'<nav class="bookbar infobar bar-{len(cells)}">{out}</nav>'


def page_hero(media, eyebrow, title, sub, strip="", low=False):
    if sub.endswith(".") and ". " not in sub:
        sub = sub[:-1]
    return f"""<section class="hx vp-hero{" hx-low" if low else ""}">
  {media}
  <div class="hx-shade ev-shade"></div>
  <div class="hx-center">
    <span class="vp-area">{eyebrow}</span>
    <h1 class="vp-name ev-title">{title}</h1>
    <p class="hx-sub">{sub}</p>
  </div>
  {strip}
</section>"""


def intro(eyebrow, statement, paras, card_title, rows, buttons):
    """Opening statement on the left, the practical details in an olive card on the right."""
    ps = "".join(f'<p class="reveal">{p}</p>' for p in paras)
    rs = "".join(f'<div class="hr-row"><span>{k}</span><span>{v}</span></div>' for k, v in rows)
    return f"""<section class="vp-intro ev-intro">
  <div class="wrap vp-intro-grid">
    <div class="vp-about">
      <span class="eyebrow">{eyebrow}</span>
      <h2 class="reveal">{statement}</h2>
      {ps}
    </div>
    <aside class="vp-hours reveal">
      <span class="eyebrow">{card_title}</span>
      {rs}
      <div class="btn-row">{buttons}</div>
    </aside>
  </div>
</section>"""


def dimg(src, alt="", wide=False, pos="center"):
    return f'<figure class="duo-media{" wide" if wide else ""} reveal"><img src="{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></figure>'


def dvid(name):
    return (f'<figure class="duo-media reveal"><video muted loop playsinline preload="none" poster="video/reel-{name}.jpg" '
            f'data-lazy="video/reel-{name}.mp4" aria-hidden="true"></video></figure>')


def duo(media, eyebrow, title, paras, buttons="", cls="", id_="", extra=""):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    bt = f'<div class="btn-row">{buttons}</div>' if buttons else ""
    return f"""<section{f' id="{id_}"' if id_ else ''} class="duo {cls}">
  <div class="wrap duo-grid">
    {media}
    <div class="duo-body">
      <span class="eyebrow">{eyebrow}</span>
      <h2>{title}</h2>
      {ps}{extra}{bt}
    </div>
  </div>
</section>"""


def newsband(title="Hear it first", text="New menus, Pour &amp; Plate dates and first word on Christmas and New Year, once or twice a month."):
    return f"""<section class="newsx">
  <div class="wrap newsx-inner">
    <div><h2>{title}</h2><p>{text}</p></div>
    <a class="btn btn-dark" href="{NEWSLETTER}" target="_blank" rel="noopener">Join the mailing list</a>
  </div>
</section>"""


# ---------------------------------------------------------------- OUR STORY
# The owners' own words on the wine list (10 Dec 2026)
WINE_BLURB = ("The wine list was created to complement our vibrant and layered Eastern Mediterranean dishes, as well as introduce diners to excellent small-production wines from lesser-known regions and winemakers.",)
WINE_INTRO = WINE_BLURB[0]
def road_step(num, img, eyebrow, title, text, href="", cta="", pos="center", alt="", whole=False):
    pic = f'<img src="{img}" alt="{alt or title}" loading="lazy"{' class="whole"' if whole else ""} style="object-position:{pos}">'
    pic = f'<a class="fcard-img" href="{href}">{pic}</a>' if href else f'<span class="fcard-img">{pic}</span>'
    link = f'<a class="go" href="{href}">{cta} <b aria-hidden="true">&rarr;</b></a>' if href else ""
    return f"""<article class="fcard reveal">
      {pic}
      <span class="st-num">{num} &nbsp;·&nbsp; {eyebrow}</span>
      <h3>{title}</h3>
      <p>{text}</p>
      {link}
    </article>"""


story = head("Our Story — Limor & Amir, Delamina", "Delamina is run by wife and husband Limor and Amir. It began with a residency at Shoreditch House and is now three London restaurants and a cookbook, My Tel Aviv Table.")
story += header("story")
story += f"""
<main>
{page_hero(kb_img(IMG['limor'], "center 22%"), "Our story", "Home cooking, taken out to dinner", "Limor and Amir, wife and husband, and three London restaurants", low=True)}

{duo(dimg(IMG['founders_door'], "Limor and Amir outside the restaurant", pos="center 20%"), "Limor &amp; Amir",
     "Wife and husband, and three London restaurants",
     ["Delamina Townhouse is the latest opening from wife-and-husband duo Limor and Amir. Located in a characterful Georgian townhouse filled with period features and artworks, it has quickly become the go-to destination for Eastern Mediterranean cuisine in the heart of Covent Garden’s theatre district.",
      "It continues the couple’s culinary journey, which began with a residency at Shoreditch House and followed with the launch of Delamina EAST in Shoreditch more than 10 years ago and Delamina in Marylebone two years later."])}

<section class="find st-road">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">The journey</span><h2>From one residency to three restaurants</h2></div>
    </div>
    <div class="find-4">
      {road_step("01", IMG['sh_board'], "Where it started", "Shoreditch House", "Limor's cooking, first served as a pop-up restaurant at Shoreditch House, under its first name, Strut &amp; Cluck.", pos="center 64%", alt="The members' events board at Shoreditch House, listing the Strut &amp; Cluck pop-up restaurant at 12:00", whole=True)}
      {road_step("02", IMG['east_2'], "Shoreditch", "Delamina EAST", "The first restaurant, on Commercial Street, moments from Spitalfields Market.", "east.html", "Visit EAST")}
      {road_step("03", IMG['mary_exterior'], "Marylebone", "Delamina in Marylebone", "A second home on Marylebone Lane, with brunch every weekend.", "marylebone.html", "Visit Marylebone")}
      {road_step("04", IMG['town_dining'], "Covent Garden", "Delamina Townhouse", "The latest opening: a Georgian townhouse in the theatre district, full of period features and artworks.", "townhouse.html", "Visit the Townhouse", pos="center 40%")}
    </div>
  </div>
</section>

<section id="family" class="find fam-sec">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">The family</span><h2>The photographs on our walls and cards</h2></div>
      <p>Each restaurant&rsquo;s business card carries a photograph from Limor&rsquo;s or Amir&rsquo;s family.</p>
    </div>
    <div class="fam-wall fam-3">
      {"".join(f'<figure class="reveal"><div class="fam-photo"><img src="{IMG[FAMILY[k][0]]}" alt="{FAMILY[k][1]}" loading="lazy" data-sizes="(max-width: 900px) 90vw, 30vw"></div><figcaption><b>{nm}</b>{FAMILY[k][2].replace(", and it is the photograph on our business card", "")}</figcaption></figure>' for k, nm in (("east", "Delamina EAST"), ("mary", "Delamina in Marylebone"), ("town", "Delamina Townhouse")))}
    </div>
  </div>
</section>

{duo('<div class="duo-pair">' + reel("fish", "Seabass on the charcoal grill") + reel("lamb", "Lamb, off the grill") + '</div>', "Limor's kitchen",
     "Self-taught, intuitive, and generous with herbs and spice",
     ["Limor is the driving force behind the menu, drawing on her eclectic heritage — she was born to a family of middle eastern and European origin — and inspired by her father, a passionate cook who exposed her to the myriad flavours, herbs and spices of the region.",
      "Limor’s recipes are influenced by her interest in healthy eating – grilling, roasting and using herbs and spices to celebrate the raw ingredients, including many vegetarian dishes. Her self-taught and intuitive approach results in dishes that are wholesome, nutritious and with a unique flavour combination."],
     '<a class="btn" href="menus.html">See the menus</a>', "duo-dark flip")}

{duo('<div class="duo-pair">' + reel("cocktail-shake", "Shaken to order") + reel("cocktail-garnish", "The finishing touch") + '</div>', "The drinks",
     "Small-production wines, cocktails from the spice rack",
     [WINE_BLURB[0], "The house cocktails incorporate the same aromatic ingredients used in the kitchen."],
     '<a class="btn btn-dark" href="menu-marylebone.html#wine">The wine list</a><a class="btn" href="menu-townhouse.html#drinks">House cocktails</a>')}

{duo(dimg(IMG['cookbook'], "My Tel Aviv Table by Limor Chen, the cloth-bound hardback").replace('class="duo-media', 'class="duo-media keep'), "The cookbook", "My Tel Aviv Table",
     ["Limor’s debut cookbook is filled with the fragrant, vibrant and health-conscious cooking style that put the Delaminas on the London culinary map, brought to life by her family stories and experiences."],
     '<a class="btn btn-dark" href="cookbook.html">About the cookbook</a>', "duo-olive flip",
     extra='<blockquote class="duo-quote">&ldquo;Limor&rsquo;s beautiful book bursts with exciting combinations and enticing flavours&rdquo;<cite>Claudia Roden</cite></blockquote>')}

{duo(dimg(IMG['art_dining'], "Framed works by Limor along the dining room wall at Delamina Townhouse", wide=True), "Limor&rsquo;s art", "The art on the walls is Limor&rsquo;s too",
     ["Limor brings the same creativity to her art as she does to her cooking. Every piece in our restaurants was made by her for the space it lives in."],
     '<a class="btn btn-dark" href="art.html">See Limor&rsquo;s art</a>', "duo-light")}

{reels([("east-evening", "Dinner at EAST"), ("mary-room", "Evenings in Marylebone"), ("town-evening", "An evening at the Townhouse"), ("img:dessert", "Save room for dessert")], "At the table", "Made to share, every day")}
</main>
"""
story += FOOTER


# ---------------------------------------------------------------- WHAT'S ON (index)
def wo_card(cls, href, img, when, title, text, cta, pos="center", id_=""):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f"""<a class="wcard {cls}"{f' id="{id_}"' if id_ else ''} href="{href}"{ext}>
      <img src="{img}" alt="{_alt(title)} at Delamina" {'fetchpriority="high" data-sizes="(max-width: 760px) 75vw, 100vw"' if "feature" in cls else 'loading="lazy"'} style="object-position:{pos}">
      <div class="wcard-text">
        <span class="wcard-when">{when}</span>
        <h3>{title}</h3>
        <p>{text}</p>
        <span class="go">{cta} <b aria-hidden="true">&rarr;</b></span>
      </div>
    </a>"""


won = head("What's On — Delamina", ("Christmas at Delamina, weekend brunch" if XMAS_ON else "Weekend brunch") + ", Pour & Plate wine dinners, New Year's Eve and pre-theatre at the Townhouse.")
won += header("whats-on")
won += f"""
<main class="rest">
<section class="rest-head">
  <div class="wrap">
    <div><span class="eyebrow">What's on</span><h1>This season at Delamina</h1></div>
    <p>{"The Christmas Feast, brunch" if XMAS_ON else "Brunch"} every weekend, wine dinners and a table before the theatre.</p>
  </div>
</section>
<section class="wo-grid">
  {wo_card('wcard-feature', 'christmas.html', IMG['xmas_table'], '23 November to 24 December &nbsp;·&nbsp; Now booking', 'Christmas at Delamina', 'The Christmas Feast: charcoal-grilled sirloin, salmon and duck for the whole table, from £64 per guest.', 'See the Christmas Feast') if XMAS_ON else ''}
  {wo_card('', 'brunch.html', IMG['brunch_table'], 'Weekends &amp; bank holidays', 'Brunch at Delamina', 'Shakshukas, mazetim and the all-day classics, at EAST and Marylebone.', 'Brunch times &amp; menus')}
  {wo_card('', 'pour-and-plate.html', IMG['wine'], 'Wine dinners', 'Pour &amp; Plate', 'Small producers, their wines and the menu written to match.', 'About the series')}
  {wo_card('', 'new-years-eve.html', IMG['cheers'], '31 December', 'New Year&rsquo;s Eve', 'At Delamina in Marylebone and Delamina Townhouse, with the full à la carte menu.', 'New Year&rsquo;s Eve at Delamina', 'center 60%', 'new-year')}
  {wo_card('', 'menu-townhouse.html#pre-theatre', IMG['town_3'], 'At lunch and before the show', 'Lunch &amp; pre-theatre', 'A starter and a main at lunch or before the curtain, at the Townhouse in Covent Garden.', 'See the menu')}
</section>
{newsband()}
</main>
"""
won += FOOTER


# ---------------------------------------------------------------- CHRISTMAS
XMAS_PRICE = {"mary": "£67", "east": "£64", "town": "£69"}


def xmas_card(key):
    v = VENUES[key]
    return f"""<article class="fcard evc reveal">
      <a class="fcard-img" href="{v["menu"]}#christmas"><img src="{IMG[VIMG[key]]}" alt="{v["name"]}" loading="lazy"></a>
      <span class="eyebrow">{v["area"]}</span>
      <h3>{v["name"]}</h3>
      <p class="evc-price">{XMAS_PRICE[key]}<small>per guest</small></p>
      <p>{v["addr"]}, {v["post"]}</p>
      <div class="btn-row"><a class="btn btn-solid btn-sm" href="{v["menu"]}#christmas">Christmas menu</a><a class="btn btn-sm" href="mailto:{EMAIL[key]}?subject=Christmas%20booking">Email to book</a></div>
    </article>"""


xmas = head("Christmas at Delamina — the Christmas Feast 2026", "The Delamina Christmas Feast: a sharing menu of charcoal-grilled sirloin, salmon and duck, 23 November to 24 December at EAST, Marylebone and the Townhouse. Groups of 8 to exclusive hire.")
xmas += header("whats-on")
xmas += f"""
<main>
{page_hero(kb_img(IMG['xmas_cheers']), "Christmas 2026 &nbsp;·&nbsp; Now booking", "Christmas at Delamina", "The Christmas Feast: abundant dishes, bold flavours and the joy of sharing.",
           bar([("Delamina EAST", "£64 per guest", "menu-east.html#christmas", False), ("Delamina in Marylebone", "£67 per guest", "menu-marylebone.html#christmas", False), ("Delamina Townhouse", "£69 per guest", "menu-townhouse.html#christmas", False), ("Parties &amp; exclusive hire", "Make an enquiry", "private-dining.html#enquire", False)]))}

{intro("The Christmas Feast", "A feast for the middle of the table, for colleagues, friends and family.",
       ["The Feast is built from the dishes people come back for. It opens with the classic Delamina starters, moves on to platters of house-seasoned, charcoal-grilled sirloin, salmon and duck breast with fragrantly spiced vegetables, and finishes with a spread of desserts.",
        "Vegetarian and vegan guests are looked after at every course."],
       "The details",
       [("Dates", "23 November to 24 December"), ("For", "Groups of 8, up to exclusive hire"), ("Price", "£64 to £69 per guest, by restaurant"), ("To book", "Email the restaurant directly")],
       '<a class="btn btn-dark" href="#restaurants">Choose a restaurant</a>')}

<section id="menu" class="menus" style="scroll-margin-top:80px">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">On the Feast menu</span><h2>Four courses, all of it shared</h2></div>
      <p>The Feast is a little different at each restaurant. Choose yours to see its menu.</p>
    </div>
    {menu_picker("christmas")}
  </div>
</section>

<section id="restaurants" class="find" style="scroll-margin-top:80px">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Where to celebrate</span><h2>Choose your Delamina</h2></div>
      <p>The Feast is served at all three. Email the restaurant with your date and numbers and the team will take it from there.</p>
    </div>
    <div class="find-grid">{xmas_card("east")}{xmas_card("mary")}{xmas_card("town")}</div>
  </div>
</section>

{reels([("cheers", "To a good evening"), ("lamb", "Off the charcoal grill"), ("champagne", "A glass to start"), ("mazetim", "The whole table")])}

{duo(dimg(IMG['garden'], "The Garden Room at Delamina EAST", True), "Private rooms &amp; exclusive hire", "Taking a room, or the whole restaurant?",
     ["The Garden Room at EAST, the Family Room in Marylebone, and the Drawing Room and Arts Room at the Townhouse are all available for Christmas parties, with exclusive hire at each restaurant."],
     '<a class="btn btn-solid" href="private-dining.html#enquire">Make an enquiry</a><a class="btn" href="private-dining.html">More information</a>', "duo-dark flip")}
</main>
"""
xmas += FOOTER


# ---------------------------------------------------------------- BRUNCH
def brunch_list(venue, key, limit):
    out = ""
    for it in _MENUS[venue][key][0]["items"][:limit]:
        tg = "".join(f'<abbr class="tg" title="{_TAGNAME[t]}">{t}</abbr>' for t in it.get("tags", []))
        text = it["text"]
        if len(text) > 120:  # the breakfast plates list every mazetim: keep the page readable
            text = text.split(". ")[0].split(" with mazetim")[0] + ", with a table of mazetim, pita and bread"
        out += f'<div class="ml-item"><div class="ml-text"><span class="ml-name">{it["name"]} {tg}</span><span>{text}</span></div><div class="ml-price">{it.get("price", "")}</div></div>'
    return out


brunch = head("Brunch at Delamina — weekend brunch in Shoreditch and Marylebone", "An Eastern Mediterranean brunch feast alongside the all-day Delamina classics. Saturdays, Sundays and bank holidays at Delamina EAST and Delamina in Marylebone.")
brunch += header("whats-on")
brunch += f"""
<main>
{page_hero(bgvideo("hero-brunch"), "Saturdays, Sundays &amp; bank holidays", "Brunch at Delamina", "An Eastern Mediterranean brunch feast, alongside the all-day Delamina classics.",
           bar([("Delamina EAST", "From 11am", BOOK["east"], False), ("Delamina in Marylebone", "From 10.30am", BOOK["mary"], False), ("What we serve", "The brunch menus", "#menus", False)]))}

{intro("Weekend brunch", "Shakshuka in the pan, mazetim across the table, and nowhere you need to be.",
       ["Brunch at Delamina means eggs every way and a spread of mazetim with warm pita. The all-day classics are on too.",
        "It is served at EAST in Shoreditch and at Marylebone, every Saturday and Sunday and on bank holidays."],
       "Booking times",
       [("Delamina EAST", "11am – 3.30pm"), ("Delamina in Marylebone", "10.30am – 3.15pm"), ("Days", "Saturdays, Sundays and bank holidays")],
       f'<a class="btn btn-dark" href="{BOOK["east"]}" target="_blank" rel="noopener">Book EAST</a><a class="btn" href="{BOOK["mary"]}" target="_blank" rel="noopener">Book Marylebone</a>')}

<section id="menus" class="bm">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">On the brunch menu</span><h2>A taste of the weekend</h2></div>
      <p>A few of the brunch specials at each restaurant.</p>
    </div>
    <div class="bm-grid">
      <div class="bm-col reveal">
        <h3>Delamina EAST</h3>
        <p class="bm-when">Saturday, Sunday &amp; bank holidays &nbsp;·&nbsp; 11am – 3.30pm</p>
        <div class="ml">{brunch_list("east", "weekend", 6)}</div>
        <div class="btn-row"><a class="btn btn-solid btn-sm" href="menu-east.html#weekend">Full weekend menu</a><a class="btn btn-sm" href="{BOOK["east"]}" target="_blank" rel="noopener">Book a table</a></div>
        <figure class="bm-pic"><img src="{IMG['east_brunch']}" alt="Shakshuka and mazetim on the brunch table at Delamina EAST" loading="lazy" style="object-position:center 30%"></figure>
      </div>
      <div class="bm-col reveal">
        <h3>Delamina in Marylebone</h3>
        <p class="bm-when">Saturday, Sunday &amp; bank holidays &nbsp;·&nbsp; 10.30am – 3.15pm</p>
        <div class="ml">{brunch_list("marylebone", "brunch", 6)}</div>
        <div class="btn-row"><a class="btn btn-solid btn-sm" href="menu-marylebone.html#brunch">Full brunch menu</a><a class="btn btn-sm" href="{BOOK["mary"]}" target="_blank" rel="noopener">Book a table</a></div>
        <figure class="bm-pic"><img src="{IMG['mary_brunch']}" alt="Shakshuka, mazetim and drinks on a terrace table at Delamina in Marylebone" loading="lazy" style="object-position:center 60%"></figure>
      </div>
    </div>
  </div>
</section>

{reels([("east-brunch", "Shakshuka in the pan"), ("coffee", "Weekend mornings"), ("east-eggs", "Eggs every way"), ("mary-brunch", "On the terrace in Marylebone")], "Weekends at Delamina", "Long, slow and shared")}

{duo(dimg(IMG['mary_busy'], "A full dining room at Delamina in Marylebone", True, pos="center 60%"), "Brunch for a group", "Bringing the whole table?",
     ["Marylebone has two brunch sharing menus."],
     '<a class="btn btn-dark" href="menu-marylebone.html#sharing">Brunch sharing menus</a><a class="btn" href="private-dining.html">Private dining</a>', "flip")}

<section class="find vp-others">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">Where to find it</span><h2>Two places for brunch</h2></div></div>
    <div class="find-grid find-2">
      {"".join(find_card(k, VENUES[k]["area"], VENUES[k]["name"], IMG[VIMG[k]], VENUES[k]["addr"] + ", " + VENUES[k]["post"], "Brunch: " + t, VENUES[k]["phone"], VENUES[k]["slug"]) for k, t in (("east", "Saturday, Sunday &amp; bank holidays, 11am – 3.30pm"), ("mary", "Saturday, Sunday &amp; bank holidays, 10.30am – 3.15pm")))}
    </div>
  </div>
</section>
</main>
"""
brunch += FOOTER


# ---------------------------------------------------------------- POUR & PLATE
pour = head("Pour & Plate — wine dinners at Delamina", "Pour & Plate is Delamina's series of wine dinners: small producers, their wines and the menu written to match. Dates are announced to the mailing list first.")
pour += header("whats-on")
pour += f"""
<main>
{page_hero(kb_img(IMG['wine'], "center 60%"), "Wine dinners", "Pour &amp; Plate", "Small producers, their wines and the menu written to match",
           bar([("Next edition", "Announced to the mailing list first", NEWSLETTER, True), ("Between editions", "The wine lists", "#wine", True)]))}

{intro("The series", "An evening built around the bottles.",
       ["Pour &amp; Plate is our numbered series of wine dinners. Each edition pours small-batch wines from small producers through the evening, alongside five courses from Limor's kitchen, each paired with a wine.",
        "It is Delamina at its most generous: a glass worth raising, a plate worth savouring, and a story you&rsquo;ll carry home."],
       "Good to know",
       [("The series", "Numbered editions through the year"), ("Places", "Limited at every edition"), ("Tickets", "Offered to the mailing list first")],
       f'<a class="btn btn-dark" href="{NEWSLETTER}" target="_blank" rel="noopener">Join the mailing list</a>')}

<section class="steps">
  <div class="wrap steps-grid">
    <div class="step reveal"><b>01</b><h3>The producers</h3><p>Small producers and small-batch wines, chosen for the evening.</p></div>
    <div class="step reveal"><b>02</b><h3>The pour</h3><p>A wine with every course.</p></div>
    <div class="step reveal"><b>03</b><h3>The plate</h3><p>A one-off menu from Limor's kitchen, built around what is in the glass.</p></div>
  </div>
</section>

{duo(dvid("champagne"), "Next edition", "Join the list and be the first to hear",
     [],
     f'<a class="btn btn-solid" href="{NEWSLETTER}" target="_blank" rel="noopener">Join the mailing list</a>', "", "next")}

{duo(dimg(IMG['wine_glass'], "A glass of white wine at the table"), "Between editions", "What we pour every day.",
     [WINE_BLURB[0], "Our wine lists lean towards the Eastern Mediterranean, with plenty by the glass and carafe. The house cocktails use the same herbs and spices as the kitchen."],
     '<a class="btn btn-dark" href="menu-east.html#wine">EAST wine list</a><a class="btn" href="menu-marylebone.html#wine">Marylebone wine list</a><a class="btn" href="menu-townhouse.html#drinks">Townhouse cocktails &amp; wine</a>', "duo-light flip", "wine")}

{reels([("mary-cocktail", "A glass to start"), ("fish", "From the charcoal grill"), ("mazetim", "One long evening"), ("img:dessert", "Save room for dessert")])}
</main>
"""
pour += FOOTER


# ---------------------------------------------------------------- NEW YEAR'S EVE
def nye_card(key):
    v = VENUES[key]
    return f"""<article class="fcard evc reveal">
      <a class="fcard-img" href="{v["slug"]}"><img src="{IMG[VIMG[key]]}" alt="{v["name"]}" loading="lazy"></a>
      <span class="eyebrow">{v["area"]}</span>
      <h3>{v["name"]}</h3>
      <p><b>Booking times on the night:</b> {v["today"][4]}</p>
      <p>{v["addr"]}, {v["post"]}</p>
      <div class="btn-row"><a class="btn btn-solid btn-sm" href="{BOOK[key]}" target="_blank" rel="noopener">Book a table</a><a class="btn btn-sm" href="{v["menu"]}#a-la-carte">À la carte menu</a></div>
    </article>"""


nye = head("New Year's Eve", "New Year's Eve")
nye += header("whats-on")
nye += f"""
<main>
{page_hero(kb_img(IMG['cheers'], "center 60%"), "Thursday 31 December", "New Year’s Eve at Delamina", "At Delamina in Marylebone and Delamina Townhouse, with the full à la carte menu",
           bar([("Delamina in Marylebone", "Book a table", BOOK["mary"], False), ("Delamina Townhouse", "Book a table", BOOK["town"], False), ("On the night", "The à la carte menu", "#menu", True)]))}

{intro("New Year’s Eve", "New Year’s Eve the way you want it, at the time you want it",
       ["Delamina in Marylebone and Delamina Townhouse are open on New Year’s Eve, serving the full à la carte menu. Book the time that suits you, order the dishes you love and share them across the table.",
        "Tables are booked online in the usual way. Bigger groups dine from a set menu: ask the team about group bookings and the private spaces."],
       "The details",
       [("Date", "Thursday 31 December 2026"), ("Menu", "À la carte. Set menus for bigger groups"), ("Where", "Marylebone and Covent Garden"), ("Booking", "Online, at the usual booking times")],
       '<a class="btn btn-dark" href="#restaurants">Choose a restaurant</a>')}

<section id="menu" class="menus" style="scroll-margin-top:80px">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">On the night</span><h2>The full à la carte, at both restaurants</h2></div>
      <p>Each restaurant has its own menu. Choose yours to see what is on.</p>
    </div>
    {menu_picker("a-la-carte", clamp=True, only=("mary", "town"))}
  </div>
</section>

<section id="restaurants" class="find" style="scroll-margin-top:80px">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Where to see the year out</span><h2>Choose your Delamina</h2></div>
      <p>Both are open on New Year’s Eve at their usual Thursday booking times.</p>
    </div>
    <div class="find-grid find-2">{nye_card("mary")}{nye_card("town")}</div>
  </div>
</section>

{reels([("mary-room", "Marylebone, lit up"), ("mary-cocktail", "A glass to start"), ("town-table", "The whole table"), ("town-room", "The Townhouse")])}

{duo(dimg(IMG['drawing'], "The Drawing Room at Delamina Townhouse", True), "Private spaces", "Seeing the year out with a group?",
     ["Both restaurants have private spaces for groups, who dine from a set menu. Ask the team what is free on the night."],
     '<a class="btn btn-solid" href="private-dining.html#enquire">Make an enquiry</a><a class="btn" href="private-dining.html">More information</a>', "duo-dark flip")}
</main>
"""
nye += FOOTER


# ---------------------------------------------------------------- GIFT CARDS
gifts = head("Gift Cards — Delamina", "Delamina e-gift cards for EAST (Shoreditch), Marylebone and the Townhouse (Covent Garden), plus Limor's cookbook My Tel Aviv Table.")
gifts += header("gifts")
gifts += f"""
<main>
<section class="wrap hero" style="padding-bottom:40px">
  <div class="stack">
    <span class="eyebrow">Gift cards</span>
    <h1>Give someone the table</h1>
    <p class="lede" style="max-width:540px">E-gift cards for any Delamina, sent by email instantly or on the day you choose. Pick the restaurant they'd love.</p>
  </div>
  <video class="hero-img" autoplay muted loop playsinline preload="auto" poster="video/reel-gift.jpg" src="video/reel-gift.mp4" aria-label="Glasses raised at Delamina, then dishes from the grill"></video>
</section>
<section class="section-tight">
  <div class="wrap grid-3">
    <a class="card reveal" href="{GIFT['east']}" target="_blank" rel="noopener" style="background:var(--light)"><div class="img"><img src="{IMG['east_hero']}" alt="Delamina EAST" loading="lazy"></div><div class="body"><span class="eyebrow">Shoreditch</span><h3>Delamina EAST</h3><span class="link">Buy a gift card</span></div></a>
    <a class="card reveal" href="{GIFT['mary']}" target="_blank" rel="noopener" style="background:var(--light)"><div class="img"><img src="{IMG['mary_interior']}" alt="Delamina in Marylebone" loading="lazy"></div><div class="body"><span class="eyebrow">Marylebone</span><h3>Delamina in Marylebone</h3><span class="link">Buy a gift card</span></div></a>
    <a class="card reveal" href="{GIFT['town']}" target="_blank" rel="noopener" style="background:var(--light)"><div class="img"><img src="{IMG['town_hero']}" alt="Delamina Townhouse" loading="lazy"></div><div class="body"><span class="eyebrow">Covent Garden</span><h3>Delamina Townhouse</h3><span class="link">Buy a gift card</span></div></a>
  </div>
</section>
<section id="book" class="section bg-dark">
  <div class="wrap split">
    <img src="{IMG['cookbook']}" alt="My Tel Aviv Table by Limor Chen" loading="lazy">
    <div class="stack">
      <span class="eyebrow">The cookbook</span>
      <h2>My Tel Aviv Table</h2>
      <p class="lede" style="font-size:17px;max-width:520px">Limor's debut cookbook. Signed copies are available at all three Delaminas, and it is sold online at Waterstones, Barnes &amp; Noble and Amazon.</p>
      <div class="btn-row"><a class="btn btn-light" href="cookbook.html">About the cookbook</a></div>
    </div>
  </div>
</section>
</main>
"""
gifts += FOOTER


# ---------------------------------------------------------------- COOKBOOK
cookbook = head("My Tel Aviv Table", "cookbook")
cookbook += header("story")
cookbook += f"""
<main>
{page_hero(kb_img(IMG['book_salads'], "center 62%"), "The cookbook", "My Tel Aviv Table", "The debut cookbook from Limor Chen, our co-founder and Executive Chef", low=True)}

{intro("By Limor Chen", "If you love the dishes at the Delaminas, you’ll love this book",
       ["Filled with the fragrant, vibrant and health-conscious cooking style that put the Delaminas on the London culinary map, this cookbook will take you on a journey through the cultural melting pot of cuisines that make up Tel Aviv.",
        "My Tel Aviv Table has recipes for all tastes, occasions and cooking abilities, brought to life by Limor’s family stories and experiences."],
       "Where to buy",
       [("In the restaurants", "Copies signed by Limor"), ("UK", '<a href="https://www.waterstones.com/book/my-tel-aviv-table/limor-chen/9781848994171" target="_blank" rel="noopener">Waterstones</a>, <a href="https://www.amazon.co.uk/My-Tel-Aviv-Table-sun-soaked/dp/1848994176" target="_blank" rel="noopener">Amazon</a>'), ("US", '<a href="https://www.barnesandnoble.com/w/my-tel-aviv-table-limor-chen/1143276315?ean=9781848994171" target="_blank" rel="noopener">Barnes &amp; Noble</a>, <a href="https://www.amazon.com/dp/1848994176" target="_blank" rel="noopener">Amazon</a>'), ("Format", "Cloth-bound hardback")],
       '<a class="btn btn-dark" href="https://www.waterstones.com/book/my-tel-aviv-table/limor-chen/9781848994171" target="_blank" rel="noopener">Buy in the UK</a><a class="btn" href="https://www.barnesandnoble.com/w/my-tel-aviv-table-limor-chen/1143276315?ean=9781848994171" target="_blank" rel="noopener">Buy in the US</a>')}

{duo(dimg(IMG['cookbook'], "My Tel Aviv Table by Limor Chen, the cloth-bound hardback").replace('class="duo-media', 'class="duo-media keep'), "Publishers Weekly Top 10 Food &amp; Cookery Pick for 2023", "Inside the book", [], "", "duo-olive",
     extra='''<ul class="book-list">
       <li>Discover multiple ways to use herbs and spices like za’atar and sumac</li>
       <li>Learn the secrets to Limor’s signature shakshuka, alongside her many other brunch dishes and dips</li>
       <li>Try from a large selection of salads and vegetarian dishes</li>
       <li>Pescatarians and meat lovers alike will be spoilt for choice, from traditional passed-down family recipes to dinner party showstoppers</li>
       <li>Treat yourself to desserts that have Limor’s unique light touch, or a selection of healthy and tasty shakes</li>
     </ul>
     <blockquote class="duo-quote">&ldquo;Limor&rsquo;s beautiful book bursts with exciting combinations and enticing flavours&rdquo;<cite>Claudia Roden</cite></blockquote>''')}

<section class="book-gal">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">From the book</span><h2>A few of the recipes</h2></div></div>
    <div class="book-grid">
      <figure class="reveal"><img src="{IMG['book_couscous']}" alt="Pink couscous with chickpeas, beetroot and herbs, from My Tel Aviv Table" loading="lazy" data-sizes="(max-width: 760px) 46vw, 23vw"></figure>
      <figure class="reveal"><img src="{IMG['book_chicken']}" alt="Roast chicken with tomatoes and onions, from My Tel Aviv Table" loading="lazy" data-sizes="(max-width: 760px) 46vw, 23vw"></figure>
      <figure class="reveal"><img src="{IMG['book_lettuce']}" alt="Lettuce cups filled with salad, with pomegranate seeds on the side, from My Tel Aviv Table" loading="lazy" data-sizes="(max-width: 760px) 46vw, 23vw"></figure>
      <figure class="reveal"><img src="{IMG['book_shakshuka']}" alt="Shakshuka in the pan with grilled flatbread, at the photo shoot for My Tel Aviv Table" loading="lazy" data-sizes="(max-width: 760px) 46vw, 23vw"></figure>
    </div>
  </div>
</section>

{duo('<div class="duo-pair">' + reel("img:book_shoot", "At the photo shoot") + reel("img:book_signing", "Signing copies") + '</div>', "A gift, or one for the kitchen shelf", "A cloth-bound hardback, signed at the restaurants",
     ["Presented as a gorgeous cloth-bound hardback, it is the perfect cookbook for food inspiration, a gift, or a beautiful coffee table companion.",
      "My Tel Aviv Table is available to buy online from Waterstones, Barnes &amp; Noble and Amazon. Copies signed by Limor are available to buy at our restaurants."],
     '<a class="btn btn-solid" href="restaurants.html">Find a restaurant</a><a class="btn" href="our-story.html">Read our story</a>', "flip")}
</main>
"""
cookbook += FOOTER

# ---------------------------------------------------------------- PRIVACY (stub)
privacy = head("Privacy Policy — Delamina", "Delamina Kitchen privacy policy.")
privacy += header("")
privacy += """
<main><section class="section"><div class="wrap" style="max-width:820px;display:flex;flex-direction:column;gap:20px">
<span class="eyebrow">Privacy</span><h1>Privacy policy</h1>
<p class="lede">Copy the current policy from <a href="https://www.delaminakitchen.co.uk/privacy-policy/" style="text-decoration:underline">delaminakitchen.co.uk/privacy-policy</a> into this page before launch.</p>
</div></section></main>
"""
privacy += FOOTER

# ---------------------------------------------------------------- MENU PAGES
# Menu content lives in data/menus.json (taken from the restaurants' current menus).
import json
MENUS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "menus.json"), encoding="utf-8"))


def tags_html(tags):
    return "".join(f'<abbr class="tg" title="{TAGNAME[t]}">{t}</abbr>' for t in tags)


TAGNAME = {"VG": "Vegan and dairy free", "V": "Vegetarian", "GF": "Gluten free", "DF": "Dairy free"}


def r_list(secs):
    out = ""
    for sec in secs:
        sub = f'<span>{sec["sub"]}</span>' if sec.get("sub") else ""
        rows = ""
        for it in sec["items"]:
            name = f'<b class="ml-name">{it["name"]}</b>' if it.get("name") else ""
            extra = f'<small>{it["extra"]}</small>' if it.get("extra") else ""
            tg = tags_html(it.get("tags", []))
            rows += f'<div class="ml-item"><div class="ml-text">{name}<span>{it["text"]} {tg}</span>{extra}</div><div class="ml-price">{it.get("price", "")}</div></div>'
        out += f'<section class="ml-sec"><h3>{sec["title"]}{sub}</h3>{rows}</section>'
    return f'<div class="ml">{out}</div>'


def r_set_one(m):
    body = ""
    for b in m["blocks"]:
        k = b["k"]
        if k == "head":
            body += f'<h4>{b["text"]}</h4>'
        elif k == "sep":
            body += '<hr>'
        elif k == "or":
            body += f'<p class="setm-or">{"and" if b["text"] == "&" else b["text"]}</p>'
        elif k == "label":
            body += f'<p class="setm-label">{b["text"]}</p>'
        else:
            extra = f' <small>({b["extra"]})</small>' if b.get("extra") else ""
            body += f'<p class="setm-item">{b["text"]} {tags_html(b.get("tags", []))}{extra}</p>'
    notes = "".join(f'<p class="setm-note">{n}</p>' for n in m.get("notes", []))
    return body + notes


def r_sets(menus):
    if len(menus) == 1:
        m = menus[0]
        sub = f'<p class="setm-sub">{m["sub"]}</p>' if m.get("sub") else ""
        price = f'<p class="setm-price">{m["price"]}</p>' if m.get("price") else ""
        return f'<article class="setm"><h3>{m["title"]}</h3>{price}{sub}{r_set_one(m)}</article>'
    out = ""
    for i, m in enumerate(menus):
        out += f'<details class="setm setm-acc"{" open" if i == 0 else ""}><summary><span>{m["title"]}</span><b>{m.get("price", "")}</b></summary><div class="setm-body">{r_set_one(m)}</div></details>'
    return out


def r_wine(cats, note=""):
    out = ""
    for c in cats:
        rows = ""
        for st in c["styles"]:
            if st["title"]:
                rows += f'<h4>{st["title"]}</h4>'
            for w in st["wines"]:
                rows += f'<div class="wl-row"><div class="wl-name"><span>{w["name"]}</span><small>{w["note"]}</small></div><div class="wl-p">{w["g"]}</div><div class="wl-p">{w["c"]}</div><div class="wl-p">{w["b"]}</div></div>'
        out += f'<section class="wl-sec"><div class="wl-head"><h3>{c["title"]}</h3><span>Glass</span><span>Carafe</span><span>Bottle</span></div>{rows}</section>'
    n = f'<p class="mp-note">{note}</p>' if note else ""
    return f'<div class="wl">{out}{n}<p class="mp-note">V vegetarian · VG vegan · O organic · S sustainable · CS certified sustainable</p></div>'


FOOD_NOTE = '<p class="mp-note">VG vegan and dairy free · V vegetarian · GF gluten free · DF dairy free</p><p class="mp-note">Our food is prepared in a kitchen where there are nuts and other allergens. Please let your server know if you have a food allergy or intolerance. A discretionary service charge of 13.5% is added to your bill and is fully shared between the team.</p>'


def menu_page(key, slug, name, area, tabs, extra_note=""):
    """tabs: list of (id, label, intro, html)"""
    sw = ""
    for k, pg, label in (("east", "menu-east.html", "EAST · Shoreditch"), ("mary", "menu-marylebone.html", "Marylebone"), ("town", "menu-townhouse.html", "Townhouse · Covent Garden")):
        cur = ' aria-current="page"' if k == key else ""
        sw += f'<a class="tab" href="{pg}"{cur}>{label}</a>'
    tb = "".join(f'<a class="mtab" href="#{tid}" data-menu-tab="{tid}" data-hash="1"{" aria-current=\"true\"" if i == 0 else ""}>{label}</a>' for i, (tid, label, intro, html) in enumerate(tabs))
    panes = ""
    for i, (tid, label, intro, html) in enumerate(tabs):
        it = f'<p class="mp-intro">{intro}</p>' if intro else ""
        panes += f'<div class="mp-pane" id="{tid}" data-menu-pane="{tid}"{" hidden" if i else ""}><h2>{label}</h2>{it}{html}</div>'
    h = head(f"Menus — {name}", f"The current menus at {name}, {area}: à la carte, sharing menus{', Christmas' if XMAS_ON else ''} and the wine list, with prices.")
    h += header("menus", BOOK[key])
    h += f"""
<main class="mp">
<section class="mp-head">
  <div class="wrap">
    <span class="eyebrow">Menus · {area}</span>
    <h1>{name}</h1>
    <div class="mp-switch"><span class="lbl">Menus for</span>{sw}</div>
  </div>
</section>
<div class="mp-tabs"><div class="wrap"><div class="mtabs">{tb}</div><a class="btn btn-solid btn-sm" href="{BOOK[key]}" target="_blank" rel="noopener">Book a table</a></div></div>
<section class="wrap mp-body">
  {panes}
  <div class="mp-foot">{FOOD_NOTE}{extra_note}<p class="mp-note">Menus change with the seasons, so dishes and prices may differ slightly on the day.</p></div>
</section>
</main>
"""
    return h + FOOTER


M = MENUS["marylebone"]
menu_marylebone = menu_page("mary", "marylebone", "Delamina in Marylebone", "Marylebone", [
    ("a-la-carte", "À la carte", "", r_list(M["alc"])),
    ("brunch", "Brunch", M.get("brunch_sub", ""), r_list(M["brunch"])),
    ("sharing", "Sharing menus", "For the whole table. Prices are per guest.", r_sets(M["sharing"])),
    *([("christmas", "Christmas", "", r_sets(M["xmas"]))] if XMAS_ON else []),
    ("wine", "Wine", WINE_INTRO, r_wine(M["wine"])),
], '<p class="mp-note">We do not accept cash payment.</p>')

M = MENUS["east"]
menu_east = menu_page("east", "east", "Delamina EAST", "Shoreditch", [
    ("a-la-carte", "À la carte", "", r_list(M["alc"])),
    ("weekend", "Weekend brunch", "Saturdays and Sundays, served alongside the à la carte.", r_list(M["weekend"])),
    ("sharing", "Sharing menus", "For the whole table. Prices are per guest.", r_sets(M["sharing"])),
    *([("christmas", "Christmas", "", r_sets(M["xmas"]))] if XMAS_ON else []),
    ("wine", "Wine", WINE_INTRO, r_wine(M["wine"])),
], '<p class="mp-note">We do not accept cash payment.</p>')

M = MENUS["townhouse"]
menu_townhouse = menu_page("town", "townhouse", "Delamina Townhouse", "Covent Garden", [
    ("a-la-carte", "À la carte", "", r_list(M["alc"])),
    ("pre-theatre", "Lunch &amp; pre-theatre", "", r_sets(M["pretheatre"])),
    ("sharing", "Sharing menu", "For the whole table.", r_sets(M["sharing"])),
    *([("christmas", "Christmas", "", r_sets(M["xmas"]))] if XMAS_ON else []),
    ("drinks", "Cocktails &amp; wine", "", r_list(M["cocktails"]) + '<p class="mp-note">Classic cocktails and a large selection of spirits (25/50ml) are also available.</p>' + f'<p class="mp-intro mp-wine-intro">{WINE_INTRO}</p>' + r_wine(M["wine"], "Glass 125ml, carafe 375ml. Dessert wines by the 75ml glass.")),
])


def hub_col(img, area, name, page, links, book):
    lk = "".join(f'<a class="menu-row" href="{page}#{h}"><span>{l}</span><b aria-hidden="true">&rarr;</b></a>' for l, h in links)
    return f"""<article class="fcard reveal">
      <a class="fcard-img" href="{page}"><img src="{img}" alt="{name}" loading="lazy"></a>
      <span class="eyebrow">{area}</span>
      <h3>{name}</h3>
      <div class="menu-rows">{lk}</div>
    </article>"""


menus_hub = head("Menus — Delamina", "The current menus at Delamina EAST, Delamina in Marylebone and Delamina Townhouse: à la carte, brunch, pre-theatre, sharing menus, Christmas and wine.")
menus_hub += header("menus")
menus_hub += f"""
<main>
<section class="mp-head">
  <div class="wrap">
    <span class="eyebrow">Menus</span>
    <h1>Choose your Delamina</h1>
    <p class="lede" style="max-width:620px;margin-top:18px">Three sister restaurants and one style of cooking. Each has its own menu.</p>
  </div>
</section>
<section class="find">
  <div class="wrap find-grid">
    {hub_col(IMG['east_dish'], 'Shoreditch', 'Delamina EAST', 'menu-east.html', [("À la carte", "a-la-carte"), ("Weekend brunch", "weekend"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")], BOOK['east'])}
    {hub_col(IMG['mary_prawns'], 'Marylebone', 'Delamina in Marylebone', 'menu-marylebone.html', [("À la carte", "a-la-carte"), ("Brunch", "brunch"), ("Sharing menus", "sharing"), *XM, ("Wine", "wine")], BOOK['mary'])}
    {hub_col(IMG['burrata'], 'Covent Garden', 'Delamina Townhouse', 'menu-townhouse.html', [("À la carte", "a-la-carte"), ("Lunch &amp; pre-theatre", "pre-theatre"), ("Sharing menu", "sharing"), *XM, ("Cocktails &amp; wine", "drinks")], BOOK['town'])}
  </div>
</section>
</main>
"""
menus_hub += FOOTER

# ---------------------------------------------------------------- SEARCH + AI SEARCH
# SITE_URL is the address the site will live at. While LIVE is False (the GitHub preview) every page is
# marked noindex so the preview never competes with the current site in Google. At launch: set LIVE = True
# and BASE_PATH = "/", rebuild, and the canonical links, sitemap and robots file all switch over.
SITE_URL = "https://www.delaminakitchen.co.uk"
LIVE = False
BASE_PATH = "/delamina/"   # "/" once it is on its own domain

import html as _html
import re as _re


def _plain(s):
    return _html.unescape(_re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ").strip()


def _abs(path):
    return SITE_URL + "/" + ("" if path == "index.html" else path)


# Search titles and descriptions (titles under ~60 characters, descriptions under ~160)
META = {
    "index.html": ("Delamina | Eastern Mediterranean restaurants in London", "Eastern Mediterranean home cooking from Limor and Amir at three London restaurants: EAST in Shoreditch, Marylebone and the Townhouse in Covent Garden."),
    "marylebone.html": ("Delamina in Marylebone | Eastern Mediterranean restaurant, W1", "Eastern Mediterranean brunch, lunch and dinner on Marylebone Lane, two minutes' walk from Bond Street. Book a table, see the menus or plan a private event."),
    "east.html": ("Delamina EAST | Eastern Mediterranean restaurant, Shoreditch", "Delamina EAST on Commercial Street, Shoreditch: Eastern Mediterranean sharing plates, weekend brunch and three private dining rooms near Spitalfields."),
    "townhouse.html": ("Delamina Townhouse | Restaurant in Covent Garden, WC2", "A listed Georgian townhouse moments from Covent Garden Piazza. Eastern Mediterranean cooking for lunch, dinner and pre-theatre, with elegant private dining spaces."),
    "restaurants.html": ("Our restaurants | Delamina EAST, Marylebone and Townhouse", "Delamina's three London restaurants: EAST in Shoreditch, Marylebone and the Townhouse in Covent Garden. Addresses, booking times and links to each."),
    "menus.html": ("Menus | Eastern Mediterranean food in London | Delamina", "The current menus at Delamina EAST, Marylebone and Townhouse, with prices: à la carte, brunch, pre-theatre, sharing menus" + (", Christmas" if XMAS_ON else "") + " and wine."),
    "menu-marylebone.html": ("Delamina in Marylebone menu | À la carte, brunch, wine", "The Delamina in Marylebone menus with prices: à la carte, weekend brunch, sharing menus for groups" + (", the Christmas Feast" if XMAS_ON else "") + " and the wine list."),
    "menu-east.html": ("Delamina EAST menu | Shoreditch | À la carte, brunch, wine", "The Delamina EAST menus with prices: à la carte, weekend brunch specials, sharing menus for groups" + (", the Christmas Feast" if XMAS_ON else "") + " and the wine list."),
    "menu-townhouse.html": ("Delamina Townhouse menu | Covent Garden | Pre-theatre", "The Delamina Townhouse menus with prices: à la carte, the £27.5 pre-theatre menu, sharing menus" + (", the Christmas Feast" if XMAS_ON else "") + ", cocktails and wine."),
    "private-dining.html": ("Private dining in London | Delamina | Rooms for 8 to 120", "Private dining rooms and exclusive hire in Shoreditch, Marylebone and Covent Garden. Rooms for 8 to 120 guests with Eastern Mediterranean sharing menus."),
    "whats-on.html": (("What's on at Delamina | Christmas, brunch, wine dinners", "What's on at Delamina: the Christmas Feast, weekend brunch, Pour & Plate wine dinners, New Year's Eve and pre-theatre dining in Covent Garden.") if XMAS_ON else
                      ("What's on at Delamina | Brunch, wine dinners, pre-theatre", "What's on at Delamina: weekend brunch, Pour & Plate wine dinners, New Year's Eve and pre-theatre dining in Covent Garden.")),
    "christmas.html": ("Christmas at Delamina | Christmas party menu, London 2026", "The Delamina Christmas Feast: a sharing menu of charcoal-grilled sirloin, salmon and duck from £64 per guest. 23 November to 24 December, groups of 8 and up."),
    "new-years-eve.html": ("New Year's Eve at Delamina | London restaurants open NYE 2026", "Delamina in Marylebone and Delamina Townhouse are open on New Year's Eve, Thursday 31 December 2026, with the full à la carte menu."),
    "brunch.html": ("Brunch at Delamina | Weekend brunch, Shoreditch & Marylebone", "Eastern Mediterranean weekend brunch at Delamina EAST and Delamina in Marylebone: shakshuka, mazetim and the classics. Saturdays, Sundays and bank holidays."),
    "pour-and-plate.html": ("Pour & Plate | Wine dinners at Delamina, London", "Pour & Plate is Delamina's series of wine dinners: small producers, their wines and the menu written to match. Dates go to the mailing list first."),
    "our-story.html": ("Our story | Limor & Amir | Delamina", "Delamina is run by wife and husband Limor and Amir. It began as a residency at Shoreditch House and is now three London restaurants and a cookbook."),
    "art.html": ("Limor Chen's art | Food and art, side by side | Delamina", "Limor Chen, co-founder and Executive Chef of Delamina, is also an established artist. Every artwork in the three restaurants was made by her for the space it lives in."),
    "join-us.html": ("Join us | Restaurant jobs in London | Delamina", "Front of house and kitchen vacancies at Delamina in Shoreditch, Marylebone and Covent Garden. Email your CV to team@delaminakitchen.co.uk."),
    "cookbook.html": ("My Tel Aviv Table | Cookbook by Limor Chen | Delamina", "My Tel Aviv Table is the debut cookbook from Limor Chen, co-founder and Executive Chef of Delamina. Signed copies at the restaurants, and on sale online."),
    "gift-cards.html": ("Gift cards & My Tel Aviv Table cookbook | Delamina", "Delamina e-gift cards for EAST, Marylebone and the Townhouse, plus Limor Chen's cookbook My Tel Aviv Table."),
    "faq.html": ("FAQs | Booking, menus, brunch and private dining | Delamina", "Answers to common questions about Delamina's three London restaurants: opening times, booking, dietary options, brunch" + (", private dining and Christmas" if XMAS_ON else " and private dining") + "."),
    "privacy.html": ("Privacy policy | Delamina", "Delamina Kitchen privacy policy."),
}
OG_IMG = {
    "index.html": "spread", "marylebone.html": "mary_exterior", "east.html": "east_hero", "townhouse.html": "drawing", "restaurants.html": "mary_exterior",
    "menus.html": "dips", "menu-marylebone.html": "mary_prawns", "menu-east.html": "east_dish", "menu-townhouse.html": "spread", "private-dining.html": "garden",
    "whats-on.html": "xmas_table" if XMAS_ON else "wine", "christmas.html": "xmas_table", "new-years-eve.html": "cheers", "brunch.html": "brunch_table", "pour-and-plate.html": "wine", "our-story.html": "founders",
    "gift-cards.html": "cauliflower", "cookbook.html": "cookbook", "art.html": "art_dining", "join-us.html": "family_tiberias", "faq.html": "spread", "privacy.html": "spread",
}
CRUMB_PARENT = {
    "marylebone.html": ("Restaurants", "restaurants.html"), "east.html": ("Restaurants", "restaurants.html"), "townhouse.html": ("Restaurants", "restaurants.html"),
    "menu-marylebone.html": ("Menus", "menus.html"), "menu-east.html": ("Menus", "menus.html"), "menu-townhouse.html": ("Menus", "menus.html"),
    "christmas.html": ("What's on", "whats-on.html"), "new-years-eve.html": ("What's on", "whats-on.html"), "brunch.html": ("What's on", "whats-on.html"), "pour-and-plate.html": ("What's on", "whats-on.html"),
    "art.html": ("Our story", "our-story.html"), "join-us.html": ("Our story", "our-story.html"), "cookbook.html": ("Our story", "our-story.html"),
}
NOINDEX = {"privacy.html", "404.html"} | (set() if XMAS_ON else {"christmas.html"})   # privacy is still a placeholder; Christmas is out of season

# Opening hours for search engines: first booking time to two hours after the last booking (the stated rule)
_WK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
HOURS_LD = {
    "mary": [(_WK, "12:00", "23:30"), (["Saturday"], "10:30", "23:30"), (["Sunday"], "10:30", "23:00")],
    "east": [(_WK, "12:00", "23:30"), (["Saturday"], "11:00", "23:30"), (["Sunday"], "11:00", "22:30")],
    "town": [(_WK + ["Saturday"], "12:00", "23:30"), (["Sunday"], "12:00", "18:00")],
}
LIMOR_LD = {
    "@type": "Person", "@id": SITE_URL + "/our-story.html#limor-chen", "name": "Limor Chen", "jobTitle": "Co-founder and Executive Chef",
    "worksFor": {"@id": SITE_URL + "/#org"}, "url": SITE_URL + "/our-story.html", "sameAs": ["https://www.limorchenart.com/"],
    "description": "Co-founder and Executive Chef of Delamina, author of the cookbook My Tel Aviv Table, and an established artist who made every artwork in the three restaurants. Self-taught as a cook, she is the driving force behind the menus.",
}
ORG_LD = {
    "@type": "Organization", "@id": SITE_URL + "/#org", "name": "Delamina", "alternateName": "Delamina Kitchen", "url": SITE_URL + "/",
    "logo": SITE_URL + "/images/delamina-logo.svg", "sameAs": [INSTAGRAM],
    "description": "Family-run group of three Eastern Mediterranean restaurants in London (Shoreditch, Marylebone and Covent Garden), founded by wife and husband Limor and Amir.",
    "founder": [{"@id": SITE_URL + "/our-story.html#limor-chen", "@type": "Person", "name": "Limor Chen"}, {"@type": "Person", "name": "Amir"}],
    "foundingLocation": {"@type": "Place", "name": "London, United Kingdom"},
    "areaServed": {"@type": "City", "name": "London"},
    "subOrganization": [{"@id": SITE_URL + "/" + p + "#restaurant"} for p in ("east.html", "marylebone.html", "townhouse.html")],
}
_FEATURES = {
    "mary": ["Weekend brunch", "Private dining room", "Exclusive hire", "Vegetarian options", "Vegan options", "Gluten-free options"],
    "east": ["Weekend brunch", "Private dining rooms", "Exclusive hire", "Vegetarian options", "Vegan options", "Gluten-free options"],
    "town": ["Pre-theatre menu", "Private dining rooms", "Cocktail bar", "Vegetarian options", "Vegan options", "Gluten-free options"],
}
_AREA = {"mary": "Marylebone", "east": "Shoreditch", "town": "Covent Garden"}


def restaurant_ld(key):
    v = VENUES[key]
    return {
        "@type": "Restaurant", "@id": _abs(v["slug"]) + "#restaurant", "name": v["name"], "alternateName": v["name"].replace(" in ", " "), "url": _abs(v["slug"]),
        "image": [SITE_URL + "/" + IMG[VIMG[key]]], "telephone": v["phone"][1], "email": EMAIL[key],
        "servesCuisine": ["Eastern Mediterranean", "Middle Eastern", "Mediterranean"], "priceRange": "££",
        "address": {"@type": "PostalAddress", "streetAddress": v["addr"].replace("–", "-"), "addressLocality": "London", "postalCode": v["post"].replace("London ", ""), "addressCountry": "GB"},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=" + v["mapq"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c} for d, o, c in HOURS_LD[key]],
        "acceptsReservations": BOOK[key], "menu": _abs(v["menu"]), "hasMenu": _abs(v["menu"]) + "#menu",
        "parentOrganization": {"@id": SITE_URL + "/#org"}, "sameAs": [INSTAGRAM], "currenciesAccepted": "GBP",
        "containedInPlace": {"@type": "Place", "name": _AREA[key] + ", London"},
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": f, "value": True} for f in _FEATURES[key]],
        "potentialAction": {"@type": "ReserveAction", "name": "Book a table",
                            "target": {"@type": "EntryPoint", "urlTemplate": BOOK[key], "inLanguage": "en-GB",
                                       "actionPlatform": ["https://schema.org/DesktopWebPlatform", "https://schema.org/MobileWebPlatform"]},
                            "result": {"@type": "FoodEstablishmentReservation", "name": "Table reservation at " + v["name"]}},
        "description": _plain(v["desc"]) if v.get("desc") else _plain(v["tag"]),
    }


_DIET = {"V": "https://schema.org/VegetarianDiet", "VG": "https://schema.org/VeganDiet", "GF": "https://schema.org/GlutenFreeDiet"}


def _item_ld(it):
    name = _plain(it.get("name") or it["text"])
    item = {"@type": "MenuItem", "name": name}
    if it.get("name") and it.get("text"):
        item["description"] = _plain(it["text"])
    price = str(it.get("price", "")).strip()
    if _re.fullmatch(r"\d+(\.\d+)?", price):
        item["offers"] = {"@type": "Offer", "price": price, "priceCurrency": "GBP"}
    diets = [_DIET[t] for t in it.get("tags", []) if t in _DIET]
    if diets:
        item["suitableForDiet"] = diets
    return item


def _list_menu_ld(v, sections, label, frag):
    secs = [{"@type": "MenuSection", "name": _plain(sec["title"]), "hasMenuItem": [_item_ld(it) for it in sec.get("items", [])]} for sec in sections]
    return {"@type": "Menu", "@id": _abs(v["menu"]) + "#" + frag, "name": f'{v["name"]} {label}', "url": _abs(v["menu"]) + "#" + frag, "inLanguage": "en-GB", "hasMenuSection": secs}


def _set_menu_ld(v, sets, label, frag):
    secs = []
    for st in sets:
        sec = {"@type": "MenuSection", "name": _plain(st["title"]),
               "hasMenuItem": [{"@type": "MenuItem", "name": _plain(b["text"])} for b in st.get("blocks", []) if b.get("k") == "item" and b.get("text")]}
        price = _re.search(r"\d+(\.\d+)?", str(st.get("price", "")))
        if price:
            sec["offers"] = {"@type": "Offer", "price": price.group(0), "priceCurrency": "GBP", "description": "Price per guest"}
        secs.append(sec)
    return {"@type": "Menu", "@id": _abs(v["menu"]) + "#" + frag, "name": f'{v["name"]} {label}', "url": _abs(v["menu"]) + "#" + frag, "inLanguage": "en-GB", "hasMenuSection": secs}


def menu_ld(key):
    """All of one restaurant's menus (except the wine list) for search engines and AI assistants."""
    v = VENUES[key]
    M = MENUS[v["data"]]
    out = [_list_menu_ld(v, M["alc"], "à la carte menu", "menu")]
    if "brunch" in M:
        out.append(_list_menu_ld(v, M["brunch"], "brunch menu", "brunch"))
    if "weekend" in M:
        out.append(_list_menu_ld(v, M["weekend"], "weekend brunch menu", "weekend"))
    if "pretheatre" in M:
        out.append(_set_menu_ld(v, M["pretheatre"], "pre-theatre menu", "pre-theatre"))
    out.append(_set_menu_ld(v, M["sharing"], "sharing menus", "sharing"))
    if XMAS_ON:
        out.append(_set_menu_ld(v, M["xmas"], "Christmas Feast menu", "christmas"))
    return out


BOOK_LD = {
    "@type": "Book", "@id": SITE_URL + "/cookbook.html#book", "name": "My Tel Aviv Table", "url": SITE_URL + "/cookbook.html",
    "author": {"@id": SITE_URL + "/our-story.html#limor-chen", "@type": "Person", "name": "Limor Chen"},
    "isbn": "9781848994171", "bookFormat": "https://schema.org/Hardcover", "inLanguage": "en", "genre": "Cookbook",
    "about": ["Eastern Mediterranean cooking", "Tel Aviv food", "Delamina restaurants"],
    "award": "Publishers Weekly Top 10 Food & Cookery Pick for 2023",
    "description": "The debut cookbook from Limor Chen, co-founder and Executive Chef of Delamina, with recipes for all tastes, occasions and cooking abilities, brought to life by her family stories.",
    "image": SITE_URL + "/images/cookbook.jpg",
    "review": {"@type": "Review", "author": {"@type": "Person", "name": "Claudia Roden"}, "reviewBody": "Limor’s beautiful book bursts with exciting combinations and enticing flavours"},
    "offers": [{"@type": "Offer", "url": u, "availability": "https://schema.org/InStock", "seller": {"@type": "Organization", "name": n}} for n, u in (
        ("Waterstones", "https://www.waterstones.com/book/my-tel-aviv-table/limor-chen/9781848994171"),
        ("Barnes & Noble", "https://www.barnesandnoble.com/w/my-tel-aviv-table-limor-chen/1143276315?ean=9781848994171"),
        ("Amazon", "https://www.amazon.co.uk/My-Tel-Aviv-Table-sun-soaked/dp/1848994176"))],
}


# ---- FAQs. Every answer here is taken from the menus, the booking pages or the current Delamina site.
_ML = '<a href="menus.html">menus</a>'
FAQS = {
    "mary": [
        ("Where is Delamina in Marylebone?", "Delamina in Marylebone is at 56–58 Marylebone Lane, London W1U 2NX, a step off Marylebone High Street. The nearest station is Bond Street (Elizabeth, Central and Jubilee lines), just two minutes' walk away. Baker Street is about ten minutes' walk."),
        ("Is there outdoor seating at Delamina in Marylebone?", "Yes. We have an extensive outdoor seating area."),
        ("Are dogs allowed at Delamina in Marylebone?", "Not inside the restaurant, but dogs are welcome in our outdoor seating area, and we will make sure they get a bowl of water."),
        ("Does Delamina in Marylebone accept cash?", "No. Delamina in Marylebone is card only."),
        ("Is Delamina in Marylebone child friendly?", "Our restaurants are busy and space is tight, so we don't recommend coming with young children in the evening or at our busiest times. If you plan to bring a pram, please let us know in advance so we can make sure there is space for it."),
        ("Is Delamina in Marylebone near Oxford Street?", "Yes. Marylebone Lane runs north from Oxford Street, so the restaurant is two minutes' walk from Bond Street station, and close to Selfridges and Wigmore Hall."),
        ("What are the opening times at Delamina in Marylebone?", "Booking times are Monday to Friday 12–3.30pm and 5–9.30pm, Saturday 10.30am–3.15pm and 5–9.30pm, and Sunday 10.30am–3.15pm and 5–9pm. The restaurant stays open for two hours after the last booking."),
        ("Does Delamina in Marylebone serve brunch?", 'Yes. <a href="brunch.html">Brunch</a> is served on Saturdays, Sundays and bank holidays from 10.30am to 3.15pm, with shakshuka, mazetim and the all-day Delamina classics.'),
        ("How do I book a table at Delamina in Marylebone?", f'Book online through the <a href="{BOOK["mary"]}" target="_blank" rel="noopener">Marylebone booking page</a>, or call 020 3026 6810.'),
        ("Does Delamina in Marylebone have private dining?", 'Yes. The Family Room downstairs seats 25 to 30, and both floors can be hired exclusively for up to 75 seated or 120 standing. See <a href="private-dining.html#marylebone">private dining in Marylebone</a>.'),
        ("Are there vegetarian, vegan and gluten-free dishes?", f"Yes. A large part of the menu is vegetarian, and vegan, gluten-free and dairy-free dishes are marked on the {_ML}. Tell your server about any allergy or intolerance."),
    ],
    "east": [
        ("Where is Delamina EAST?", "Delamina EAST is at 151–153 Commercial Street, London E1 6BJ, between Spitalfields Market and Shoreditch High Street. Shoreditch High Street station (Overground) is a minute's walk, just opposite, and Liverpool Street station is about five minutes' walk."),
        ("Is Delamina EAST near Spitalfields Market?", "Yes. Old Spitalfields Market is a couple of minutes' walk along Commercial Street, with Brick Lane and Liverpool Street station close by."),
        ("What are the opening times at Delamina EAST?", "Booking times are Monday to Friday 12–9.30pm, Saturday 11am–9.30pm and Sunday 11am–8.30pm. The restaurant stays open for two hours after the last booking."),
        ("Does Delamina EAST serve brunch?", 'Yes. <a href="brunch.html">Weekend brunch</a> specials are served on Saturdays, Sundays and bank holidays from 11am until 3.30pm, alongside the full menu.'),
        ("How do I book a table at Delamina EAST?", f'Book online through the <a href="{BOOK["east"]}" target="_blank" rel="noopener">EAST booking page</a>, or call 020 7078 0770.'),
        ("Are dogs allowed at Delamina EAST?", "Dogs are not allowed inside the restaurant, other than assistance dogs."),
        ("Does Delamina EAST accept cash?", "No. Delamina EAST is card only."),
        ("Is Delamina EAST child friendly?", "Our restaurants are busy and space is tight, so we don't recommend coming with young children in the evening or at our busiest times. If you plan to bring a pram, please let us know in advance so we can make sure there is space for it."),
        ("Does Delamina EAST have private dining rooms?", 'Yes, three: the Green Room for up to 10 guests, the semi-private Family Room for up to 14 and the Garden Room for up to 30. The whole restaurant can also be hired, for up to 70 seated guests. See <a href="private-dining.html#shoreditch">private dining in Shoreditch</a>.'),
        ("Are there vegetarian, vegan and gluten-free dishes?", f"Yes. A large part of the menu is vegetarian, and vegan, gluten-free and dairy-free dishes are marked on the {_ML}. Tell your server about any allergy or intolerance."),
    ],
    "town": [
        ("Where is Delamina Townhouse?", "Delamina Townhouse is at 13–15 Tavistock Street, London WC2E 7PS, in a listed Georgian townhouse in the middle of Covent Garden's Theatreland. The nearest station is Covent Garden (Piccadilly line)."),
        ("Is Delamina Townhouse near the Royal Opera House?", "Yes. Tavistock Street is moments from the Royal Opera House and the Covent Garden Piazza, and a short walk from the theatres around the Strand, Drury Lane and Aldwych."),
        ("What are the opening times at Delamina Townhouse?", "Booking times are Monday to Saturday 12–9.30pm and Sunday 12–4pm. The restaurant stays open for two hours after the last booking."),
        ("Is there a lunch and pre-theatre menu at Delamina Townhouse?", 'Yes. The <a href="menu-townhouse.html#pre-theatre">lunch and pre-theatre menu</a> is served from 12pm until 6pm. It is £27.5 per person for a starter and a main, with kubaneh bread to share as a supplement.'),
        ("Which theatres are near Delamina Townhouse?", "The Lyceum Theatre, the Duchess Theatre, the Novello Theatre and Theatre Royal Drury Lane are all within a couple of minutes' walk, and the Royal Opera House is moments away."),
        ("Is there outdoor seating at Delamina Townhouse?", "Yes. There are tables outside on Tavistock Street."),
        ("Are dogs allowed at Delamina Townhouse?", "Not inside the restaurant, but dogs are welcome at our outdoor tables."),
        ("How do I book a table at Delamina Townhouse?", f'Book online through the <a href="{BOOK["town"]}" target="_blank" rel="noopener">Townhouse booking page</a>, or call 020 4586 5555.'),
        ("Is Delamina Townhouse child friendly?", "Our restaurants are busy and space is tight, so we don't recommend coming with young children in the evening or at our busiest times. If you plan to bring a pram, please let us know in advance so we can make sure there is space for it."),
        ("Does Delamina Townhouse have private dining rooms?", 'Yes. The Big Snug seats up to 16, the Drawing Room up to 34 and the Arts Room up to 22. The Drawing Room and the Arts Room can also be taken together as a flexible space. See <a href="private-dining.html#covent-garden">private dining in Covent Garden</a>.'),
        ("Are there vegetarian, vegan and gluten-free dishes?", f"Yes. A large part of the menu is vegetarian, and vegan, gluten-free and dairy-free dishes are marked on the {_ML}. Tell your server about any allergy or intolerance."),
    ],
    "pd": [
        ("How many guests can Delamina host for a private event?", "From 8 guests up to 120. The largest space is Delamina in Marylebone, where both floors hold 75 seated or 120 standing. At EAST the Garden Room holds up to 30 and the whole restaurant seats up to 70. At the Townhouse the Drawing Room holds up to 34 and the Arts Room up to 22."),
        ("Which Delamina restaurants have private dining rooms?", "All three: Delamina EAST (Commercial Street, Shoreditch, E1), Delamina in Marylebone (Marylebone Lane, W1) and Delamina Townhouse (Tavistock Street, Covent Garden, WC2). Each can also be hired exclusively."),
        ("Is there a private dining room in Marylebone?", 'Yes. At Delamina in Marylebone the Family Room downstairs seats 25 to 30 guests, and both floors can be hired exclusively for up to 75 seated or 120 standing. See <a href="#marylebone">private dining in Marylebone</a>.'),
        ("Is there a private dining room in Shoreditch?", 'Yes. Delamina EAST on Commercial Street has three: the Green Room for up to 10 guests, the semi-private Family Room for up to 14 and the Garden Room for up to 30. See <a href="#shoreditch">private dining in Shoreditch</a>.'),
        ("Is there a private dining room in Covent Garden?", 'Yes. Delamina Townhouse on Tavistock Street has the Big Snug for up to 16 guests, the Drawing Room for up to 34 and the Arts Room for up to 22. See <a href="#covent-garden">private dining in Covent Garden</a>.'),
        ("What do private dining menus cost?", 'Events are served from set sharing menus priced per guest. The sample menus and current pricing are in the <a href="#brochure">private dining brochure</a>.'),
        ("Can you cater for vegetarian, vegan and gluten-free guests?", "Yes. Vegetarian, vegan and gluten-free guests are covered as standard on the sharing menus. Tell the team about any allergies when you enquire."),
        ("How do I enquire about private dining?", 'Use the <a href="#enquire">enquiry form</a> on this page, or call the restaurant directly. The <a href="#brochure">private dining brochure</a> has the sample menus, pricing and floor plans.'),
        *([("Can I book a Christmas party at Delamina?", 'Yes. The <a href="christmas.html">Christmas Feast</a> runs from 23 November to 24 December for groups of 8 up to exclusive hire, from £64 per guest.')] if XMAS_ON else []),
    ],
    "xmas": [
        ("When is the Delamina Christmas menu available?", "The Christmas Feast is served from 23 November to 24 December 2026 at Delamina EAST, Delamina in Marylebone and Delamina Townhouse."),
        ("How much is the Christmas menu at Delamina?", "The Christmas Feast is £64 per guest at EAST, £67 per guest at Marylebone and £69 per guest at the Townhouse."),
        ("How many people do I need for the Christmas Feast?", "The Feast is for groups of 8 or more, up to exclusive hire of the restaurant."),
        ("What is on the Christmas Feast menu?", "A sharing menu: house dips and starters, then platters of charcoal-grilled sirloin, salmon and duck breast with spiced vegetables, and desserts to finish. Dishes vary a little between the three restaurants."),
        ("Are there vegetarian and vegan options on the Christmas menu?", "Yes. Vegetarian and vegan guests have their own dishes at each course."),
        ("How do I book a Christmas party at Delamina?", 'Email the restaurant you would like with your date and numbers, or use the <a href="private-dining.html#enquire">private dining enquiry form</a>.'),
    ],
    "nye": [
        ("Is Delamina open on New Year's Eve?", "Yes. Delamina in Marylebone and Delamina Townhouse in Covent Garden are open on New Year's Eve, Thursday 31 December 2026. New Year's Eve is not offered at Delamina EAST."),
        ("Is there a set menu at Delamina on New Year's Eve?", "No, tables order from the full à la carte menu. Bigger groups dine from a set menu."),
        ("How do I book a table for New Year's Eve?", f'Book online in the usual way for <a href="{BOOK["mary"]}" target="_blank" rel="noopener">Marylebone</a> or the <a href="{BOOK["town"]}" target="_blank" rel="noopener">Townhouse</a>, or call the restaurant.'),
        ("Can I book a private space for New Year's Eve?", 'Both restaurants have private spaces for groups, who dine from a set menu. Use the <a href="private-dining.html#enquire">private dining enquiry form</a> and the team will tell you what is free on the night.'),
    ],
    "brunch": [
        ("When is brunch served at Delamina?", "On Saturdays, Sundays and bank holidays: 11am to 3.30pm at Delamina EAST in Shoreditch, and 10.30am to 3.15pm at Delamina in Marylebone."),
        ("Which Delamina restaurants serve brunch?", "Delamina EAST (151–153 Commercial Street, Shoreditch, E1) and Delamina in Marylebone (56–58 Marylebone Lane, W1)."),
        ("What is on the Delamina brunch menu?", 'Eastern Mediterranean brunch dishes such as shakshukas and egg dishes served with a spread of mazetim and warm pita, alongside the all-day Delamina menu. See the <a href="menu-east.html#weekend">EAST</a> and <a href="menu-marylebone.html#brunch">Marylebone</a> brunch menus.'),
        ("Do I need to book for brunch?", f'Booking is recommended. Book <a href="{BOOK["east"]}" target="_blank" rel="noopener">EAST</a> or <a href="{BOOK["mary"]}" target="_blank" rel="noopener">Marylebone</a> online.'),
        ("Is there a brunch menu for groups?", 'Yes. Delamina in Marylebone has two <a href="menu-marylebone.html#sharing">brunch sharing menus</a> for groups, at £33 and £39 per guest.'),
    ],
}
FAQ_GROUPS = [
    ("Visiting", [
        ("Where are the Delamina restaurants?", 'There are three, all in London: <a href="east.html">Delamina EAST</a> at 151–153 Commercial Street, Shoreditch, E1 6BJ; <a href="marylebone.html">Delamina in Marylebone</a> at 56–58 Marylebone Lane, W1U 2NX; and <a href="townhouse.html">Delamina Townhouse</a> at 13–15 Tavistock Street, Covent Garden, WC2E 7PS.'),
        ("Are dogs allowed at Delamina?", "Dogs are not allowed inside our restaurants, other than assistance dogs. At Delamina in Marylebone and Delamina Townhouse, dogs are welcome in the outdoor seating area."),
        ("Does Delamina accept cash?", "Delamina EAST and Delamina in Marylebone are card only and do not accept cash."),
        ("Is Delamina child friendly?", "Our restaurants are busy and space is tight, so we don't recommend coming with young children in the evening or at our busiest times. If you plan to bring a pram, please let us know in advance so we can make sure there is space for it."),
        ("Which Delamina is closest to me?", "Delamina EAST is the one for Shoreditch, Spitalfields, Liverpool Street and the City. Delamina in Marylebone is the one for the West End, Oxford Street and Bond Street. Delamina Townhouse is the one for Covent Garden, the Royal Opera House and theatreland."),
        ("What kind of food does Delamina serve?", "Eastern Mediterranean food: seasonal dishes inspired by co-founder Limor Chen's home cooking. Expect charcoal grilling and roasting, plenty of herbs and spices, many vegetarian dishes, and plates made for sharing."),
        ("What are Delamina's opening times?", "Marylebone takes bookings Monday to Friday 12–3.30pm and 5–9.30pm, with brunch from 10.30am at weekends. EAST takes bookings from 12pm on weekdays and 11am at weekends, until 9.30pm (8.30pm on Sundays). The Townhouse takes bookings Monday to Saturday 12–9.30pm and Sunday 12–4pm. Each restaurant stays open for two hours after the last booking."),
        ("How do I book a table?", f'Book online for <a href="{BOOK["east"]}" target="_blank" rel="noopener">EAST</a>, <a href="{BOOK["mary"]}" target="_blank" rel="noopener">Marylebone</a> or the <a href="{BOOK["town"]}" target="_blank" rel="noopener">Townhouse</a>, or call the restaurant.'),
        ("Is Delamina open on New Year's Eve?", "Yes. Delamina in Marylebone and Delamina Townhouse are open on New Year's Eve with the full à la carte menu. See <a href='new-years-eve.html'>New Year's Eve at Delamina</a>."),
        ("Is there a service charge?", "A discretionary service charge of 13.5% is added to the bill and is shared in full between the team."),
    ]),
    ("Food and drink", [
        ("Does Delamina have vegetarian, vegan and gluten-free options?", 'Yes. A large part of the menu is vegetarian, and vegan, gluten-free and dairy-free dishes are marked on every <a href="menus.html">menu</a>.'),
        ("Can Delamina cater for allergies?", "The food is prepared in a kitchen where nuts and other allergens are present. Tell your server about any allergy or intolerance before you order."),
        ("Does Delamina serve brunch?", 'Yes, at EAST and Marylebone on Saturdays, Sundays and bank holidays. See <a href="brunch.html">brunch at Delamina</a>.'),
        ("Is there a pre-theatre menu?", 'Yes, at Delamina Townhouse in Covent Garden. The lunch and pre-theatre menu is served from 12pm until 6pm and is £27.5 per person for a starter and a main. See the <a href="menu-townhouse.html#pre-theatre">lunch and pre-theatre menu</a>.'),
        ("Where can I see the menus and prices?", 'Every current menu is on the <a href="menus.html">menus page</a>, with prices: à la carte, brunch, pre-theatre, sharing menus' + (', Christmas' if XMAS_ON else '') + ' and the wine lists.'),
        ("What is Pour &amp; Plate?", '<a href="pour-and-plate.html">Pour &amp; Plate</a> is Delamina\'s series of wine dinners. Dates are announced to the mailing list first.'),
    ]),
    ("Groups and private dining", [
        ("Does Delamina have private dining rooms?", 'Yes, at all three restaurants, for 8 to 120 guests. See <a href="private-dining.html">private dining</a> for every space and its capacity.'),
        ("How much are the private dining menus?", 'Events are served from set sharing menus priced per guest. The sample menus and current pricing are in the <a href="private-dining.html#brochure">private dining brochure</a>.'),
        *([("Can I hold a Christmas party at Delamina?", 'Yes. The <a href="christmas.html">Christmas Feast</a> runs from 23 November to 24 December for groups of 8 up to exclusive hire, from £64 per guest.')] if XMAS_ON else []),
        ("Is there a private dining brochure?", 'Yes. You can request it on the <a href="private-dining.html#brochure">private dining page</a>.'),
    ]),
    ("Gifts and the cookbook", [
        ("Does Delamina sell gift cards?", 'Yes. E-gift cards are available for all three restaurants on the <a href="gift-cards.html">gift cards page</a>.'),
        ("Where can I buy the Delamina cookbook?", '<em>My Tel Aviv Table</em> by Limor Chen is available from Waterstones, Barnes &amp; Noble and Amazon, and signed copies are sold at the restaurants. See the <a href="cookbook.html">cookbook</a>.'),
        ("Who made the art in the Delamina restaurants?", 'Co-founder Limor Chen, who is an established artist as well as a chef. Every piece in the restaurants was made by her for the space it lives in. See <a href="art.html">Limor&rsquo;s art</a>.'),
        ("How do I apply for a job at Delamina?", 'Front of house and kitchen vacancies are on the <a href="join-us.html">Join us</a> page. Email your CV to team@delaminakitchen.co.uk.'),
        ("Who owns Delamina?", 'Delamina is family run by wife and husband Limor and Amir. It began as a residency at Shoreditch House. Read <a href="our-story.html">our story</a>.'),
    ]),
]


def faq_items(qa):
    return "".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in qa)


def faq_section(key, title, cls=""):
    return f"""<section id="faq" class="faq {cls}">
  <div class="wrap faq-grid">
    <div class="faq-head"><span class="eyebrow">FAQs</span><h2>{title}</h2><p><a class="go" href="faq.html">All questions <b aria-hidden="true">&rarr;</b></a></p></div>
    <div class="faq-list">{faq_items(FAQS[key])}</div>
  </div>
</section>
"""


def faq_ld(qa):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in qa]}


faq_page = head("FAQs", "FAQs") + header("")
faq_page += f"""
<main class="rest">
<section class="rest-head">
  <div class="wrap">
    <div><span class="eyebrow">FAQs</span><h1>Questions, answered</h1></div>
    <p>Booking, menus, brunch, private dining and the rest. If yours is not here, call the restaurant or use the enquiry form.</p>
  </div>
</section>
{"".join(f'<section class="faq faq-group"><div class="wrap faq-grid"><div class="faq-head"><h2>{g}</h2></div><div class="faq-list">{faq_items(qa)}</div></div></section>' for g, qa in FAQ_GROUPS)}
{newsband("Still have a question?", "Call any of the restaurants, or send an enquiry for groups and events.")}
</main>
"""
faq_page += FOOTER

notfound = head("Page not found | Delamina", "Page not found.") + header("", announce=False)
notfound += """
<script>
(function () {
  // Old menu PDFs from the previous site (/wp-content/uploads/...pdf) go to the matching menu page
  var p = decodeURIComponent(location.pathname).toLowerCase(), to = null;
  if (/\\.pdf$/.test(p)) {
    var v = /(^|[-_\\/ ])east([-_. ]|$)/.test(p) || /\\/brunch\\.pdf$/.test(p) ? 'menu-east.html' : /townhouse|[-_\\/]dt[-_]/.test(p) ? 'menu-townhouse.html' : /marylebone|[-_\\/]dm[-_]/.test(p) ? 'menu-marylebone.html' : null;
    var t = /christmas|xmas/.test(p) ? '#christmas' : /brunch|weekend/.test(p) ? (v === 'menu-east.html' ? '#weekend' : '#brunch') : /theatre/.test(p) ? '#pre-theatre'
          : /wine|cocktail|drinks/.test(p) ? (v === 'menu-townhouse.html' ? '#drinks' : '#wine') : /sharing|group/.test(p) ? '#sharing' : '';
    if (v === 'menu-townhouse.html' && t === '#brunch') t = '';
    to = v ? v + t : (/christmas|xmas/.test(p) ? 'whats-on.html' : 'menus.html');
  }
  if (to) location.replace(document.baseURI + to);
})();
</script>
<main class="rest"><section class="rest-head" style="padding:clamp(80px,12vw,160px) 0"><div class="wrap">
  <div><span class="eyebrow">404</span><h1>That page has moved</h1></div>
  <p>Try the <a href="index.html" style="text-decoration:underline">homepage</a>, the <a href="menus.html" style="text-decoration:underline">menus</a> or <a href="restaurants.html" style="text-decoration:underline">our restaurants</a>.</p>
</div></section></main>
"""
notfound += FOOTER

# Where each page gets its FAQ block, and the structured data that goes with it
FAQ_ON = {
    "marylebone.html": ("mary", "Good to know before you visit", "</main>"),
    "east.html": ("east", "Good to know before you visit", "</main>"),
    "townhouse.html": ("town", "Good to know before you visit", "</main>"),
    "private-dining.html": ("pd", "Private dining questions", '<section id="enquire"'),
    "christmas.html": ("xmas", "Christmas at Delamina: your questions", "</main>"),
    "new-years-eve.html": ("nye", "New Year's Eve questions", "</main>"),
    "brunch.html": ("brunch", "Brunch questions", "</main>"),
}
VENUE_OF = {"marylebone.html": "mary", "east.html": "east", "townhouse.html": "town"}
MENU_OF = {"menu-marylebone.html": "mary", "menu-east.html": "east", "menu-townhouse.html": "town"}


def _scan_webp():
    """images/w/<name>-<width>.webp (made by tools/make_webp.py) -> {original path: (width, height, [widths])}"""
    import glob
    root = os.path.dirname(os.path.abspath(__file__))
    found = {}
    for f in glob.glob(os.path.join(root, "images", "w", "*.webp")):
        stem, w = os.path.splitext(os.path.basename(f))[0].rsplit("-", 1)
        found.setdefault(stem, []).append(int(w))
    out = {}
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for stem, widths in found.items():
        orig = "images/thumb/" + stem[6:] + ".jpg" if stem.startswith("thumb-") else "images/" + stem + ".jpg"
        full = os.path.join(root, orig)
        if not os.path.exists(full):
            continue
        size = Image.open(full).size if Image else (0, 0)
        out[orig] = (size[0], size[1], stem, sorted(widths))
    return out


_WEBP = _scan_webp()


def _img(m):
    tag = m.group(0)
    src = _re.search(r'src="(images/[^"]+\.jpg)"', tag)
    if not src or src.group(1) not in _WEBP or "srcset=" in tag:
        return tag
    w, h, stem, widths = _WEBP[src.group(1)]
    best = max([x for x in widths if x <= 1400] or widths[:1])
    srcset = ", ".join(f"images/w/{stem}-{x}.webp {x}w" for x in widths)
    hero = "hero-video" in tag or 'fetchpriority="high"' in tag
    hint = _re.search(r' data-sizes="([^"]+)"', tag)
    if hint:
        tag = tag.replace(hint.group(0), "")
    sizes = hint.group(1) if hint else "(max-width: 760px) 75vw, 100vw" if hero else "(max-width: 960px) 100vw, 320px" if stem.startswith("thumb-") else "(max-width: 760px) 70vw, 50vw"
    extra = f' srcset="{srcset}" sizes="{sizes}"' + (f' width="{w}" height="{h}"' if w and "width=" not in tag else "") + ("" if "decoding=" in tag else ' decoding="async"')
    return tag.replace(src.group(0), f'src="images/w/{stem}-{best}.webp"{extra}', 1)


_STILL_JS = ('<script>(function(v){v.poster=matchMedia("(max-width: 760px)").matches&&v.dataset.posterMobile||v.dataset.poster})'
             '(document.currentScript.previousElementSibling)</script>')


def _hero_still(m):
    """Hero video: only the still that fits the screen is downloaded (phones no longer fetch the desktop one)."""
    tag = m.group(0)
    d = _re.search(r' poster="([^"]+)"', tag)
    if not d:
        return tag
    mo = _re.search(r'data-poster-mobile="([^"]+)"', tag)
    style = f"--pd:url({d.group(1)})" + (f";--pm:url({mo.group(1)})" if mo else "")
    tag = tag.replace(d.group(0), f' data-poster="{d.group(1)}" style="{style}"', 1)
    return tag + _STILL_JS


def finish(name, page):
    """Last step for every page: FAQ block, search tags, social tags and structured data."""
    if name in FAQ_ON:
        key, title, before = FAQ_ON[name]
        assert before in page, (name, before)
        i = page.rindex(before)
        page = page[:i] + faq_section(key, title, "faq-light" if name == "private-dining.html" else "") + page[i:]
    title, desc = META.get(name, (None, None))
    if title:
        page = _re.sub(r"<title>.*?</title>", lambda m: "<title>" + _html.escape(title, quote=False) + "</title>", page, count=1, flags=_re.S)
        page = _re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="' + _html.escape(desc) + '">', page, count=1)
    else:
        title = _plain(_re.search(r"<title>(.*?)</title>", page, _re.S).group(1))
        desc = _re.search(r'<meta name="description" content="([^"]*)"', page).group(1)
    # House style: no full stop at the end of a heading; "in Marylebone" sits small under the name
    page = _re.sub(r"\.(\s*</h[1-3]>)", r"\1", page)
    page = _re.sub(r"(<h[1-3][^>]*>(?:\s*<a[^>]*>)?)Delamina in Marylebone", r'\1Delamina <small class="vn-in">in Marylebone</small>', page)
    # Lighter images: WebP at several sizes, with dimensions so the page does not jump while loading
    page = _re.sub(r"<img\b[^>]*>", _img, page)
    preload = ""
    pv = _re.search(r'<video class="hero-video"[^>]*>', page)
    if pv:
        d = _re.search(r'poster="([^"]+)"', pv.group(0))
        mo = _re.search(r'data-poster-mobile="([^"]+)"', pv.group(0))
        if d:
            preload += f'<link rel="preload" as="image" href="{d.group(1)}" fetchpriority="high"{" media=\"(min-width: 761px)\"" if mo else ""}>\n'
        if mo:
            preload += f'<link rel="preload" as="image" href="{mo.group(1)}" fetchpriority="high" media="(max-width: 760px)">\n'
    page = _re.sub(r'<video class="hero-video"[^>]*>\s*</video>', _hero_still, page)
    url = _abs(name)
    img = SITE_URL + "/" + IMG[OG_IMG.get(name, "spread")]
    graph = [ORG_LD]
    if name == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE_URL + "/#site", "url": SITE_URL + "/", "name": "Delamina", "publisher": {"@id": SITE_URL + "/#org"}, "inLanguage": "en-GB"})
        graph += [restaurant_ld(k) for k in ("east", "mary", "town")]
    if name in VENUE_OF:
        graph.append(restaurant_ld(VENUE_OF[name]))
    if name in MENU_OF:
        graph += menu_ld(MENU_OF[name])
    if name in ("our-story.html", "cookbook.html"):
        graph.append(LIMOR_LD)
    if name == "cookbook.html":
        graph.append(BOOK_LD)
    if name in FAQ_ON:
        graph.append(faq_ld(FAQS[FAQ_ON[name][0]]))
    if name == "faq.html":
        graph.append(faq_ld([qa for _, group in FAQ_GROUPS for qa in group]))
    if name not in ("index.html", "404.html"):
        crumbs = [("Home", "index.html")] + ([CRUMB_PARENT[name]] if name in CRUMB_PARENT else []) + [(title.split(" | ")[0], name)]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": _abs(p)} for i, (n, p) in enumerate(crumbs)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    index_ok = LIVE and name not in NOINDEX
    tags = [
        f'<meta name="robots" content="{"index, follow, max-image-preview:large" if index_ok else "noindex, follow"}">',
        f'<link rel="canonical" href="{url}">' if index_ok else "",
        '<meta name="theme-color" content="#899162">',
        '<meta property="og:site_name" content="Delamina">', '<meta property="og:locale" content="en_GB">',
        f'<meta property="og:type" content="{"restaurant.restaurant" if name in VENUE_OF else "website"}">',
        f'<meta property="og:title" content="{_html.escape(title)}">', f'<meta property="og:description" content="{_html.escape(desc)}">',
        f'<meta property="og:url" content="{url}">', f'<meta property="og:image" content="{img}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<script type="application/ld+json">{ld}</script>',
    ]
    if name == "404.html":
        tags.insert(0, f'<base href="{BASE_PATH}">')
    return page.replace("</head>", preload + "\n".join(t for t in tags if t) + "\n</head>", 1)


# Old addresses on the current site, pointed at their new pages
REDIRECTS = {
    "delamina-in-marylebone": "marylebone.html", "delamina-east": "east.html", "delamina-townhouse": "townhouse.html",
    "private-dining": "private-dining.html", "christmas": "christmas.html" if XMAS_ON else "whats-on.html", "gift-cards": "gift-cards.html",
    "brunch-landing-page": "brunch.html", "brunch": "brunch.html", "join-us": "join-us.html",
    "privacy-policy": "privacy.html", "my-tel-aviv-table-book": "cookbook.html",
}


def write_extras(here, names):
    today = __import__("datetime").date.today().isoformat()
    urls = "".join(f"<url><loc>{_abs(n)}</loc><lastmod>{today}</lastmod></url>\n" for n in names if n not in NOINDEX)
    open(os.path.join(here, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Amazonbot", "Bingbot"]
    open(os.path.join(here, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\n# AI search engines and assistants are welcome to read and cite this site\n"
        + "".join(f"User-agent: {b}\n" for b in bots) + "Allow: /\n" + (f"\nSitemap: {SITE_URL}/sitemap.xml\n" if LIVE else ""))
    for old, new in REDIRECTS.items():
        os.makedirs(os.path.join(here, old), exist_ok=True)
        open(os.path.join(here, old, "index.html"), "w").write(
            f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Delamina</title><link rel="canonical" href="{_abs(new.split("#")[0])}">'
            f'<script>var m={{"#menu":"#menus","#contact":"#find","#private-dining":"#rooms"}};location.replace("../{new}"+({"m[location.hash]||" if "#" not in new else ""}""))</script>'
            f'<meta http-equiv="refresh" content="0; url=../{new}"></head>'
            f'<body><p><a href="../{new}">This page has moved.</a></p></body></html>\n')
    lines = [f"/{old}  /{new}  301\n/{old}/  /{new}  301" for old, new in REDIRECTS.items()]
    lines += [f"/wp-content/uploads/*christmas*.pdf  /{'christmas.html' if XMAS_ON else 'whats-on.html'}  301", "/wp-content/uploads/*.pdf  /menus.html  301"]
    open(os.path.join(here, "_redirects"), "w").write("# Old addresses from the previous Delamina site. Used by hosts that read a _redirects file.\n" + "\n".join(lines) + "\n")
    # Plain-text summary for AI assistants
    L = ["# Delamina", "",
         "> Delamina is a family-run group of three Eastern Mediterranean restaurants in London, founded by wife and husband Limor and Amir. Limor Chen is co-founder and Executive Chef, and the author of the cookbook My Tel Aviv Table.", "",
         "The food is seasonal Eastern Mediterranean home cooking: charcoal grilling and roasting, herbs and spices, many vegetarian dishes, and plates made for sharing. Vegan, vegetarian, gluten-free and dairy-free dishes are marked on every menu.", "",
         "## Restaurants", ""]
    for k in ("east", "mary", "town"):
        v = VENUES[k]
        hrs = "; ".join(f"{d} {_plain(t)}" for d, t in v["hours"])
        L += [f"### {v['name']} ({v['area']})",
              f"- Address: {v['addr']}, {v['post']}", f"- Phone: {v['phone'][0]}", f"- Email: {EMAIL[k]}",
              f"- Booking times: {hrs}. Open for two hours after the last booking.",
              f"- Book a table: {BOOK[k]}", f"- Page: {_abs(v['slug'])}", f"- Menus with prices: {_abs(v['menu'])}", ""]
    L += ["## Key facts", ""]
    for _, group in FAQ_GROUPS:
        L += [f"- {_plain(q)} {_plain(a)}" for q, a in group]
    for k in ("pd", *(["xmas"] if XMAS_ON else []), "nye", "brunch"):
        L += [f"- {_plain(q)} {_plain(a)}" for q, a in FAQS[k]]
    L += ["", "## Pages", ""] + [f"- [{META[n][0].split(' | ')[0]}]({_abs(n)}): {META[n][1]}" for n in names if n in META and n not in NOINDEX] + [""]
    L += ["## Optional", "", f"- [Full menus and FAQs in plain text]({SITE_URL}/llms-full.txt): every dish and price at each restaurant", ""]
    open(os.path.join(here, "llms.txt"), "w").write("\n".join(L))

    def money(p):
        p = str(p or "").strip()
        return ("£" + p) if _re.fullmatch(r"\d+(\.\d+)?", p) else p

    def list_md(sections):
        out = []
        for sec in sections:
            out += ["", f"#### {_plain(sec['title'])}"]
            for it in sec.get("items", []):
                text = _plain((it.get("name") + ": " if it.get("name") else "") + it.get("text", ""))
                tags = f" ({', '.join(it['tags'])})" if it.get("tags") else ""
                out.append(f"- {text}{tags}" + (f" — {money(it['price'])}" if it.get("price") else ""))
        return out

    def sets_md(sets):
        out = []
        for st in sets:
            out += ["", f"#### {_plain(st['title'])}" + (f" — {money(st['price'])} per guest" if st.get("price") else "")]
            out += [f"- {_plain(b['text'])}" for b in st.get("blocks", []) if b.get("k") == "item" and b.get("text")]
        return out

    F = ["# Delamina: full menus and FAQs", "",
         "> Delamina is a family-run group of three Eastern Mediterranean restaurants in London: Delamina EAST in Shoreditch, Delamina in Marylebone and Delamina Townhouse in Covent Garden. This file lists every menu with prices, and the answers to common questions.", "",
         "These are sample menus. Dishes and prices change with the seasons and may differ slightly on the day. Tags: VG vegan, V vegetarian, GF gluten-free, DF dairy-free.", ""]
    for k in ("east", "mary", "town"):
        v = VENUES[k]
        M = MENUS[v["data"]]
        F += [f"## {v['name']}", "", f"{v['addr']}, {v['post']}. Phone {v['phone'][0]}. Book: {BOOK[k]}", "", "### À la carte"] + list_md(M["alc"])
        if "brunch" in M:
            F += ["", "### Brunch (Saturdays, Sundays and bank holidays)"] + list_md(M["brunch"])
        if "weekend" in M:
            F += ["", "### Weekend brunch (Saturdays, Sundays and bank holidays)"] + list_md(M["weekend"])
        if "pretheatre" in M:
            F += ["", "### Pre-theatre menu"] + sets_md(M["pretheatre"])
        F += ["", "### Sharing menus (per guest)"] + sets_md(M["sharing"]) + ((["", "### Christmas Feast (23 November to 24 December, groups of 8 or more)"] + sets_md(M["xmas"])) if XMAS_ON else []) + [""]
    F += ["## Questions and answers", ""]
    for _, group in FAQ_GROUPS:
        F += [f"**{_plain(q)}** {_plain(a)}" + "\n" for q, a in group]
    for k in ("east", "mary", "town", "pd", *(["xmas"] if XMAS_ON else []), "nye", "brunch"):
        F += [f"**{_plain(q)}** {_plain(a)}" + "\n" for q, a in FAQS[k]]
    open(os.path.join(here, "llms-full.txt"), "w").write("\n".join(F))


import hashlib as _hashlib


def _ver(path):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), path), "rb") as fh:
        return _hashlib.md5(fh.read()).hexdigest()[:8]


# ---------------------------------------------------------------- LIMOR'S ART
ART_SITE = "https://www.limorchenart.com/"
ART_SERIES = [("In Her Power", "in-her-power"), ("Reflection", "reflection"), ("Mother Earth", "mother-earth"), ("Fragility", "fragility"),
              ("Momentary Respite", "momentary-respite"), ("Quiet Rhythm", "quiet-rhythm"), ("Installations", "installations")]


def art_place(img, alt, area, name, text, href, cta, pos="center"):
    return f"""<article class="fcard reveal">
      <a class="fcard-img" href="{href}"><img src="{img}" alt="{alt}" loading="lazy" style="object-position:{pos}"></a>
      <span class="eyebrow">{area}</span>
      <h3>{name}</h3>
      <p>{text}</p>
      <a class="go" href="{href}">{cta} <b aria-hidden="true">&rarr;</b></a>
    </article>"""


def art_work(img, alt, title, materials, place):
    m = f"<span>{materials}</span>" if materials else ""
    return f"""<figure class="reveal"><img src="{img}" alt="{alt}" loading="lazy" data-sizes="(max-width: 760px) 92vw, 44vw"><figcaption><b>{title}</b>{m}<em>{place}</em></figcaption></figure>"""


_series = "".join(f'<a href="{ART_SITE}{slug}" target="_blank" rel="noopener">{label}</a>' for label, slug in ART_SERIES)

art = head("Limor's art — Delamina", "Limor Chen, co-founder and Executive Chef of Delamina, is also an established artist. Every artwork in the three restaurants was made by her for the space it lives in.")
art += header("story")
art += f"""
<main>
{page_hero(kb_img(IMG['art_dining'], "center 45%"), "Limor&rsquo;s art", "Food &amp; art, side by side", "Limor brings the same creativity to her art as she does to her cooking. Every piece in our restaurants was made by her for the space it lives in.", low=True)}

{duo(dimg(IMG['limor_rope'], "Limor Chen standing behind one of her rope installations", pos="center 30%").replace('class="duo-media', 'class="duo-media keep'), "The artist",
     "An artist and chef",
     ["Limor is an established artist and holds an MA in Fine Art from Middlesex University, where she studied under Dame Sonia Boyce. Her work explores social, psychological and existential themes.",
      "She works with texture and organic forms, often pairing contrasting materials and colours with elements from nature. A residency at ICA Singapore led her to rope, now central to her large, immersive installations.",
      "Her work has been exhibited in galleries and art fairs in the UK and abroad, and is held in private collections around the world."],
     f'<a class="btn btn-dark" href="{ART_SITE}" target="_blank" rel="noopener">Visit limorchenart.com</a>')}

<section class="find st-road art-works">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">The work</span><h2>In our restaurants</h2></div>
      <p>Every artwork in our restaurants was created by Limor for the room it lives in.</p>
    </div>
    <div class="art-cols">
      <div>
        {art_work(IMG['art_dining'], "Framed works from Limor Chen&rsquo;s Quiet Rhythm series on the dining room wall at Delamina Townhouse", "Quiet Rhythm", "Wood, dried plants, jute, wool, cotton", "Delamina Townhouse")}
        {art_work(IMG['art_reclining'], "Reclining Woman I, a sculpture by Limor Chen", "Reclining Woman I", "", "Delamina Townhouse")}
        {art_work(IMG['art_seated'], "Sitting Woman I, a sculpture by Limor Chen", "Sitting Woman I", "", "Delamina Townhouse")}
      </div>
      <div>
        {art_work(IMG['art_rope'], "Untitled, a framed work in jute, wool, cotton and petals by Limor Chen", "Untitled", "Jute, wool, cotton, petals", "Delamina Townhouse")}
        {art_work(IMG['art_east_rope'], "Rope installation by Limor Chen in the dining room at Delamina EAST", "Rope installation", "", "Delamina EAST")}
      </div>
    </div>
  </div>
</section>

<section class="find art-more">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">See more</span><h2>The full body of work</h2></div>
    </div>
    <div class="chips">{_series}</div>
    <div class="btn-row"><a class="btn btn-solid" href="{ART_SITE}" target="_blank" rel="noopener">Visit limorchenart.com</a><a class="btn" href="our-story.html">Our story</a><a class="btn" href="cookbook.html">The cookbook</a></div>
  </div>
</section>
</main>
"""
art += FOOTER


# ---------------------------------------------------------------- JOIN US
JOIN_MAIL = "team@delaminakitchen.co.uk"


def role_card(img, alt, title, subject, pos="center"):
    href = f"mailto:{JOIN_MAIL}?subject=CV%20Application%3A%20{subject}"
    return f"""<article class="fcard reveal">
      <span class="fcard-img"><img src="{img}" alt="{alt}" loading="lazy" style="object-position:{pos}"></span>
      <span class="eyebrow">Vacancies currently available</span>
      <h3>{title}</h3>
      <p>Email us your CV and tell us which restaurant you would like to work at: Shoreditch, Marylebone or Covent Garden.</p>
      <div class="btn-row"><a class="btn btn-solid btn-sm" href="{href}">Email us your CV</a></div>
    </article>"""


join = head("Join us — Delamina", "Front of house and kitchen vacancies at Delamina's London restaurants. Email your CV to team@delaminakitchen.co.uk.")
join += header("story")
join += f"""
<main>
{page_hero(kb_img(IMG['family_tiberias'], "center 30%"), "Join us", "Come and work with us", "Front of house and kitchen vacancies currently available.", low=True)}

{intro("Join the team", "We are looking for people who are as colourful and interesting as the flavours we bring together in our menu",
       ["Front of house and kitchen vacancies currently available.",
        "If you are as excited about food as we are and have a passion for hospitality, you could be our perfect team mate!"],
       "How to apply",
       [("Send", "Your CV"), ("To", f'<a href="mailto:{JOIN_MAIL}?subject=CV%20Application">{JOIN_MAIL}</a>'), ("Tell us", "The role and the restaurant you have in mind")],
       f'<a class="btn btn-dark" href="mailto:{JOIN_MAIL}?subject=CV%20Application">Email us your CV</a>')}

<section id="roles" class="find st-road">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Join us</span><h2>Current roles</h2></div>
      <p>Delamina EAST in Shoreditch, Delamina in Marylebone and Delamina Townhouse in Covent Garden.</p>
    </div>
    <div class="find-grid find-2 roles">
      {role_card(IMG['town_2'], "A member of the team carrying a tray of glasses at Delamina Townhouse", "Front of house", "Front%20of%20house", "center 25%")}
      {role_card(IMG['east_chefs'], "Three chefs in the kitchen at Delamina EAST", "Kitchen", "Kitchen", "center 30%")}
    </div>
  </div>
</section>
</main>
"""
join += FOOTER


pages = {
    "index.html": home, "marylebone.html": marylebone, "east.html": east, "townhouse.html": townhouse,
    "private-dining.html": pd, "our-story.html": story, "whats-on.html": won, "gift-cards.html": gifts, "privacy.html": privacy,
    "restaurants.html": restaurants, "christmas.html": xmas, "brunch.html": brunch, "pour-and-plate.html": pour, "menus.html": menus_hub, "menu-marylebone.html": menu_marylebone, "menu-east.html": menu_east, "menu-townhouse.html": menu_townhouse, "faq.html": faq_page, "cookbook.html": cookbook, "new-years-eve.html": nye, "art.html": art, "join-us.html": join, "404.html": notfound,
}
here = os.path.dirname(os.path.abspath(__file__))
if not XMAS_ON:
    # out of season: the Christmas page becomes a redirect to What's On, so old links still land somewhere useful
    del pages["christmas.html"]
    open(os.path.join(here, "christmas.html"), "w").write(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Delamina</title><meta name="robots" content="noindex, follow"><link rel="canonical" href="{_abs("whats-on.html")}">'
        '<script>location.replace("whats-on.html")</script><meta http-equiv="refresh" content="0; url=whats-on.html"></head>'
        '<body><p><a href="whats-on.html">See what is on at Delamina.</a></p></body></html>\n')
for name, html in pages.items():
    html = finish(name, html)
    html = html.replace('href="css/style.css"', f'href="css/style.css?v={_ver("css/style.css")}"').replace('src="js/main.js"', f'src="js/main.js?v={_ver("js/main.js")}"')
    with open(os.path.join(here, name), "w") as f:
        f.write(html)
    print("wrote", name, len(html))
write_extras(here, [n for n in pages if n != "404.html"])
