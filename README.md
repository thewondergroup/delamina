# Delamina — website

Static site, no build step needed to deploy. Upload the folder to a GitHub repo and turn on GitHub Pages.

## Pages
- `index.html` — homepage
- `marylebone.html`, `east.html`, `townhouse.html` — one per restaurant (menus, hours, private rooms, map)
- `private-dining.html` — all nine rooms, enquiry form, brochure request
- `our-story.html` — Limor & Amir, the cookbook, Join us
- `whats-on.html` — index of everything on, linking to the pages below
- `christmas.html` — the Christmas Feast: dates, prices per restaurant, menu links, email to book
- `brunch.html` — weekend brunch at Marylebone and EAST: times, dishes, booking
- `pour-and-plate.html` — the wine dinner series (next date still to be added)
- `restaurants.html` — the three restaurants
- `cookbook.html` — My Tel Aviv Table
- `faq.html` — all FAQs
- `gift-cards.html` — Toast gift card links + cookbook
- `menus.html`, `menu-marylebone.html`, `menu-east.html`, `menu-townhouse.html` — full menus with prices
- `privacy.html` — stub; paste the current policy in

`css/style.css` and `js/main.js` are shared. `build.py` regenerates the pages from one template if you want to change the header/footer everywhere at once (`python3 build.py`) — otherwise just edit the HTML directly.

## Before launch
1. **Images and video** — `/images` are web-sized (2000px) versions of the shoot photos, plus a few shots from the old site (private rooms, venue interiors). `/video` holds the looping clips cut from the Instagram reels: `hero*.mp4` are the full-width page heroes (each has a `-mobile` vertical version for phones) and `reel-*.mp4` are the short vertical clips, which only load when scrolled into view.
2. **Forms** — the enquiry and brochure forms have a placeholder handler (`data-demo`). Point them at Formspree / a Google Sheets script / SevenRooms as preferred.
3. **Menus** — the menus are proper pages (`menu-marylebone.html`, `menu-east.html`, `menu-townhouse.html`, plus the `menus.html` hub), built from `data/menus.json`. That file holds every dish, price and wine taken from the restaurants' current menus. To change a menu, edit the JSON and run `python3 build.py`. The homepage Menus section has its own short selection of dishes in `build.py`.
4. **Pre-theatre / group menu prices** — marked "set price"; add the numbers.
5. **Privacy page** — copy from the old site.
6. **Logo** — `images/delamina-logo.svg` is traced from the logo on their menu PDFs (no vector file was available). Swap in the designer's original vector when you have it; it is inlined by `build.py`.

Fonts (Inconsolata, Open Sans) load from Google Fonts. Brand colours are in `:root` at the top of `style.css`.

## Search and AI search

All of this is generated at the end of `build.py` (section "SEARCH + AI SEARCH"):

- Titles and descriptions for every page (`META`)
- Structured data: Organization, Restaurant (address, phone, hours, booking link) on the homepage and restaurant pages, Menu with prices on the menu pages, FAQPage wherever there is an FAQ, breadcrumbs
- FAQs: `faq.html` plus FAQ blocks on the restaurant, private dining, Christmas and brunch pages (`FAQS`, `FAQ_GROUPS`)
- `sitemap.xml`, `robots.txt`, `llms.txt` (plain-text summary for AI assistants), `404.html`
- Redirect pages from the current site's addresses (`REDIRECTS`), e.g. `/delamina-east/` to `east.html`

**At launch:** set `LIVE = True` and `BASE_PATH = "/"` in `build.py` and rebuild. Until then every page is `noindex` so this preview does not compete with the current site in Google. Then submit `sitemap.xml` in Google Search Console, and make sure the opening hours match each Google Business Profile.

## Changes from the 1 December review with the owners

- Book a table in the header opens a chooser for the three restaurants (restaurant pages go straight to their own booking page)
- Newsletter pop-up bottom right, shown after a scroll, stays until closed (`.nl-pop`)
- Menus on the homepage and the Christmas page are picked by restaurant and pulled live from that restaurant's menu page (`menu_picker()` in `build.py`, script in `js/main.js`)
- Marylebone is shown as "Delamina" with "in Marylebone" small underneath; headings never end in a full stop (both applied in `finish()`)
- To give a seasonal page its own tab in the main menu, set `SEASONAL_TAB` in `build.py`

## Images and AI files (7 December)

- Every photo is served as WebP at several sizes. After adding or replacing a photo in `images/`, run `python3 tools/make_webp.py`, then `python3 build.py`. The build swaps the tags over automatically (`_img()` in `build.py`).
- `llms.txt` is the short summary for AI assistants; `llms-full.txt` has every menu and FAQ in plain text. Both are rebuilt from `data/menus.json` and the FAQs on every build.
- `robots.txt` lists the AI search crawlers as welcome.
- Structured data now also covers: a "book a table" action per restaurant, every menu (not only à la carte), the cookbook, and Limor Chen as founder.
- Still to add at launch: each restaurant's map coordinates (copy from its Google Business Profile into `restaurant_ld()`).

## Speed notes (7 Dec)

- Fonts are trimmed to the weights the site uses (Inconsolata 200 to 700, Open Sans 400 to 700). If a design change needs a heavier or wider cut, replace the files in `fonts/` and update the two `@font-face` lines at the top of `css/style.css`.
- Hero videos carry no `src` in the page: `js/main.js` adds it after the page has loaded. Don't add a `<source>` tag inside a hero `<video>`, or the video downloads before everything else.
- The hero still is chosen for the screen size by `_hero_still()` in `build.py` (phones fetch only the phone still).
- Phone-sized photos (900px) are saved at quality 72 in `tools/make_webp.py`.

## Added 10 Dec

- `art.html`: Limor's art. Facts are taken from limorchenart.com. Photos: `images/art-*.jpg` and `images/east-rope.jpg`. Better in-situ photos of EAST and the Marylebone ceiling installation are due from the client; swap them into the three cards under "In the restaurants".
- `join-us.html`: the current roles page (front of house and kitchen), applications by email to team@delaminakitchen.co.uk. The old `/join-us/` address forwards here. To list specific vacancies, add `role_card(...)` lines in `build.py`.
- Family photographs: `FAMILY` in `build.py` holds each restaurant's business card photo and its caption (the owners' wording). Shown on each restaurant page and on Our Story (`#family`). `images/family-uruguay.jpg` is cut from a small caption sheet and should be replaced with the original scan. `images/family-album.jpg` has no caption yet.
- Wine: `WINE_BLURB` in `build.py` is the owners' wording, used on the three wine lists, Our Story and Pour & Plate.

## Updated 15 Dec

- Townhouse cocktails and wine list replaced from the owners' Word document "WINE + NEW COCKTAILS" (`data/menus.json`, keys `townhouse.cocktails` and `townhouse.wine`).
- Art page copy is now the owners' wording (heading, intro, bio).

## 11 Dec review with Amir (applied 15 Dec)

- Order is always EAST, Marylebone, Townhouse.
- Private dining: occasions come before the brochure; brochure block is one line; space descriptions are the owners' wording. No Green Room in Marylebone. Townhouse Drawing Room and Arts Room hold 30 each, no exclusive hire of the house. EAST whole restaurant seats 60.
- The family photograph block is no longer on the restaurant pages (Our Story only). `family_block()` is still in `build.py` if it is wanted back.
- Newsletter pop-up now has name and email fields and keeps the visitor on the page. IT DOES NOT SAVE ANYTHING YET: `js/main.js` has a placeholder where the SevenRooms sign-up code goes. The footer and "Join the mailing list" links still open the SevenRooms sign-up page.
- Still to do from that meeting: the photo session (menu cards and "Happening at" cards use photos from the wrong restaurants, cookbook cover and book photos, a Shoreditch House picture, the EAST card photo without circles), a name for the front section at EAST, and the EAST, Townhouse, What's On and art pages, which were not reached.

## 11 Dec review, second half (applied 16 Dec)

- New Year's Eve is at Marylebone and Townhouse only, not EAST. `menu_picker(..., only=("mary", "town"))` limits the menu chooser on that page.
- Townhouse: the pre-theatre menu is the "Lunch & pre-theatre menu" (updated from the current PDF). Its serving time (12pm to 6pm) is from Amir's memory on the call and needs confirming.
- Brunch: no French toast. "Cherry, halva & pistachio French toast" was removed from the Marylebone brunch menu data.
- Pour & Plate: small producers (not one producer), five courses each paired with a wine.
- Art page: the works are shown by name and restaurant (`art_work()` in `build.py`). Titles are from limorchenart.com. The EAST rope piece has no confirmed title, and there is no photo yet of the Marylebone ceiling installation.
- FAQs added: dogs, cash (EAST and Marylebone are card only), theatres near the Townhouse, outdoor seating at the Townhouse.


## Pictures by restaurant (17 Dec)

Every picture and clip on a restaurant's own page, and on any card elsewhere that points to one restaurant, now comes from that restaurant. The source of truth is the Assets folder, sorted into `EAST`, `Marylebone` and `Townhouse`; anything left loose there is group, Christmas or cookbook material.

- **EAST**: no sorted photographs yet. Stills from the two EAST films: `east-brunch`, `east-dish`, `east-fizz`. Clips: `hero-east`, `reel-coffee`, `reel-east-brunch`, `reel-east-eggs`, `reel-east-evening`, `reel-east-kitchen`.
- **Marylebone** (photos): `mary-exterior`, `mary-exterior-2`, `mary-interior`, `mary-busy`, `mary-prawns`, plus `pour`, `lamb`, `window-table`, `prawns-spread`, `fish-table`, `prawns-blue` (first filed under EAST; Amir identified them as Marylebone on 18 Dec, see round 3 below). Stills from the two Marylebone films: `mary-wine`, `mary-lights`. Clips: `hero-marylebone` (recut, the old one mixed EAST and Townhouse footage), `reel-mary-room`, `reel-mary-cocktail`, `reel-mary-table`, `reel-mary-bar`.
- **Townhouse** (photos): `wine-glass`, `table-overhead`, `spread`, `wine`, `cauliflower`, `tuna`, `burrata`. Clips: `hero-townhouse`, `tour-townhouse`, `reel-town-room`, `reel-town-grill`, `reel-town-table`, `reel-town-snug`.
- **Group** (use on shared pages only): `limor`, `limor-townhouse`, `limor-table`, `founders`, `cheers`, `dips`, `beef`, `prawns`, the `xmas-*` set, `cookbook`, and the older clips `reel-fish`, `reel-lamb`, `reel-dessert`, `reel-egg`, `reel-champagne`, `reel-cheers`, `reel-mazetim`.
- **Taken from the old site and not yet confirmed against the folders**: `east_hero`, `east_1`, `east_2`, `green`, `family`, `garden`, `east-rope` (EAST); `mary_hero` (Marylebone); `town_hero`, `town_2`, `drawing`, `snug`, `arts` and the art photos (Townhouse); `brunch` (restaurant unknown, so it is only used on shared brunch cards).
- `MENU_IMG` in `build.py` sets the menu card pictures per restaurant. The Christmas cards use the group Christmas shoot on all three.
- `east vibe.mp4` in the EAST folder is a mixed montage (several shots look like the Townhouse), so nothing on the EAST page is cut from it.
- Gaps: no Marylebone brunch photo or footage (the brunch cards use the terrace photo), no Marylebone Family Room photo, and the Townhouse has two films only, so its reels repeat footage from the hero and the tour.
- `tools/cut_clips.py` holds the exact cuts for the new clips (source film, start and end of each shot). Reels and phone heroes are 540x960; desktop heroes are a 1280x720 band cropped from the vertical film. It reads the films from the Assets folder, so edit the paths at the top before running it elsewhere.
- The cookbook cover (`cookbook.jpg`, from `book.png`) is on the cookbook page, Our Story, gift cards and the top menu. The cookbook hero is now Limor, and `limor-table` is the low-resolution photo supplied (731px wide).

## Round 3 review with Amir (18 Dec, applied 22 Dec)

- **Copy**: "wife and husband" everywhere; "curated artworks" is now "artworks"; Marylebone line reads "over two floors on Marylebone Lane"; the general dogs answer ends "in the outdoor seating area"; Pour & Plate closes "It is Delamina at its most generous: a glass worth raising, a plate worth savouring, and a story you'll carry home."
- **Capacities**: EAST whole restaurant 70 seated (Green Room 10, Family Room 14, Garden Room 30 unchanged); Marylebone Family Room 25 to 30 (75 seated, 120 standing unchanged); Townhouse Big Snug 16, Drawing Room 34, Arts Room 22. Changed on the private dining page, the restaurant pages, the homepage cards, the top menu and the FAQs.
- **Room copy**: EAST Garden Room and Townhouse Arts Room use Amir's wording.
- **Family photographs** (Our Story): the album scan is gone, leaving the three business-card photographs in a row. Circles for Limor, her mother and her grandmother on the Marylebone photograph are waiting on which three people they are.
- **Christmas is switched off** with `XMAS_ON = False` near the top of `build.py`. That removes the Christmas menu cards and tabs, the "Happening at" cards, the homepage and What's On cards, the top-menu and footer links, the announcement bar, the Christmas FAQs and the Christmas menu in the search data. `christmas.html` becomes a redirect to What's On, so old links still land somewhere useful. Set it to `True` next season.
- The What's On grids size themselves to the number of cards (`won-1` to `won-4`).
- **Pictures**: Amir said the blue-plate photographs filed under EAST are Marylebone, so all six from that shoot moved to Marylebone. EAST now uses film stills and room photographs: menu cards are `east-dish`, `east-brunch`, `east-rope`, `east-fizz`; EAST clips lead with dinner and the kitchen, with one brunch clip. The three pictures on the menus page and top menu are all mid-distance plates (`east-dish`, `mary-prawns`, `burrata`). The EAST private dining header is the room (`east-rope`), not the bar.
- **Our Story**: hero is `limor` (the old one was from the Christmas shoot), the journey's first step uses `limor-table`, and the clips are one per restaurant plus cocktails, with no brunch and no cake. The cookbook hero is the `dips` spread. The two guests toasting (`reel-cheers`) now appear on the gift cards page only.
- **Dessert** (22 Dec): the parfait photograph (`dessert-parfait.jpg`) fills the "Save room" slot on Our Story and Pour & Plate. `reels()` now takes a still as `("img:<picture>", caption)` alongside clips. Its restaurant is not known, so it is on shared pages only.
- **Family circles** (22 Dec): `family-tiberias-circled.jpg` rings Limor (the little girl on the boy's lap) and her mother and grandmother (the woman in the white collar and the woman in the buttoned dress beside her, as Charles marked). It is used on Our Story only; Join us keeps the plain photograph. The Townhouse Arts Room now reads "Light-filled space."

## Round 4 review with Amir (28 Dec, applied 29 Dec)

- **Menus**: the footnote on every menu and the FAQ now say "a discretionary service charge of 13.5%".
- **Films on phones**: films no longer wait for the whole page to load and no longer switch off when a phone has Reduce Motion on. If a phone refuses to start one (Low Power Mode), the first tap or scroll starts it. On the Restaurants page, each restaurant's film plays while its panel is on screen on phones (there is no hover). Links start loading on touch so pages open faster.
- **Hero films** (cut lists in `tools/cut_clips.py`): EAST is now the evening film (people and food), and the brunch film moved to the Brunch page as `hero-brunch`. Marylebone opens on guests and food rather than drinks. The Townhouse opens on guests in the dining room and has people between the food shots.
- **Townhouse picture** (homepage, Restaurants page, Our Story, top menu, sister-restaurant cards): the downstairs dining room with guests (`town-dining.jpg`) replaces the Drawing Room. The Drawing Room stays on private dining.
- **EAST**: sharing menu card and "Happening at" card show a table full of dishes (`east-sharing.jpg`). "From the kitchen" is now grill footage (`reel-grill`).
- **Marylebone**: brunch card shows the terrace; the fourth clip is guests at the table (`reel-mary-guests`) so the smoked cocktail appears once.
- **Townhouse**: "Cocktails & wine" card is a Townhouse cocktail picture (`town-cheers.jpg`). `wine-glass.jpg` is a Marylebone picture and is no longer used on the Townhouse.
- **Pre-theatre cards** (What's On, homepage, Townhouse): the theatre lights picture from the current site (`town_3.jpg`).
- **Our Story**: Limor's face no longer cut off on phones in the journey; top-menu picture shows the couple; drinks section shows a cocktail; "Save room for dessert"; Townhouse clip shows guests and the grill.
- **Join us**: kitchen card shows a chef slicing lamb. **Gift cards**: film is the cheers shots, then food.

Which restaurant the unsorted films are from (worked out from the rooms): `new years_1` is the Townhouse; `dela_4_1_easter brunch` and `Dela_3_12_weekend` are EAST; `Delamina_16May_v2` is mixed (the dining-room and champagne shots used are the Townhouse). `v1 montage food` (the grill close-ups in `reel-grill` and `chef-slice.jpg`) could not be placed: **Amir to confirm which kitchen**, as it is on the EAST page.

Still waiting on Amir: Shoreditch House photo, cookbook shoot and recipe photos, Limor making art, chef photos, Pour & Plate 10-year photos (EAST wine card), a Marylebone brunch photo, a dessert video, generic EAST reels, floor plans.

## New photos and reels from Amir (29 Dec, evening)

- **Cookbook**: hero is a spread from the book's photo shoot (`book-salads.jpg`); new "A few of the recipes" row with three photographs from the book and the shakshuka from the shoot; the last section shows Limor at the shoot and signing copies. The three book photographs are 818 to 1,138px wide, too small for the full-width hero, so they are used in the row only.
- **Art**: the artist section shows Limor behind one of her rope installations (`limor-rope.jpg`).
- **Join us**: the kitchen card is the three chefs in the EAST kitchen (`east-chefs.jpg`).
- **Brunch**: the brunch cards on the homepage, What's On and the top menu use `brunch-table.jpg`. `Vixer-2024-05-21` is brunch on a terrace; EAST has no outdoor tables, so it is filed as **Marylebone**: it gives the Marylebone brunch menu card, "Happening at" card, a clip on the Marylebone page and the Marylebone column and a clip on the Brunch page.
- **EAST**: "From the kitchen" is now `reel-kitchen-grill` (chef putting food on the grill, from `Vixer-2024-09-03`). **Kitchen not confirmed.**
- **Townhouse**: "Kubaneh for the table" is now `reel-town-feast` (from `Vixer-2024-11-10`, which shows the Townhouse rooms).
- **Our Story**: the drinks section shows two cocktail clips (`reel-cocktail-shake`, `reel-cocktail-garnish`). Bar not identified, so they are on this shared page only.
- **Not used**: `Delamina-23.png` (restaurant not known), `IMG_6105` (rope detail), `Video 30-06-2024, 20 33 11` and `Vixer-2024-08-18` (kitchen reels, restaurant not known), and the three chalkboard pictures (see the chat with Charles).

**Confirmed by Charles (29 Dec):** `Vixer-2024-09-03` (grill) and `Vixer-2024-08-18` (tuna) are Marylebone; `Video 30-06-2024, 20 33 11` (kitchen) is EAST; `Delamina-23.png` is EAST; the two cocktail videos are Marylebone. So: EAST "From the kitchen" is `reel-east-grill` (from the EAST kitchen video) and the EAST sharing cards use `Delamina-23.png` (`east-sharing.jpg`); Marylebone's clips are the room, the cocktail being made, the charcoal grill and brunch on the terrace. Nothing on a restaurant page is unconfirmed now. `Vixer-2024-08-18` is not used yet.

**Shoreditch House step (Our Story):** shows the real members' events board from Shoreditch House (`shoreditch-house-board.jpg`, unedited), with the line "first served as a pop-up restaurant at Shoreditch House, under its first name, Strut & Cluck". The two edited "Delamina" boards in the Assets folder are not used.
