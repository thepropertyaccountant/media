#!/usr/bin/env python3
"""
Earth by Numbers — content set J: weekly top-up, 2026-12-01.

Twenty posts: seven crazy, eight spotlight, five top5. Weighted away from top5
because the unposted queue was running 26 top5 against 21 crazy and 20
spotlight before this set, and spotlight was furthest behind.

  spain-crazy          crazy      an island that changes country twice a year
  italy-crazy          crazy      two of the world's three enclaved countries
  usa-crazy            crazy      the westernmost and most easterly state
  algeria-crazy        crazy      one province bigger than most countries
  pakistan-crazy       crazy      five eight-thousanders, four of them adjacent
  myanmar-crazy        crazy      the clocks are half an hour out
  kenya-crazy          crazy      the largest permanent desert lake on Earth
  spot-mauritania      spotlight  a 3 km train you ride on top of, for free
  spot-azerbaijan      spotlight  landlocked, with 800 km of coast
  spot-paraguay        spotlight  a landlocked country with a naval tradition
  spot-belize          spotlight  a 318 m hole in a reef
  spot-bulgaria        spotlight  the oldest worked gold in the world
  spot-uganda          spotlight  glaciers on the equator, going fast
  spot-bangladesh      spotlight  a mosque named for the wrong number of domes
  spot-bosnia          spotlight  three presidents, one at a time
  top5-mosques         top5       the Blue Mosque is a queue with a dome
  top5-salt-flats      top5       Uyuni is a car park with a reflection
  top5-botanical-gardens top5     Kew is a glasshouse with a gift shop
  top5-hill-stations   top5       Shimla is a traffic jam at altitude
  top5-whale-watching  top5       Reykjavik harbour is the worst base in Iceland

HOW WIKIPEDIA WAS READ THIS RUN
The two-call method recorded in posts_i.py again. A WebFetch of a URL typed
from nothing raises PROVENANCE_REQUIRED, which nobody answers in an unattended
run, so every page was reached as:

    WebSearch(query, allowed_domains=["en.wikipedia.org"])   # surfaces the URL
    WebFetch(<a URL that appeared in those results>)          # now succeeds

Research was fanned out across six workers, each given its own countries and
the same rule: a figure that two articles disagree about is dropped, not
averaged. Every figure below was read this run.

VERIFICATION (BUILD.md §4 — every figure checked in this run)
  Wikipedia, read this run: Pheasant Island; Llivia; Ceuta; Melilla;
  Gibraltar-Spain border; Borders of Spain; Teide; Mulhacen; List of mountains
  in Spain; Spain; Strait of Gibraltar; France-Spain border; Morocco-Spain
  border; San Marino; Vatican City; Enclave and exclave; List of enclaves and
  exclaves; Mont Blanc; Gran Paradiso; Italy; Borders of Italy; Italy-
  Switzerland border; List of World Heritage Sites in Italy; List of
  municipalities of Lombardy; Special territories of members of the European
  Economic Area; List of countries and territories by number of land borders;
  List of extreme points of the United States; Semisopochnoi Island; Point
  Roberts, Washington; Kentucky Bend; Mount Whitney; Badwater Basin; Death
  Valley, California; Death Valley National Park; Geography of California;
  Alaska; Geography of Alaska; List of U.S. states and territories by area;
  Time in the United States; Algeria; Geography of Algeria; List of African
  countries by area; Mount Tahat; Tamanrasset Province; Adrar Province;
  Provinces of Algeria; List of World Heritage Sites in Algeria; Casbah of
  Algiers; Saharan rock art; Eight-thousander; Karakoram; K2; Nanga Parbat;
  Gasherbrum I; Gasherbrum II; Broad Peak; List of mountains in Pakistan;
  Baltoro Muztagh; Baltoro Glacier; Biafo Glacier; Siachen Glacier; Khunjerab
  Pass; Geography of Pakistan; Myanmar Standard Time; Time zone; Myanmar;
  Naypyidaw; Hkakabo Razi; Shwedagon Pagoda; Mergui Archipelago; Inle Lake;
  Irrawaddy River; Lake Turkana; Mount Kenya; Great Rift Valley, Kenya; List
  of World Heritage Sites in Kenya; Geography of Kenya; Kenya; Lake Bogoria;
  Turkana Boy; Mauritania Railway; Longest trains; Richat Structure;
  Chinguetti; List of World Heritage Sites in Mauritania; Bay of Arguin;
  Wildlife of Mauritania; Mauritania; Geography of Mauritania; Mud volcanoes
  in Azerbaijan; Mud volcano; Yanar Dagh; Gobustan Rock Art Cultural
  Landscape; Caspian Sea; Azerbaijan; Mount Bazarduzu; Khinalug; Lahic,
  Ismailli; Baku; Itaipu Dam; Energy in Paraguay; Electricity sector in
  Paraguay; Paraguayan Navy; Navies of landlocked countries; Paraguayan Chaco;
  Geography of Paraguay; Paraguay; Cerro Tres Kandu; Jesuit Missions of La
  Santisima Trinidad de Parana and Jesus de Tavarangue; Saltos del Monday;
  Great Blue Hole; Belize Barrier Reef; Belize; Actun Tunichil Muknal;
  Caracol; Belmopan; Half Moon Caye; Lighthouse Reef; Cockscomb Basin Wildlife
  Sanctuary; Varna Necropolis; Adoption of the euro in Bulgaria; Rila
  Monastery; Bulgaria; Geography of Bulgaria; Musala; Seven Rila Lakes;
  Plovdiv; Nesebar; Belogradchik Rocks; Thracian Tomb of Kazanlak; List of
  World Heritage Sites in Bulgaria; Rwenzori Mountains; Mount Stanley;
  Rwenzori Mountains National Park; Lake Victoria; Bwindi Impenetrable
  National Park; Nile; List of river systems by length; Jinja, Uganda;
  Murchison Falls; Lake Bunyonyi; Uganda; Geography of Uganda; Ssese Islands;
  Kidepo Valley National Park; Sundarbans; Cox's Bazar; Ganges Delta; List of
  longest beaches; Praia do Cassino; Bangladesh; Geography of Bangladesh;
  Sixty Dome Mosque; Mosque City of Bagerhat; List of World Heritage Sites in
  Bangladesh; Somapura Mahavihara; Bengal tiger; Saint Martin's Island;
  Presidency of Bosnia and Herzegovina; Bosnia and Herzegovina; Neum; Stari
  Most; Bosnia and Herzegovina convertible mark; 1984 Winter Olympics;
  Sarajevo Olympic Bobsleigh and Luge Track; Bjelasnica; Sarajevo; Kravica
  (waterfall); Strbacki buk; Una National Park.
  Dataset: mledoze/countries — capitals, areas, border lists, languages and
  currencies for all fifteen countries in this set.

DROPPED for being unconfirmable, per the rule that matters most:
  - Spain's total land border length. 1,928 km in Borders of Spain, 1,918 km in
    the land-borders list, and neither reconciles with its own component list.
  - Every France-Spain border length. 685.42 km, 656.3 km and 623 km across
    three articles.
  - The Spain-Morocco border length, and Ceuta's own border length. Ceuta says
    6.4 km, Morocco-Spain border says 8 km; the totals are 18.5, 19 and 17 km.
  - Llivia's distance from Spain. The corridor is "approximately 1.6 km" wide in
    Llivia and "about 2 km" in the enclaves list. The treaty wording is used
    instead, which is the better fact anyway.
  - Teide at 3,718 m. The Spain article contradicts itself in two sentences;
    3,715 m is confirmed by Teide and List of mountains in Spain.
  - Mont Blanc's elevation. 4,805.59 m in the infobox, 4,807.3 m in the body,
    4,810 m in the Italy article. The summit is a snow cap remeasured every two
    years. The sovereignty dispute is the beat; no height is stated.
  - Every Italian border length and the total. Borders of Italy contradicts
    Italy on all six, and Italy-Switzerland border gives a third figure again.
  - Campione d'Italia's area. 2.68 km2 in the Lombardy list, about 1.6 km2 in
    the enclaves list, and the article's own page would not load — its title
    carries an apostrophe and every URL form failed.
  - Vatican City at 44 hectares. A known 1930 error still sitting in the article
    body; the footnote records the 1945 correction to 49 ha. Dimensions are used
    instead of an area.
  - "The Aleutians cross the 180th meridian." Semisopochnoi is 15.6 km west of
    it and sits in the Eastern Hemisphere by longitude sign. The article's own
    "extend into the Eastern Hemisphere" is used.
  - Alaska's land area and its body-text total. 665,384 sq mi is the only total
    two articles state identically; the land figures are 588,400 and 570,380.
  - The number of time zones in the 50 states. Only nine (with territories) and
    four (contiguous) are stated anywhere.
  - Algeria's total land border length. 6,343 km in the infobox, 6,734 km in the
    body, and the segments sum to the first.
  - The dating of the Tassili rock art. One article gives 10,000-6,000 BP,
    "up to 12,000 years ago" and 5,000-3,900 BP. The count of pieces survives.
  - Tamanrasset Province at 557,906 km2. That table is pre-2019 and carries an
    out-of-date tag; the province was split in 2019 and is now 336,839 km2.
  - Adrar Province's area. 242,139 km2 in its infobox, 254,000 km2 in its body.
  - "All five of Pakistan's eight-thousanders are in the Karakoram." Nanga
    Parbat is Himalaya; the Karakoram article says four. Corrected, not dropped.
  - Nanga Parbat at 8,125 m and Gasherbrum II at 8,034 m. Each peak's own
    infobox gives one metre more than the eight-thousander table. Own-article
    infoboxes used throughout.
  - Baltoro and Biafo glacier lengths. 63 vs 57 km and 67 vs 63 km between
    articles. The Biafo-Hispar system's 120 km and the rankings survive.
  - Pakistan's border lengths and total. Geography of Pakistan contradicts
    itself on Afghanistan, China and the total.
  - A K2-versus-Everest death rate. K2's own ratio is stated; no Everest
    fatality figure exists on the page, so any multiple would be invented.
  - The count of non-whole-hour time zones worldwide. No article gives one.
    Examples are named instead.
  - The exact date Naypyidaw became the capital. 6 November 2005 in the body,
    6 January 2005 in the succession box. The year is safe.
  - Shwedagon's gem counts, and the 76-carat diamond. Both uncited.
  - The Irrawaddy's length. 2,288 km in the infobox, about 2,170 km in the text.
  - Inle Lake's average depth. 5 ft in the infobox, 7 ft in the text.
  - Mount Kenya's glacier count. Eleven in one article, twelve in another, and
    inherently volatile. The dated area figures are used.
  - Mount Kenya's distance from the equator. 16.5 km in one passage of its own
    article, 20 km in another.
  - The Mauritania ore train's total weight and journey time. Neither is stated;
    multiplying 84 t by 200 cars would be arithmetic, not a source.
  - Any "world's longest train" record for Mauritania. The record article makes
    no claim for it; only its own hedged "among the longest and heaviest".
  - Mauritania's neighbour count as four. Wikipedia states no count and does not
    call Western Sahara a country. Three sovereign plus a territory is used.
  - Azerbaijan's mud volcano count. One article says about half of the world's
    700, another nearly 400 of 1,100 — the world total itself is contradicted.
    The contradiction became the slide.
  - Yanar Dag burning for 4,000 years as fact. Its own article also carries the
    account that a shepherd lit it in the 1950s. Both are given.
  - A single age for the Gobustan carvings. 5,000-20,000 years in the intro,
    "40,000 years of rock art history" later.
  - The Caspian's area, depth and surface level. Three area figures, two depths
    and two surface levels. Baku's own -28 m is clean and is used instead.
  - Lahic's elevation. 1,375 m in the infobox, 1,211 m in the body.
  - The Paraguayan Navy's vessel count. 34 surface ships in one article, "around
    a dozen" in another. Personnel and the stated tradition are used.
  - "Itaipu supplies almost all of Paraguay's electricity." Yacyreta supplied
    18.2% in the same year. The sourced 80.0% for 2019 is used, with its year.
  - Itaipu's rank. "Third-largest by energy produced" and "second-largest
    producer as of 2020" sit in the same article. The dated one is used.
  - The share of Paraguayans living in the Chaco. Only the inverse is stated.
  - Caracol's area and population. 200 vs 177 km2, and three population ranges.
  - Belize Barrier Reef's "Northern Hemisphere" rank. No such claim exists.
  - A narrated listing and delisting of the reef as endangered. The infobox has
    only the bare years 2009-2018 and does not say what they mark.
  - Belmopan as one of the world's smallest capitals. The claim is limited to
    the continental Americas, by population.
  - Cockscomb Basin's area, founding year, and "world's first jaguar preserve".
    353 vs 400 km2, 1984 vs 1986, and the superlative is only a book title.
  - Rila Monastery's area. 8.7 ha in the infobox against 8,800 m2 in the body.
  - Belogradchik's area and formation age. 50 km2 vs 641 ha, and the article
    flags its own Permian dating as inconsistent. The 200 m height survives.
  - Bulgaria's area as 110,879 km2 — the figure in our own dataset. Geography of
    Bulgaria says that is the Black Sea exclusive economic zone. 110,994 km2 is
    the land area, and the dataset is wrong.
  - Bulgaria's border length. 1,867 km in the infobox, 2,245 km in the body.
  - The Nile's length. 7,088 km in the Nile article, 6,650 km in the length
    list. The rank survives; no length is stated.
  - Margherita Peak's rank in Africa. Third in one article, fourth in another.
  - The current Rwenzori glacier count and any disappearance date. Neither is
    stated. The dated 1906 and 2005 areas are used.
  - Bwindi's area. 331, 321 and 330.8 km2 in one article.
  - "Half the world's mountain gorillas are in Bwindi" and the 400 figure. Both
    undated, and they disagree with the article's own censuses. The 2018 census
    is used with its year.
  - Lake Bunyonyi as the second deepest lake in Africa. Wikipedia attributes
    that to tourist guides and gives 40 m as the scientific figure. Dropped
    entirely, along with its elevation and dimensions, all contradicted.
  - Uganda's total area. 241,038 km2 in the infobox, 241,551 km2 in Geography of
    Uganda, and our dataset's 241,550 matches neither. Water share used instead.
  - "Cox's Bazar is the world's longest natural sea beach." Wikipedia's own
    list ranks Praia do Cassino first at 212-254 km and Cox's Bazar third. The
    contradiction became the slide. The 120 km length itself is confirmed twice.
  - The Sundarbans' area split in km2. Its lead and body disagree by 500 km2.
    The 60/40 share the article states in words is used.
  - Sundarbans tiger counts. Six irreconcilable figures across two articles.
  - Bangladesh's count of rivers. "About 700" is loose; the 57 trans-boundary
    rivers claim is precise and sourced, and is used instead.
  - Saint Martin's Island's area. 3 km2 in the lead, 8 km2 in the body.
  - Somapura Mahavihara's area. 11 ha and 8.5 ha in one article. Cells used.
  - Stari Most's span and height. 30 m and 24 m in the body, 29 m and about
    20 m in the infobox. "About 30 metres" is as far as this goes.
  - "Sarajevo had Europe's first electric tram." It had Europe's first
    full-time tram line, in 1885, horse-drawn; electrification came in 1895.
  - Kravica's 120 m. The body calls it the plunge pool's radius, the infobox
    the waterfall's width.

Run:  python3 posts_j.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "content"

DS = "Dataset: mledoze/countries (CC-BY-SA)."
WIKI = "Source: Wikipedia."

POSTS = []


def post(slug, kind, slides, caption, tags):
    slides[-1]["handle"] = True
    POSTS.append({"slug": slug, "kind": kind, "slides": slides,
                  "caption": caption.strip(), "tags": tags})


def spotlight(slug, hook, hook_sub, rows, why_title, why, extra, go_title, go,
              caption, tags, hook_size="h-md", extra_bg="sun",
              why_source=WIKI, go_source=WIKI):
    slides = [
        {"type": "hook", "title": hook, "sub": hook_sub, "size": hook_size},
        {"type": "ledger", "kicker": "The basics", "bg": "", "rows": rows, "source": DS},
        {"type": "items", "kicker": "Why go", "title": why_title, "bg": "ink", "items": why,
         "source": why_source},
        dict({"type": "fact", "kicker": "One more thing", "bg": extra_bg}, **extra),
        {"type": "items", "kicker": "Where to go", "title": go_title, "bg": "", "items": go,
         "source": go_source, "handle": True},
    ]
    POSTS.append({"slug": slug, "kind": "spotlight", "slides": slides,
                  "caption": caption.strip(), "tags": tags})


def top5(slug, hook_title, hook_sub, entries, caption, tags, hook_size="h-md"):
    """entries: list of 5 (place, where, note, source). source may be ""."""
    slides = [{"type": "hook", "title": hook_title, "sub": hook_sub, "size": hook_size}]
    for i, (place, where, note, src) in enumerate(entries, start=1):
        s = {"type": "rank", "kicker": f"No. {i}", "rank": f"{i:02d}",
             "place": place, "where": where, "note": note,
             "bg": "" if i % 2 else "ink"}
        if src:
            s["source"] = src
        slides.append(s)
    slides[-1]["handle"] = True
    POSTS.append({"slug": slug, "kind": "top5", "slides": slides,
                  "caption": caption.strip(), "tags": tags})


# ══════════════════════════════════════════════ CRAZY STATS ════════

post(
    "spain-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "There is an island<br>that changes<br>country twice<br>a year.",
         "sub": "Spain has it from February. France takes it back in August."},
        {"type": "bignum", "kicker": "Stat 02", "number": "0.682", "numsize": "s3", "bg": "",
         "label": "ha — Pheasant Island, the whole condominium",
         "title": "Spanish from 1 February, French from 1 August, and uninhabited all year.",
         "size": "h-sm",
         "source": "Pheasant Island. The world's smallest condominium, under the Treaty of "
                   "the Pyrenees, 1659. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "12.9", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "km² — Llívia, a Spanish town inside France",
         "title": "The 1659 treaty handed France the villages of Cerdanya. Llívia was a "
                  "town.", "size": "h-sm",
         "source": "Llívia. Confirmed by the Treaty of Llívia, 1660. " + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "1.2", "numsize": "s3", "bg": "",
         "label": "km — the border with Gibraltar",
         "title": "Ceded to Britain in perpetuity in 1713, and Spain still does not accept "
                  "where the line runs.", "size": "h-sm",
         "source": "Gibraltar–Spain border, citing the Treaty of Utrecht. The same 1.2 km is "
                   "given by Borders of Spain. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "The highest point in Spain is not in Europe.",
         "sub": "Teide, on Tenerife, is 3,715 m — the highest point in Spain and the highest "
                "of any island in the Atlantic. Mulhacén, at 3,479 m, is only the highest in "
                "peninsular Spain. Spain also holds two cities in Africa: Ceuta at 18.5 km² "
                "and Melilla at 12.3 km².",
         "source": "Teide; Mulhacén; Ceuta; Melilla. " + WIKI},
    ],
    """
There is an island that changes country twice a year, and nobody lives on it.

Spain has it from February. France takes it back in August. Pheasant Island sits in the Bidasoa river on the border, all 0.682 hectares of it, and it is the smallest condominium in the world — jointly sovereign, governed by the naval commander of Hondarribia from 1 February to 31 July and by a French viceroy from 1 August to 31 January. The arrangement dates from the Treaty of the Pyrenees in 1659. Access is forbidden except on the occasional heritage open day.

SPAIN BY NUMBERS
Pheasant Island — 0.682 ha, Spanish Feb–Jul, French Aug–Jan
Llívia — 12.9 km² of Spain entirely inside France
Border with Gibraltar — 1.2 km
Ceuta — 18.5 km², on the North African coast
Melilla — 12.3 km², same
Highest point — Teide, 3,715 m, in the Canary Islands
Narrowest point of the Strait of Gibraltar — 14.2 km

Llívia is the same treaty's other loose end. France was to receive the villages of northern Cerdanya; Llívia was the ancient capital of the comarca and therefore a town, not a village, so it stayed Spanish. It is still there, 12.9 km² of Spain surrounded by the Pyrénées-Orientales, with 45 cairns marking the line.

Then there is Gibraltar: a 1.2 km border that three Wikipedia articles agree on, created by a treaty in 1713 that contained no map, which is why Spain does not accept where the line sits.

One figure we cut: Spain's total land border length. Two articles give 1,928 km and 1,918 km, and neither adds up to its own list of segments.

Which of these did you not know Spain had?
""",
    ["spain", "pheasantisland", "llivia", "ceuta", "melilla", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)

post(
    "italy-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "Two of the only<br>three countries<br>surrounded by<br>one other<br>are in Italy.",
         "sub": "The third is Lesotho. Italy has both of the others."},
        {"type": "bignum", "kicker": "Stat 02", "number": "61.19", "numsize": "s3", "bg": "",
         "label": "km² — San Marino, enclaved and a UN member",
         "title": "A sovereign state entirely inside Italy, in the United Nations since "
                  "1992.", "size": "h-sm",
         "source": "San Marino; Enclave and exclave, which names the three enclaved states. "
                   + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "1.05", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "km long — Vatican City, and 0.85 km wide",
         "title": "The smallest country by area, and not a member of the UN. The Holy See is "
                  "an observer.", "size": "h-sm",
         "source": "Vatican City. Observer status at the General Assembly since 1968. The "
                   "area is given three ways on one page, so the dimensions are used. "
                   + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "62", "numsize": "s2", "bg": "",
         "label": "World Heritage sites — more than any country",
         "title": "56 cultural and 6 natural. China is on 61, France on 56.", "size": "h-sm",
         "source": "List of World Heritage Sites in Italy; Italy. Both give 62. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "Italy also owns a village inside Switzerland.",
         "sub": "Campione d'Italia is under a kilometre from the rest of Italy and a 14 km "
                "drive, because the mountain is in the way. Switzerland had absorbed it into "
                "its own customs area for decades; it only joined the European Customs Union "
                "on 1 January 2020. Shops there still price in both euros and francs.",
         "source": "Italy–Switzerland border; Special territories of members of the European "
                   "Economic Area. " + WIKI},
    ],
    """
Two of the only three countries on Earth surrounded by a single other country are inside Italy.

The third is Lesotho. Italy has both of the others. San Marino is 61.19 km² of sovereign republic in the Apennines, a member of the United Nations since 1992. Vatican City is 1.05 km long and 0.85 km wide, the smallest country by area, and — the part people get wrong — not a UN member at all. The Holy See holds permanent observer status, granted in 1968, with every right of a full member except a vote.

ITALY BY NUMBERS
Enclaved sovereign states inside Italy — 2 of the world's 3
San Marino — 61.19 km², UN member since 1992
Vatican City — 1.05 km by 0.85 km, not a UN member
Land neighbours — 4 sovereign states, plus the 2 it encloses
World Heritage sites — 62, more than any other country
Gran Paradiso — 4,061 m, the only 4,000 m peak entirely in Italy

Italy runs the trick in reverse too. Campione d'Italia is a comune of the Province of Como that sits inside the Swiss canton of Ticino. At its closest it is less than a kilometre from Italian soil, but the terrain makes that a 14 km drive to the nearest Italian town and 28 km to Como. Switzerland had quietly included it in its own customs area for decades; it joined the European Customs Union on 1 January 2020.

And the summit of Mont Blanc has no agreed owner. Italy says the border follows the watershed, which splits the summit between the two countries. France says the border avoids it and the summit is entirely French. We are not printing a height for it either: the mountain is a snow cap, remeasured every two years, and Wikipedia carries three different figures.

Which one surprises you more — the Vatican not being in the UN, or Italy having a village in Switzerland?
""",
    ["italy", "sanmarino", "vaticancity", "campionedtalia", "enclave", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)

post(
    "usa-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "Alaska is the<br>westernmost and<br>the most easterly<br>state at once.",
         "sub": "The Aleutians reach far enough west to come out the other side."},
        {"type": "bignum", "kicker": "Stat 02", "number": "2", "bg": "",
         "label": "hemispheres — Alaska is in both of them",
         "title": "Pochnoi Point sits at 179 degrees 46 minutes EAST. It is in the "
                  "Aleutians.", "size": "h-sm",
         "source": "List of extreme points of the United States; Semisopochnoi Island. The "
                   "island is 15.6 km west of the 180th meridian, in the Eastern Hemisphere "
                   "by longitude. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "12.65", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "km² — Point Roberts, Washington",
         "title": "A piece of Washington you drive 40 km through Canada to reach.",
         "size": "h-sm",
         "source": "Point Roberts, Washington. Created when the 1846 Oregon Treaty extended "
                   "the 49th parallel. Air and water access exist. " + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "137", "numsize": "s3", "bg": "",
         "label": "km apart — the highest and lowest points",
         "title": "Mount Whitney at 4,421 m and Badwater Basin at 86 m below sea level. Both "
                  "in California.", "size": "h-sm",
         "source": "Death Valley National Park; Mount Whitney; Badwater Basin; Geography of "
                   "California. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "There is a corner of Kentucky you cannot reach from Kentucky.",
         "sub": "The Kentucky Bend is 69.6 km² of Kentucky encircled by Tennessee and "
                "Missouri, left behind when surveyors guessed where the state line would "
                "meet a river that then moved. The 1811 earthquakes were reported to have "
                "made that stretch of the Mississippi flow backwards.",
         "source": "Kentucky Bend. 17.5 sq mi land, 9.4 sq mi water. " + WIKI},
    ],
    """
Alaska holds both the westernmost point of the United States and its most easterly longitude.

The Aleutians reach far enough west to come out the other side. Pochnoi Point, on Semisopochnoi Island, sits at 179°46' East — in the Eastern Hemisphere, and therefore the most easterly longitude in the country. Amatignak Island, 179°08' West, is the westernmost by the same method.

UNITED STATES BY NUMBERS
Most easterly longitude — Pochnoi Point, Alaska, 179°46'E
Westernmost by longitude — Amatignak Island, Alaska, 179°08'W
Point Roberts — 12.65 km², reached by road only through Canada
Kentucky Bend — 69.6 km² of Kentucky, encircled by two other states
Highest and lowest points of the lower 48 — 137 km apart, both in California
Alaska — 665,384 sq mi, larger than Texas, California and Montana combined
Time zones — nine, counting territories

Be careful with the framing: Semisopochnoi is not east of the 180th meridian. It is 15.6 km west of it, and the International Date Line was deliberately drawn around the state so Alaska stays on one legal day.

Point Roberts is the 1846 Oregon Treaty's doing. The border was set at the 49th parallel without anyone checking what it cut off, and it cut off the tip of a peninsula — 12.65 km² of Washington state, a 40 km drive through British Columbia from the rest of it.

The Kentucky Bend is stranger still, because the river moved. Surveyors running the Kentucky–Tennessee line had only estimated where it would meet the Mississippi, the 1811–1812 earthquakes rearranged that stretch, and Tennessee spent decades disputing the result before giving up.

One figure we cut: Alaska's coastline. Two articles agree on nearly 34,000 miles of tidal shoreline, but the state's land area appears as 588,400 and 570,380 sq mi on two pages, so only the total is quoted.

Which one of these would you most like to drive to?
""",
    ["usa", "alaska", "aleutianislands", "pointroberts", "kentuckybend", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)

post(
    "algeria-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "One Algerian<br>province is bigger<br>than 129<br>countries.",
         "sub": "And it is the leftover after the province was split in two."},
        {"type": "bignum", "kicker": "Stat 02", "number": "336,839", "numsize": "s3",
         "bg": "", "label": "km² — Tamanrasset, the largest province",
         "title": "Larger than Vietnam, Malaysia, Norway, Italy or Poland — and this is after "
                  "2019 took two districts off it.", "size": "h-sm",
         "source": "Tamanrasset Province. In Salah and In Guezzam became provinces in their "
                   "own right in 2019. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "2,381,741", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "km² — the largest country in Africa",
         "title": "Tenth largest in the world, and more than 80% of it is desert.",
         "size": "h-sm",
         "source": "Algeria; List of African countries by area; Geography of Algeria, citing "
                   "the CIA World Factbook for the desert share. " + WIKI + " " + DS},
        {"type": "bignum", "kicker": "Stat 04", "number": "15,000", "numsize": "s3",
         "bg": "", "label": "artworks at Tassili n'Ajjer",
         "title": "Paintings and engravings across one Saharan plateau, World Heritage since "
                  "1982.", "size": "h-sm",
         "source": "Saharan rock art; List of World Heritage Sites in Algeria. The dating is "
                   "given three ways, so no date is stated. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "Algeria has seven land borders and six neighbours.",
         "sub": "Tunisia, Libya, Niger, Mali, Mauritania and Morocco are sovereign states. "
                "The seventh border is with Western Sahara, a disputed territory that "
                "Wikipedia lists as a boundary without calling it a country. The highest "
                "point is Mount Tahat, 3,003 m, out in the Hoggar.",
         "source": "Algeria; Geography of Algeria; Mount Tahat. " + WIKI},
    ],
    """
One province of Algeria is bigger than 129 of the 194 UN member states.

And it is the leftover after the province was split in two. Tamanrasset covers 336,839 km², which is larger than Vietnam, Malaysia, Norway, Italy or Poland — and that is the figure after 2019, when In Salah and In Guezzam were promoted out of it into provinces of their own.

ALGERIA BY NUMBERS
Area — 2,381,741 km², largest in Africa, tenth in the world
Tamanrasset Province — 336,839 km², bigger than 129 countries
Desert share — more than 80%
Highest point — Mount Tahat, 3,003 m, in the Hoggar
Rock artworks at Tassili n'Ajjer — over 15,000
Land borders — 7, with 6 sovereign neighbours
Provinces — 69, as of 2025

The border count is worth getting right, because it is the same trap as China's. Algeria has seven land boundaries. Six are with countries: Tunisia, Libya, Niger, Mali, Mauritania, Morocco. The seventh is with Western Sahara, which Wikipedia lists as a boundary and pointedly does not call a state. "Seven countries" is wrong; "seven borders, six countries" is right.

Tassili n'Ajjer is the reason to go. Over 15,000 paintings and engravings on a sandstone plateau in the deep Sahara, World Heritage since 1982, recording a green Sahara with cattle and rivers in it. We are not dating the art: one article offers 10,000–6,000 years before present, "up to 12,000 years ago", and 5,000–3,900 BP, in that order.

The Casbah of Algiers has been World Heritage since 1992. Its citadel covers 9,000 square metres and dates from 1597.

One figure we cut: Algeria's total land border length. The infobox says 6,343 km, the body says 6,734 km, and the segments add up to the first one.

Had you any idea a single province could be this big?
""",
    ["algeria", "sahara", "tassilinajjer", "tamanrasset", "hoggar", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)

post(
    "pakistan-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "Four peaks over<br>8,000 m stand<br>within 20 km<br>of each other.",
         "sub": "All of them in Pakistan, around one glacier."},
        {"type": "bignum", "kicker": "Stat 02", "number": "5", "bg": "",
         "label": "of the world's 14 eight-thousanders",
         "title": "K2, Nanga Parbat, Gasherbrum I, Broad Peak, Gasherbrum II. Four Karakoram, "
                  "one Himalaya.", "size": "h-sm",
         "source": "List of mountains in Pakistan: 'Five of the 14 highest independent peaks "
                   "in the world are in Pakistan'; Eight-thousander. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "8,611", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "m — K2, and Broad Peak is 8 km away",
         "title": "Before 2021 roughly one climber died on it for every four who reached the "
                  "top.", "size": "h-sm",
         "source": "K2; Broad Peak; Baltoro Glacier, which puts three other 8,000 m summits "
                   "within a 20 km radius. " + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "4,693", "numsize": "s3", "bg": "",
         "label": "m — the Khunjerab Pass into China",
         "title": "The highest paved international border crossing in the world, and the top "
                  "of the Karakoram Highway.", "size": "h-sm",
         "source": "Khunjerab Pass. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "The Siachen Glacier is 76 km long and has soldiers on it.",
         "sub": "It falls from 5,753 m at Indira Col to 3,620 m at its snout, which makes it "
                "the longest glacier in the Karakoram and, Wikipedia says, the highest "
                "battleground on Earth. The range as a whole is the most glaciated place "
                "outside the polar regions, with eighteen summits above 7,500 m.",
         "source": "Siachen Glacier; Karakoram. " + WIKI},
    ],
    """
Four mountains over 8,000 metres stand within about 20 kilometres of each other, and they are all in Pakistan.

They are gathered around one glacier. K2 rises at the head of the Baltoro, and Wikipedia puts three other eight-thousander summits within a 20 km radius of it — Broad Peak is about 8 km away. Concordia, where the Baltoro meets the Godwin-Austen glacier, sits at 4,600 m and is the only place on Earth you can stand and see that many of them.

PAKISTAN BY NUMBERS
Eight-thousanders — 5 of the world's 14
K2 — 8,611 m, second highest on Earth
Nanga Parbat — 8,126 m, and the only one of the five in the Himalaya
Gasherbrum I — 8,080 m, Broad Peak 8,051 m, Gasherbrum II 8,035 m
Khunjerab Pass — 4,693 m, highest paved international border crossing
Siachen Glacier — 76 km, from 5,753 m down to 3,620 m
Summits above 7,500 m in the Karakoram — eighteen

One correction worth making, because the internet gets it wrong constantly: the five are not all Karakoram peaks. Four are. Nanga Parbat is the western anchor of the Himalaya, 200-odd kilometres away across the Indus.

K2 is the one that earns its reputation. Before 2021, roughly one person died on the mountain for every four who reached the summit. Wikipedia is direct that it is harder and more dangerous than Everest, partly because it sits further north, where the weather is worse. George Bell, after the 1953 American expedition, called it "a savage mountain that tries to kill you", and the name stuck.

The Khunjerab Pass is the gentler superlative: 4,693 m, paved, with a customs post on it, the highest international border crossing of its kind anywhere.

Two figures we cut: the Baltoro and Biafo glacier lengths, each given two different ways across articles, and any K2-versus-Everest death multiple, because the K2 page carries no Everest figure to compare against.

Would you go to Concordia, if the only way in is on foot?
""",
    ["pakistan", "k2", "karakoram", "nangaparbat", "khunjerab", "siachen",
     "geographyfacts", "mountains", "worldfacts", "earthbynumbers"],
)

post(
    "myanmar-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "Myanmar's clocks<br>are half an hour<br>out of step with<br>everyone else.",
         "sub": "And the railway company decided it, in 1905."},
        {"type": "bignum", "kicker": "Stat 02", "number": "+06:30", "numsize": "s3", "bg": "",
         "label": "UTC — and no daylight saving, ever",
         "title": "Adopted on 1 July 1905, by the railway and telegraph administrations "
                  "before the capital used it.", "size": "h-sm",
         "source": "Myanmar Standard Time. Rangoon kept its own mean time, UTC+06:24:40, "
                   "until about 1930. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "7,054", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "km² — Naypyidaw, the capital since 2005",
         "title": "Wikipedia's own words: an unusual combination of large size and very low "
                  "population density.", "size": "h-sm",
         "source": "Naypyidaw. It has a 20-lane boulevard which the article describes as "
                   "largely empty. " + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "800", "numsize": "s3", "bg": "",
         "label": "islands in the Mergui Archipelago",
         "title": "Off the Tanintharyi coast, and Kadan Kyun rises 767 m out of the sea.",
         "size": "h-sm",
         "source": "Mergui Archipelago, citing the UNESCO World Heritage Centre. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "Nobody is certain which mountain is the highest in the country.",
         "sub": "Wikipedia says Hkakabo Razi, 5,881 m, is 'believed to be' Myanmar's "
                "highest. Gamlang Razi, measured by GPS in 2013 at 5,870 m, is close enough "
                "that the article calls it possibly higher. Eleven metres, and no survey has "
                "settled it.",
         "source": "Hkakabo Razi. " + WIKI},
    ],
    """
Myanmar's clocks run half an hour out of step with almost every country on Earth.

And the railway company decided it, in 1905. Myanmar Standard Time is UTC+06:30, worked out from the 97°30' East meridian, and it was the railway and telegraph administrations that adopted it on 1 July 1905 — Rangoon itself carried on with Rangoon Mean Time, UTC+06:24:40, for another twenty-odd years. The Japanese occupation moved the country to Tokyo time from 1942 to 1945. It went straight back afterwards and has not moved since, through independence and two changes of name.

MYANMAR BY NUMBERS
Time zone — UTC+06:30, no daylight saving
Adopted — 1 July 1905, by the railways
Naypyidaw — capital since 2005, 7,054 km²
Mergui Archipelago — around 800 islands
Kadan Kyun — 767 m, the archipelago's highest island
Hkakabo Razi — 5,881 m, "believed to be" the highest in the country
Land neighbours — 5: Bangladesh, China, India, Laos, Thailand

Half-hour offsets are rare but not unique — India on +05:30, Iran on +03:30, Afghanistan on +04:30, Newfoundland on −03:30, and Nepal with a 45-minute offset of its own. We are not giving a total, because Wikipedia does not state one.

Naypyidaw deserves its own post. The capital moved there in 2005, it covers 7,054 km², and Wikipedia's description is drier than anything we could write: notable for its unusual combination of large size and very low population density. There is a twenty-lane boulevard. The article says it is largely empty.

And the country's highest mountain is genuinely unsettled. Hkakabo Razi is given as 5,881 m and hedged as "believed to be" the highest; Gamlang Razi was measured in 2013 at 5,870 m and the article allows it may be higher. Eleven metres apart, in country nobody surveys easily.

Four figures we cut: Shwedagon's diamond and ruby counts, both uncited; the Irrawaddy's length and Inle Lake's average depth, each given two ways; and the date Naypyidaw became capital, which the page gives twice, four months apart.

Would a half-hour time zone bother you, or is it just maths?
""",
    ["myanmar", "burma", "naypyidaw", "merguiarchipelago", "timezones", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)

post(
    "kenya-crazy", "crazy",
    [
        {"type": "hook", "size": "h-md",
         "title": "The largest<br>permanent desert<br>lake on Earth<br>is in Kenya.",
         "sub": "It is also the most alkaline lake there is."},
        {"type": "bignum", "kicker": "Stat 02", "number": "6,405", "numsize": "s3", "bg": "",
         "label": "km² — Lake Turkana",
         "title": "The world's largest permanent desert lake, and its largest alkaline lake. "
                  "World Heritage since 1997.", "size": "h-sm",
         "source": "Lake Turkana; List of World Heritage Sites in Kenya. Listed as in danger "
                   "in 2018 over an upstream dam. " + WIKI},
        {"type": "bignum", "kicker": "Stat 03", "number": "5,199", "numsize": "s3",
         "bg": "ink", "sea": True,
         "label": "m — Mount Kenya, just south of the equator",
         "title": "The second highest mountain in Africa, and the country is named after "
                  "it.", "size": "h-sm",
         "source": "Mount Kenya. Batian, the summit. " + WIKI},
        {"type": "bignum", "kicker": "Stat 04", "number": "6.9", "numsize": "s3", "bg": "",
         "label": "hectares of ice left on Mount Kenya",
         "title": "A 2024 study found 10% of the 1980s glacier area remaining, about half "
                  "what was there in 2016.", "size": "h-sm",
         "source": "Mount Kenya. The 1980s area was about 0.7 km². The glaciers may be gone "
                   "by 2050. " + WIKI},
        {"type": "fact", "kicker": "Stat 05", "bg": "sun", "size": "h-sm",
         "title": "Lake Bogoria has more true geysers than anywhere in Africa.",
         "sub": "At least ten of them, in four groups, erupting up to five metres. It is one "
                "of the three lakes in the Kenya Lake System, World Heritage since 2011, "
                "strung along a rift that runs the length of the country from Turkana in the "
                "north to Magadi in the south.",
         "source": "Lake Bogoria; Great Rift Valley, Kenya; List of World Heritage Sites in "
                   "Kenya. " + WIKI},
    ],
    """
The largest permanent desert lake on Earth is in Kenya, and it is the most alkaline lake there is as well.

Lake Turkana covers 6,405 km² in the far north, 250 km long and never more than 30 km wide, sitting in country that gets almost no rain. Wikipedia gives it two superlatives in one sentence: the world's largest permanent desert lake and the world's largest alkaline lake. By volume it is the fourth largest salt lake anywhere. Its national parks have been World Heritage since 1997, and were added to the danger list in 2018 over a dam upstream in Ethiopia.

KENYA BY NUMBERS
Lake Turkana — 6,405 km², up to 125 m deep
Mount Kenya — 5,199 m at Batian, second highest in Africa
Ice left on Mount Kenya — about 6.9 hectares, per a 2024 study
Glacier area in the 1980s — about 0.7 km²
Geysers at Lake Bogoria — at least ten, erupting up to 5 m
Latitude — Kenya runs between 5°N and 5°S
Land neighbours — 5, over 3,446 km of border

Mount Kenya is the melancholy number. Its glaciers covered about 0.7 km² in the 1980s, already far less than when they were first described in the 1890s. A 2024 study found roughly a tenth of that 1980s area left — around 6.9 hectares, about half what was there in 2016. Wikipedia says they may be gone by 2050.

We are not giving you a glacier count: one article says eleven, another twelve, and the honest answer is that it changes. We are also not telling you how far the summit is from the equator, because the same article says 16.5 km in one paragraph and 20 km in another. Just south of it will do.

The Rift is the thread tying all of this together. It runs north to south through the country as part of the Gregory Rift, and the lakes hang off it in order: Turkana, Logipi, Baringo, Bogoria, Nakuru, Elmenteita, Naivasha, Magadi. Bogoria, Nakuru and Elmenteita make up the Kenya Lake System, World Heritage since 2011.

Turkana or Mount Kenya — which would you rather see first?
""",
    ["kenya", "laketurkana", "mountkenya", "riftvalley", "lakebogoria", "geographyfacts",
     "didyouknow", "maps", "worldfacts", "earthbynumbers"],
)


# ══════════════════════════════════════════════ SPOTLIGHTS ════════

spotlight(
    "spot-mauritania",
    "A 3 km train,<br>and you ride on<br>top of the ore<br>for free.",
    "Two locomotives, 200 wagons, and no ticket office.",
    [["Capital", "Nouakchott"],
     ["Land area", "1,030,700 km²"],
     ["Sovereign neighbours", "3"],
     ["Coastline", "754 km"],
     ["Currency", "Ouguiya (MRU)"]],
    "Three reasons",
    [{"name": "The iron ore train",
      "note": "Up to 3 km long — 200 to 210 ore cars behind two diesel-electric "
              "locomotives, each car carrying up to 84 tonnes. Wikipedia calls it among the "
              "longest and heaviest trains in the world."},
     {"name": "The Eye of the Sahara",
      "note": "A 40 km bullseye in the desert, and not an impact crater. It is an eroded "
              "dome lifted by magma, with no shock metamorphism anywhere in it."},
     {"name": "Banc d'Arguin",
      "note": "12,000 km² of coast and shallows, World Heritage since 1989. Mauritania's "
              "coastal wetlands winter over two million waders."}],
    {"title": "The line is 704 km long and has been running since 1963.",
     "sub": "It exists to carry iron from Zouérat to the port at Nouadhibou — 16.6 million "
            "tonnes a year on average, on a single standard-gauge track across the desert. "
            "Some passenger cars get attached to the freight. More often, Wikipedia says, "
            "passengers simply ride atop the ore hoppers freely.",
     "source": "Mauritania Railway. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Chinguetti",
      "note": "Founded in AD 777 and refounded in the 13th century as a caravan town. Five "
              "manuscript libraries survive in the old quarter, which Wikipedia calls "
              "without peer in West Africa."},
     {"name": "Banc d'Arguin National Park",
      "note": "Where the Sahara meets the Atlantic, with no agriculture and no road for most "
              "of it. Fishing is still done from sail-powered boats."},
     {"name": "The Richat Structure",
      "note": "Best seen from the air, and the rock at its centre is Late Proterozoic. The "
              "carbonatite that lifted it cooled 94 to 104 million years ago."}],
    """
There is a train in Mauritania that is up to three kilometres long, and you can ride it on top of the ore.

Two locomotives, 200 wagons, and no ticket office. The Mauritania Railway runs 704 km from the iron mines at Zouérat to the port at Nouadhibou, on one standard-gauge track laid across open desert and opened in 1963. A train is 200 to 210 ore cars plus two or three service cars, each ore car taking up to 84 tonnes. Wikipedia describes it as among the longest and heaviest trains in the world, and then notes, without drama, that passengers more often simply ride atop the ore hopper cars freely.

MAURITANIA BY NUMBERS
Capital — Nouakchott
Land area — 1,030,700 km²
Sovereign neighbours — 3: Algeria, Mali, Senegal, plus the disputed territory of Western Sahara
Coastline — 754 km
Railway — 704 km, open since 1963
Average annual freight — 16.6 million tonnes
Banc d'Arguin National Park — 12,000 km², World Heritage since 1989

The Richat Structure is the other reason people come. It is a 40 km concentric bullseye in the desert, visible from orbit, and it is not an impact crater — that idea was tested in the 1960s and failed, with no shock metamorphism found and a reported coesite later identified as barite. It is a deeply eroded dome, pushed up by a body of magma underneath and then cut open by erosion. The carbonatite dikes in it cooled 94 to 104 million years ago.

WHERE TO GO
Chinguetti — founded in AD 777, refounded in the 13th century, with five surviving manuscript libraries. World Heritage since 1996.
Banc d'Arguin — 12,000 km² where the desert runs into the Atlantic. Mauritania's coastal wetlands hold over two million wintering waders, four species of them above 100,000 each.
The Richat Structure — go up in something, or walk the rings.

Two things we cut: the train's total weight, which nobody states and which we are not going to get by multiplying, and any "world's longest train" record, because the record article makes no claim for it at all.

Would you ride on top of the ore?
""",
    ["mauritania", "ironoretrain", "chinguetti", "richatstructure", "bancdarguin",
     "sahara", "traintravel", "worldfacts", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-azerbaijan",
    "A landlocked<br>country with<br>800 km of<br>coastline.",
    "Both things are true, because the Caspian is a lake.",
    [["Capital", "Baku"],
     ["Land area", "86,600 km²"],
     ["Coastline", "800 km"],
     ["Official language", "Azerbaijani"],
     ["Currency", "Manat (AZN)"]],
    "Three reasons",
    [{"name": "Baku below the sea",
      "note": "28 m below sea level, which makes it the lowest-lying national capital in the "
              "world and the largest city anywhere below sea level."},
     {"name": "Gobustan",
      "note": "Over 6,000 petroglyphs on more than 1,000 rock surfaces across 537 hectares, "
              "World Heritage since 2007. Upper Palaeolithic through to the Middle Ages."},
     {"name": "Villages at altitude",
      "note": "Khinalug sits at 2,180 m, the highest and most remote village in the country, "
              "speaking a language that is an isolate within its own family."}],
    {"title": "Nobody can agree how many mud volcanoes exist, or where.",
     "sub": "One Wikipedia article says about half the world's 700 mud volcanoes are in "
            "Azerbaijan. Another says Azerbaijan has nearly 400 of a world total of 1,100. "
            "The world total itself is contradicted. What both agree on is the only claim "
            "worth making: Azerbaijan has the highest concentration of mud volcanoes on "
            "Earth.",
     "source": "Mud volcanoes in Azerbaijan; Mud volcano. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Yanar Dag",
      "note": "A hillside that burns, flames up to 3 m. Some accounts say it has burned for "
              "4,000 years; others that a shepherd lit it by accident in the 1950s."},
     {"name": "Lahıc",
      "note": "A copper-working village in the Caucasus with underground water channels "
              "almost a thousand years old. Most people there speak Tat, not Azerbaijani."},
     {"name": "Mount Bazardüzü",
      "note": "4,466 m on the Dagestan border, the highest point of both. Prominence "
              "2,454 m, so it stands clear of everything around it."}],
    """
Azerbaijan is landlocked, and it has 800 kilometres of coastline.

Both things are true, because the Caspian is a lake. Wikipedia's lead calls Azerbaijan "a landlocked country at the boundary of Western Asia and Eastern Europe", and the same article says the coastline stretches for 800 km. The Caspian Sea is described as the world's largest inland body of water, usually called the world's largest lake, and usually referred to as a full-fledged sea — and legally, the article concludes, it is neither fully a sea nor a lake.

AZERBAIJAN BY NUMBERS
Capital — Baku, 28 m below sea level
Land area — 86,600 km²
Coastline — 800 km, all of it on a lake
Neighbours — 5: Russia, Georgia, Turkey, Armenia, Iran
Highest point — Mount Bazardüzü, 4,466 m
Gobustan — over 6,000 petroglyphs on 1,000-plus rock surfaces, World Heritage 2007
Mud volcanoes — the highest concentration on Earth

Baku is the quiet record-holder here: 28 m below sea level makes it the lowest-lying national capital in the world and the largest city anywhere below sea level.

On the mud volcanoes we will be honest rather than impressive. One article says about half the world's 700 mud volcanoes are Azerbaijani. Another says nearly 400, out of 1,100 worldwide. The disagreement is about the world total, not about Azerbaijan, so we will make only the claim both support: nowhere has a higher concentration of them.

WHERE TO GO
Yanar Dag — a burning hillside near Baku, flames up to 3 m out of porous sandstone. The 4,000-year story and the 1950s shepherd story sit side by side in the same article.
Lahıc — copper-beaters in the Caucasus foothills, with water channels nearly a thousand years old. UNESCO listed the copper craft in 2015.
Gobustan — 537 hectares of carved rock, half an hour south of the capital.

Three figures we cut: the Caspian's area, depth and surface level, each given two or three ways on one page.

Does a lake with 800 km of your coast on it count as a sea?
""",
    ["azerbaijan", "baku", "caspiansea", "gobustan", "yanardag", "khinalug",
     "caucasus", "worldfacts", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-paraguay",
    "Paraguay is<br>landlocked and<br>keeps a navy<br>anyway.",
    "Wikipedia's words: a strong naval tradition.",
    [["Capital", "Asunción"],
     ["Land area", "406,752 km²"],
     ["Sovereign neighbours", "3"],
     ["Official languages", "Spanish and Guaraní"],
     ["Currency", "Guaraní (PYG)"]],
    "Three reasons",
    [{"name": "A navy with no sea",
      "note": "The Paraguay and Paraná rivers reach the Atlantic through Argentina, so the "
              "fleet can get to open water. It fought in the Paraguayan War and the Chaco "
              "War."},
     {"name": "Guaraní is co-official",
      "note": "Not a minority language with a grant attached — a national language with "
              "equal official status, which more than 90% of the country speaks alongside "
              "Spanish."},
     {"name": "Itaipú",
      "note": "14 GW installed across twenty 700 MW units. In 2019 it supplied 80.0% of "
              "Paraguay's electricity, and the country still exported most of its share."}],
    {"title": "61% of the country is Chaco, and 95% of Paraguayans live in the other bit.",
     "sub": "The Paraguayan Chaco covers 246,925 km² of thorn scrub and seasonal flood west "
            "of the river, and Wikipedia calls it one of the most sparsely inhabited areas "
            "in South America. The figure it states is the inverse: about 95% of the "
            "population lives in the eastern Paraneña region.",
     "source": "Paraguayan Chaco; Geography of Paraguay. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Trinidad and Jesús de Tavarangue",
      "note": "Jesuit mission ruins, World Heritage since 1993. Trinidad was founded in 1712, "
              "late in a system the Jesuits ran for about 150 years."},
     {"name": "Saltos del Monday",
      "note": "Three main falls over 40 m high and about 120 m wide on the Monday river, "
              "near Ciudad del Este and nothing like as crowded as the other ones."},
     {"name": "Cerro Tres Kandú",
      "note": "842 m in Guairá, and the highest point in the country. Paraguay is flatter "
              "than people expect."}],
    """
Paraguay is landlocked, and it keeps a navy.

Wikipedia's words, not ours: "Although Paraguay is a landlocked country, it maintains a strong naval tradition." The reason is the rivers. The Paraguay and the Paraná run down to the Atlantic through Argentina, so a vessel leaving Asunción can in principle reach open sea, and the navy has fought in both the Paraguayan War and the Chaco War. We are not telling you how many ships it has: one article says 34 surface vessels, another says around a dozen.

PARAGUAY BY NUMBERS
Capital — Asunción
Land area — 406,752 km²
Sovereign neighbours — 3: Argentina, Bolivia, Brazil
Official languages — Spanish and Guaraní
Itaipú — 14 GW, from twenty 700 MW units
Share of Paraguay's electricity from Itaipú, 2019 — 80.0%
Chaco share of the land — 61%
Share of the population in the eastern region — about 95%
Highest point — Cerro Tres Kandú, 842 m

Itaipú is the number everyone gets slightly wrong, including us until we checked. It did not supply "almost all" of Paraguay's power: in 2019 it supplied 80.0%, with Yacyretá on 18.2% and Acaray on 1.8%. Paraguay owns half the dam and uses a fraction of that half, which is why it is one of the world's largest net exporters of electricity — in 2021 it exported 53.5% of everything it produced. As of 2020 only China's Three Gorges produced more electricity.

The other thing worth knowing is the language. Guaraní is not a heritage project in Paraguay; it is a co-official national language that more than 90% of the population speaks, in a continent where that has happened almost nowhere else.

WHERE TO GO
Trinidad and Jesús de Tavarangue — Jesuit reduction ruins in the south, World Heritage since 1993. Trinidad dates from 1712.
Saltos del Monday — three main falls, over 40 m high and about 120 m wide, a short drive from Ciudad del Este.
Cerro Tres Kandú — 842 m, the roof of a country most people assume is flat. It mostly is.

Which is the stranger fact — the navy, or that four-fifths of the power comes from one dam?
""",
    ["paraguay", "itaipu", "asuncion", "guarani", "granchaco", "jesuitmissions",
     "southamerica", "worldfacts", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-belize",
    "A 318 m hole,<br>124 m deep,<br>in the middle<br>of a reef.",
    "It was dry land once. Then the sea came back.",
    [["Capital", "Belmopan"],
     ["Land area", "22,966 km²"],
     ["Sovereign neighbours", "2"],
     ["Official language", "English"],
     ["Currency", "Belize dollar (BZD)"]],
    "Three reasons",
    [{"name": "The Great Blue Hole",
      "note": "318 m across and 124 m deep, a marine sinkhole on Lighthouse Reef. The "
              "stalactites inside it date to roughly 153,000, 66,000, 60,000 and 15,000 "
              "years ago."},
     {"name": "The Belize Barrier Reef",
      "note": "300 km of it, part of the 900 km Mesoamerican system, and the second largest "
              "coral reef system in the world. World Heritage since 1996."},
     {"name": "Caves with people still in them",
      "note": "Actun Tunichil Muknal runs about 4.8 km, with 14 sets of skeletal remains in "
              "the upper chamber and a river wade to get there."}],
    {"title": "The capital was moved inland after a hurricane, and it is still tiny.",
     "sub": "Hurricane Hattie destroyed about 75% of the houses and businesses in low-lying "
            "Belize City in 1961. A site was chosen in 1962 and the government moved to "
            "Belmopan in 1970. It remains the smallest capital city in the continental "
            "Americas by population.",
     "source": "Belmopan. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Lighthouse Reef",
      "note": "An atoll about 35 km long and 8 km wide, 80 km out from Belize City, with a "
              "lagoon of 120 km² only 2 to 6 m deep. The hole is in it."},
     {"name": "Half Moon Caye",
      "note": "0.168 km² of island — a bird sanctuary since 1924 and Belize's first nature "
              "reserve in 1981. One of the few viable red-footed booby colonies in the "
              "western Caribbean."},
     {"name": "Caracol",
      "note": "Caana stands 43 m, the tallest man-made structure in Belize, on a plateau "
              "500 m above the sea. Its area and population are both given two ways, so we "
              "are quoting neither."}],
    """
There is a hole in the sea off Belize, 318 metres across and 124 metres deep.

It was dry land once. Then the sea came back. The Great Blue Hole is a marine sinkhole on Lighthouse Reef, and the way we know its history is the stalactites inside it: formations dated to roughly 153,000, 66,000, 60,000 and 15,000 years ago, which can only grow in air. It was a limestone cave system during phases of the Quaternary glaciation, when sea levels were far lower. When the ocean rose, the cave flooded. Cousteau's expedition confirmed the karst limestone in 1971.

BELIZE BY NUMBERS
Capital — Belmopan, moved there in 1970
Land area — 22,966 km²
Sovereign neighbours — 2: Guatemala and Mexico
Great Blue Hole — 318 m across, 124 m deep
Belize Barrier Reef — 300 km, World Heritage since 1996
Lighthouse Reef — about 35 km by 8 km, lagoon 120 km²
Actun Tunichil Muknal — about 4.8 km of cave, 14 sets of remains

Belize is also the only country in Central America where English is the official language — stated flatly by Wikipedia, which is the only reason we are willing to say "only".

The reef is the second largest coral reef system in the world after Australia's, and two articles agree on that. One caution: its infobox carries the bare years "Endangered: 2009–2018" without saying what they mark, so we are not narrating a listing and a delisting around them.

WHERE TO GO
Lighthouse Reef — the atoll, 80 km offshore, with a lagoon 2 to 6 m deep and the hole punched through it.
Half Moon Caye — 0.168 km², a bird sanctuary since 1924 and the country's first nature reserve in 1981.
Actun Tunichil Muknal — you wade in. The "Crystal Maiden" is believed to be a 17-year-old boy.

Three figures we cut: Caracol's area and population, each given several ways, and the Cockscomb Basin's "world's first jaguar preserve", which is a book title rather than a claim the article makes.

Would you dive the hole, or is 124 m of nothing beneath you too much?
""",
    ["belize", "greatbluehole", "belizebarrierreef", "lighthousereef", "caracol",
     "actuntunichilmuknal", "diving", "worldfacts", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-bulgaria",
    "The oldest<br>worked gold in<br>the world came<br>out of Varna.",
    "Six kilos of it, buried before the pyramids were thought of.",
    [["Capital", "Sofia"],
     ["Land area", "110,994 km²"],
     ["Sovereign neighbours", "5"],
     ["Official language", "Bulgarian"],
     ["Currency", "Euro (EUR)"]],
    "Three reasons",
    [{"name": "The Varna gold",
      "note": "About 3,000 gold objects, some 6 kilograms in all, from 294 graves dated "
              "4,600 to 4,200 BC. Wikipedia calls it the oldest gold treasure and jewellery "
              "in the world."},
     {"name": "Rila Monastery",
      "note": "Founded in the 10th century at 1,147 m, World Heritage since 1983. Three "
              "hundred chambers, and the Hrelja Tower dates from 1334."},
     {"name": "Musala and the Rila lakes",
      "note": "Musala is 2,925 m, the highest point in Bulgaria and in the whole Balkan "
              "Peninsula. The Seven Rila Lakes sit between about 2,100 and 2,500 m."}],
    {"title": "In February 2026 the lev stopped being money after 146 years.",
     "sub": "Bulgaria adopted the euro on 1 January 2026, the 21st member of the eurozone, "
            "at a fixed rate of one euro to 1.95583 leva. Cash circulated in parallel for a "
            "month. Since 1 February 2026 the euro has been the country's sole legal "
            "currency.",
     "source": "Adoption of the euro in Bulgaria. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Plovdiv",
      "note": "Considered the oldest continually inhabited city in Europe, lived in since "
              "about 6,000 BCE. Its Roman theatre held up to 7,000 and still holds concerts."},
     {"name": "Nesebar",
      "note": "A rock peninsula on the Black Sea with forty churches surviving whole or in "
              "part, Greek since the 6th century BC. World Heritage since 1983."},
     {"name": "Belogradchik",
      "note": "Sandstone towers up to 200 m high in the northwest, with a fortress built "
              "into the gaps between them."}],
    """
The oldest worked gold in the world came out of a cemetery in Varna.

Six kilos of it, buried before anyone had thought of a pyramid. Wikipedia's sentence is unusually direct: "The oldest gold treasure and jewelry in the world, dating from 4600 BC to 4200 BC, was discovered at the site." The Varna Necropolis held 294 graves and about 3,000 gold objects — roughly 6 kilograms in total, made by people with no writing, no wheel and no state, two thousand years before the Giza pyramids.

BULGARIA BY NUMBERS
Capital — Sofia
Land area — 110,994 km²
Sovereign neighbours — 5: Greece, Turkey, Serbia, North Macedonia, Romania
Varna gold — about 3,000 objects, roughly 6 kg, 4600–4200 BC
Musala — 2,925 m, the highest point in the Balkans
Rila Monastery — founded in the 10th century, at 1,147 m
Currency — the euro, since 1 January 2026

A note on that last line, because it is recent. Bulgaria adopted the euro on 1 January 2026 as the 21st member of the eurozone, at a fixed 1.95583 leva to the euro. Both circulated as cash through January. Since 1 February 2026 the euro has been the sole legal currency, which ended 146 years of the lev.

While checking, we found an error in our own reference data: the dataset we use gives Bulgaria's area as 110,879 km², which Wikipedia says is its Black Sea economic zone. The land area is 110,994 km².

WHERE TO GO
Plovdiv — "considered the oldest European continually inhabited city", inhabited since around 6,000 BCE, with a Roman theatre that seated up to 7,000 and still gets used.
Nesebar — forty surviving churches on a Black Sea peninsula, a Greek colony from the start of the 6th century BC, World Heritage since 1983.
Rila Monastery — 1,147 m up in the mountains, 300 chambers, and a tower from 1334 that survived everything built around it.

Two figures we cut: Rila's floor area, 8.7 hectares in one place and 8,800 m² in another, and Belogradchik's formation age, which the article flags as inconsistent itself.

Which would you rather see — the gold, or the monastery?
""",
    ["bulgaria", "varna", "varnagold", "rilamonastery", "plovdiv", "nesebar",
     "musala", "balkans", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-uganda",
    "There are<br>glaciers on the<br>equator, and<br>they are going.",
    "7.5 km² of ice in 1906. About 1.5 km² by 2005.",
    [["Capital", "Kampala"],
     ["Water", "15.39% of the country"],
     ["Sovereign neighbours", "5"],
     ["Official languages", "English and Swahili"],
     ["Currency", "Ugandan shilling (UGX)"]],
    "Three reasons",
    [{"name": "The Rwenzori",
      "note": "Permanently snow-capped and glaciated, just north of the equator. Margherita "
              "Peak reaches 5,109 m, and the range is the highest non-volcanic, non-orogenic "
              "mountains in the world."},
     {"name": "Lake Victoria",
      "note": "59,947 km², Africa's largest lake by area and the largest tropical lake in "
              "the world. Uganda holds 45% of it, Tanzania 49%, Kenya 6%."},
     {"name": "Bwindi",
      "note": "A forest running from 1,190 to 2,607 m, World Heritage since 1994. A 2018 "
              "census counted 459 mountain gorillas there in 36 groups, plus 16 loners."}],
    {"title": "Uganda has the Nile's outflow and its highest sources, and neither is the source.",
     "sub": "The Nile's formal source — the start of the longest year-round watercourse in "
            "its basin — is a spring at 2,539 m in Rwanda. Lake Victoria is only informally "
            "called the source, because it feeds the White Nile at Jinja. The Ripon and Owen "
            "falls where Speke's river left the lake are under the Nalubaale dam.",
     "source": "Nile; Jinja, Uganda. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Murchison Falls",
      "note": "The whole Nile forced through a gap 7 m wide, then dropping 43 m. About "
              "300 cubic metres a second through a gorge under 10 m across."},
     {"name": "The Ssese Islands",
      "note": "Eighty-four islands in Lake Victoria, about 43 of them inhabited. Bugala "
              "alone is more than half the archipelago's land."},
     {"name": "Kidepo Valley",
      "note": "1,442 km² in the far northeast, a game reserve from 1958 and a national park "
              "from 1962, with over 77 mammal species and 476 birds."}],
    """
There are glaciers on the equator in Uganda, and they are nearly gone.

7.5 km² of ice in 1906. About 1.5 km² by 2005. The Rwenzori Mountains sit just north of the equator and their upper regions are permanently snow-capped and glaciated, with Margherita Peak at 5,109 m. In 1906 there were 43 named glaciers across six of those mountains — about half of all the glacier ice in Africa. By 2005 fewer than half were left, on three mountains, covering roughly 1.5 km². A drone survey found the Stanley Plateau glacier lost another 29.5% between 2020 and 2024.

UGANDA BY NUMBERS
Capital — Kampala
Water — 15.39% of the country
Sovereign neighbours — 5
Margherita Peak — 5,109 m
Glacier area, 1906 — 7.5 km², across 43 named glaciers
Glacier area, 2005 — about 1.5 km², on three mountains
Lake Victoria — 59,947 km², 45% of it Ugandan
Gorillas in Bwindi — 459, 2018 census

No present-day glacier count and no date for when they go: the article states neither. No African ranking for Margherita either — one article calls it third, another fourth.

The Nile question is better than the usual version. The formal source, the start of the longest year-round watercourse in the basin, is a spring at 2,539 m in Rwanda. Lake Victoria is called the source only informally, because the White Nile leaves it at Jinja. The Nile's highest sources are in the Rwenzori. And the falls where Speke saw a river leaving the lake in 1858, and declined to follow it, are now under the Nalubaale dam.

WHERE TO GO
Murchison Falls — the whole Nile through a 7 m gap, then a 43 m drop.
The Ssese Islands — 84 islands, 43 of them lived on.
Kidepo Valley — 1,442 km² in the far northeast, 77 mammal species and 476 birds.

Four figures we cut: the Nile's length, 7,088 km on one page and 6,650 km on another; Bwindi's area, given three ways; the undated "half the world's gorillas" line; and Lake Bunyonyi's depth, where Wikipedia credits the famous 900 m to tourist guides and gives 40 m as the scientific figure.

Glaciers or gorillas — which gets you on the plane?
""",
    ["uganda", "rwenzori", "margheritapeak", "lakevictoria", "bwindi", "murchisonfalls",
     "glaciers", "eastafrica", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-bangladesh",
    "The Sixty Dome<br>Mosque has<br>eighty-one<br>domes.",
    "The sixty in the name is probably the pillars.",
    [["Capital", "Dhaka"],
     ["Land area", "148,460 km²"],
     ["Sovereign neighbours", "2"],
     ["Official language", "Bengali"],
     ["Currency", "Taka (BDT)"]],
    "Three reasons",
    [{"name": "The largest delta on Earth",
      "note": "The Ganges Delta covers more than 105,000 km², and 67% of it is Bangladesh. "
              "Deltaic plain makes up 79% of the country."},
     {"name": "The Sundarbans",
      "note": "10,277 km² of tidal mangrove forest, roughly 60% of it Bangladeshi. The "
              "Bangladeshi sanctuaries have been World Heritage since 1997."},
     {"name": "Rivers as infrastructure",
      "note": "Bangladesh has over 57 trans-boundary rivers, more than any other "
              "nation-state. Boats are not a novelty here, they are the road."}],
    {"title": "Nobody can agree which beach is the longest, and the maths says they can't.",
     "sub": "Cox's Bazar is an unbroken 120 km of sand, and its own article calls it the "
            "world's longest. Wikipedia's list of longest beaches puts Praia do Cassino in "
            "Brazil first at 212 to 254 km and Cox's Bazar third — then marks the Brazilian "
            "record disputed and points at the coastline paradox, where measuring more "
            "finely always gives you a longer answer.",
     "source": "Cox's Bazar; List of longest beaches; Praia do Cassino. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Mosque City of Bagerhat",
      "note": "World Heritage since 1985. The Sixty Dome Mosque, built 1442 to 1459, carries "
              "77 domes in the hall and one on each corner — 81 — on 60 stone columns."},
     {"name": "Somapura Mahavihara",
      "note": "A Buddhist monastery at Paharpur with 177 monastic cells, built under the "
              "Pala kings around the turn of the 9th century. World Heritage since 1985."},
     {"name": "Saint Martin's Island",
      "note": "The only coral island in the country, about 9 km off the tip of the Teknaf "
              "peninsula. The waters around it became a marine protected area in 2022."}],
    """
The Sixty Dome Mosque in Bangladesh has eighty-one domes.

The sixty in the name is probably the pillars. Count the roof and you get 77 low domes across the hall plus one on each corner — 81. Count the supports and you get 60 slender stone columns, which is very likely what the Bengali name was describing all along. Built 1442 to 1459 by Khan Jahan Ali, governor of the Sundarbans, and World Heritage since 1985 as part of the Mosque City of Bagerhat.

BANGLADESH BY NUMBERS
Capital — Dhaka
Land area — 148,460 km² (the statistics bureau gives 147,570)
Sovereign neighbours — 2
Ganges Delta — over 105,000 km², the largest on Earth
Share of it in Bangladesh — 67%
Deltaic plain — 79% of the country
Sundarbans — 10,277 km², about 60% Bangladeshi
Trans-boundary rivers — over 57, more than any nation-state
Cox's Bazar beach — 120 km, unbroken

The delta explains the country. More than 105,000 km², the largest river delta on Earth, two-thirds of it inside Bangladesh, and 79% of the country is deltaic plain. Three of the great rivers of Asia arrive in one place and put their silt down.

On Cox's Bazar we disagree with half the internet. The beach is 120 km of unbroken sand, confirmed twice. But the "world's longest" title is contested inside Wikipedia itself: its list of longest beaches puts Praia do Cassino first at 212 to 254 km and Cox's Bazar third — then marks the Brazilian claim disputed too, pointing at the coastline paradox. Measure a coast more finely and it gets longer, so the question may have no fixed answer at all.

WHERE TO GO
Bagerhat — the 81 domes, and a city that once held far more mosques than the fifty-odd still standing.
Somapura Mahavihara — 177 monastic cells at Paharpur, World Heritage since 1985.
Saint Martin's Island — the country's only coral island, protected since 2022.

Two figures we cut: the Sundarbans tiger count, where two articles offer six irreconcilable numbers, and the familiar "700 rivers" — the 57 trans-boundary rivers is the sourced one.

Were you told Cox's Bazar was the longest? Who told you?
""",
    ["bangladesh", "sundarbans", "coxsbazar", "bagerhat", "gangesdelta", "paharpur",
     "southasia", "worldfacts", "travelinspo", "earthbynumbers"],
)

spotlight(
    "spot-bosnia",
    "Bosnia has<br>three presidents<br>at the same<br>time.",
    "The chairmanship moves between them every eight months.",
    [["Capital", "Sarajevo"],
     ["Land area", "51,209 km²"],
     ["Sovereign neighbours", "3"],
     ["Coastline", "20 km"],
     ["Currency", "Convertible mark (BAM)"]],
    "Three reasons",
    [{"name": "A presidency of three",
      "note": "One Bosniak, one Croat, one Serb, each elected for four years. The "
              "chairmanship rotates every eight months, starting with whoever polled "
              "highest."},
     {"name": "Stari Most",
      "note": "Finished in 1566, shelled to pieces on 9 November 1993, reopened 23 July "
              "2004. World Heritage since 2005, and about 30 m across."},
     {"name": "Twenty kilometres of coast",
      "note": "Neum is the only town on it, which makes it the country's whole access to "
              "the Adriatic. Croatian peninsulas wrap around it."}],
    {"title": "Sarajevo has a mosque, a Catholic church, an Orthodox church and a synagogue in one neighbourhood.",
     "sub": "Wikipedia states it plainly, and notes the city is sometimes called the "
            "Jerusalem of Europe. The National Museum holds the Sarajevo Haggadah, issued "
            "in Barcelona around 1350 and described as the oldest Sephardic Jewish document "
            "in the world, saved by a librarian who smuggled it out of the city.",
     "source": "Sarajevo. " + WIKI,
     "size": "h-sm"},
    "Three places",
    [{"name": "Mostar",
      "note": "The bridge, and a diving competition held every summer since 1968. The span "
              "and height are given two ways in one article, so about 30 m is as far as we "
              "will go."},
     {"name": "Una National Park",
      "note": "350 km² plus a 198 km² buffer, established in 2008. Štrbački buk drops 25 m "
              "on the border with Croatia."},
     {"name": "Trebević",
      "note": "The 1984 Olympic bobsleigh track, 1,300 m of it, used as an artillery "
              "position during the siege. Fighting holes are still drilled into one of the "
              "last turns."}],
    """
Bosnia and Herzegovina has three presidents at the same time.

The chairmanship moves between them every eight months. The Presidency is a three-member body — one Bosniak, one Croat, one Serb — with the first two elected from the Federation and the third from Republika Srpska. Each serves four years, two consecutive terms at most, and the chairmanship rotates every eight months beginning with whoever polled highest.

BOSNIA BY NUMBERS
Capital — Sarajevo
Land area — 51,209 km²
Sovereign neighbours — 3
Coastline — 20 km, with one town on it
Stari Most — finished 1566, destroyed 1993, reopened 2004
Convertible mark — 1.95583 to the euro
1984 Winter Olympics — 49 nations
Bjelašnica — 2,067 m, weather station since 1878

The coastline is twenty kilometres long and Neum is the only town on it, which is the country's entire access to the Adriatic. International law gives it a right of passage to open sea through the Croatian waters wrapped around it.

Stari Most's dates are worth having straight: begun 1557, finished 1566 by Mimar Hayruddin, an apprentice of Sinan; shelled to collapse on 9 November 1993; reopened 23 July 2004; World Heritage the year after. The diving competition off it has run every summer since 1968.

The currency is a small piece of economic history. The convertible mark was created under the Dayton Agreement and introduced on 22 June 1998, pegged one-to-one to the German mark. When the euro replaced the mark, the peg came too — which is why one euro is still exactly 1.95583 convertible marks, the German mark's old rate preserved in another country's money.

WHERE TO GO
Mostar — the bridge, the divers, and the old town around both.
Una National Park — 350 km², with Štrbački buk dropping 25 m.
Trebević — 1,300 m of derelict Olympic bobsleigh track above the city.

One claim we had to correct on ourselves: Sarajevo did not have Europe's first electric tram. It had Europe's first full-time tram line, from 1885, horse-drawn. Electrification came in 1895.

Three presidents, eight months each. Would that work anywhere else?
""",
    ["bosnia", "sarajevo", "mostar", "starimost", "neum", "unanationalpark",
     "balkans", "worldfacts", "travelinspo", "earthbynumbers"],
)


# ══════════════════════════════════════════════ TOP 5s ════════

top5(
    "top5-mosques",
    "The Blue Mosque<br>is a queue<br>with a dome.",
    "Five mosques worth the detour. Opinion, not fact.",
    [
        ("Jameh Mosque of Isfahan", "Isfahan, Iran",
         "Twelve centuries of building in one courtyard, every dynasty adding a room and "
         "arguing with the last one in brick. The best architecture lesson on Earth and "
         "almost nobody queues for it.", ""),
        ("Wazir Khan Mosque", "Lahore, Pakistan",
         "Tilework so dense it reads as textile rather than building, down a bazaar lane "
         "with no view of it until you are inside the gate. Tiny, and better for it.", ""),
        ("Mezquita", "Córdoba, Spain",
         "A forest of double-tiered arches with a cathedral dropped into the middle of it in "
         "the 16th century. The intrusion is part of the point now, however much that "
         "annoys everyone.", ""),
        ("Sheikh Lotfollah", "Isfahan, Iran",
         "A dome that goes gold then pink as the light moves, over a prayer hall with no "
         "minaret and no crowd. Built as a private mosque and it still feels like one.", ""),
        ("Sultan Qaboos Grand Mosque", "Muscat, Oman",
         "The only modern one here that earns it. Restrained where the Gulf's others shout, "
         "and the one place on this list that makes non-Muslim visitors genuinely "
         "welcome.", ""),
    ],
    """
The Blue Mosque is a queue with a dome.

It is a great building that you will experience as a shuffling line, a bag check and a roped-off carpet, surrounded by people photographing the ceiling because there is nothing else to do. Istanbul deserves better than being a single stop, and mosque architecture deserves better than being one Instagram interior.

Five that are worth the detour:

01 JAMEH MOSQUE OF ISFAHAN, Iran — twelve centuries of construction around one courtyard, each dynasty adding a hall and quietly contradicting the previous one. If you only see one piece of Islamic architecture in your life, see this instead of the famous ones.

02 WAZIR KHAN MOSQUE, Lahore — tilework so fine and so dense it stops reading as architecture and starts reading as cloth. It is down a lane in the walled city with no grand approach, and it is small.

03 MEZQUITA, Córdoba — the arcade of double arches, with a cathedral cut into the centre of it in the 1500s. Purists have been furious for five hundred years. The collision is now the most interesting thing about the building.

04 SHEIKH LOTFOLLAH, Isfahan — no minaret, no crowd, and a dome that changes colour through the day. Built for a court rather than a city, and it has kept that scale.

05 SULTAN QABOOS GRAND MOSQUE, Muscat — the only recent building here that justifies itself. Where the Gulf's other grand mosques compete on size, this one is quiet, and it actually wants visitors.

This is opinion. It is a list of buildings, which means it is taste wearing a ranking's clothes.

Which one did we get wrong — and go on, defend the Blue Mosque.
""",
    ["mosque", "islamicarchitecture", "isfahan", "lahore", "cordoba", "muscat",
     "wazirkhanmosque", "architecture", "travelinspo", "earthbynumbers"],
)

top5(
    "top5-salt-flats",
    "Uyuni is a car<br>park with a<br>reflection.",
    "Five salt flats that are not a photo queue. Opinion, not fact.",
    [
        ("Chott el Djerid", "Tozeur, Tunisia",
         "A crust that cracks into plates the size of tables, with mirages that genuinely "
         "fool you. A road runs straight across it and there is nobody on it.", ""),
        ("Makgadikgadi", "Botswana",
         "Pans so flat and empty the horizon curves, and in the wet they fill and bring "
         "flamingos and zebra. Two landscapes in one place, six months apart.", ""),
        ("Salinas Grandes", "Jujuy and Salta, Argentina",
         "The one next door to Uyuni's hype, at altitude, with salt-cutters still working "
         "it by hand in blocks. Same light, a fraction of the traffic.", ""),
        ("Bonneville Salt Flats", "Utah, United States",
         "A hard white plain built for going fast in a straight line, and it has been used "
         "for exactly that for a century. Industrial, not pretty, and unforgettable.", ""),
        ("Lake Assal", "Afar, Djibouti",
         "Salt, basalt and turquoise water in the hottest place anyone lives. The least "
         "comfortable entry here and the one you will still be describing years later.", ""),
    ],
    """
Uyuni is a car park with a reflection.

The world's most photographed salt flat is now a day-trip conveyor: the same 4x4 convoy, the same train cemetery, the same hour at the same puddle while nine other groups do perspective jokes behind you. The flat is extraordinary. The experience of it has been industrialised.

Five that have not been:

01 CHOTT EL DJERID, Tunisia — a salt crust that breaks into plates the size of dining tables, with real mirages, and a causeway road across it that you will have largely to yourself.

02 MAKGADIKGADI, Botswana — pans flat enough that the horizon bends. Dry, it is the emptiest place you will stand in; wet, it fills and brings flamingos. Go twice.

03 SALINAS GRANDES, Argentina — high-altitude salt directly across the Andes from Uyuni's queue, still being cut by hand into blocks. The same light, a tenth of the people.

04 BONNEVILLE, Utah — not beautiful. A hard white plain that exists in the public imagination because people drive cars across it very fast, which they have done for a century. Worth going for what it means rather than how it looks.

05 LAKE ASSAL, Djibouti — salt pans against black basalt and improbably blue water, in the Afar, in heat that is difficult to describe. The least pleasant trip on this list and the one that sticks.

This is opinion. Salt flats are all, in the end, flat and salty, and which one moves you is entirely about what else is happening around it.

Tell us which one we are wrong about. And if Uyuni did it for you, say so.
""",
    ["saltflats", "chotteldjerid", "makgadikgadi", "salinasgrandes", "bonneville",
     "lakeassal", "desert", "offthebeatenpath", "travelinspo", "earthbynumbers"],
)

top5(
    "top5-botanical-gardens",
    "Kew is a<br>glasshouse with<br>a gift shop.",
    "Five botanical gardens worth a day. Opinion, not fact.",
    [
        ("Kirstenbosch", "Cape Town, South Africa",
         "Grown on the back of Table Mountain and planted almost entirely with things that "
         "were already there. The only garden here where the setting and the collection are "
         "the same thing.", ""),
        ("Peradeniya", "Kandy, Sri Lanka",
         "A river loop filled with avenues of palms and a fig that covers a lawn on its own. "
         "Colonial in origin and thoroughly reclaimed.", ""),
        ("Jardín Etnobotánico", "Oaxaca, Mexico",
         "Only by guided tour, only at set times, and worth arranging your week around. "
         "Every plant is there because people used it, and the guide tells you how.", ""),
        ("Jardim Botânico", "Rio de Janeiro, Brazil",
         "Imperial palms down the main allée, Atlantic forest closing in behind, and "
         "marmosets treating the whole thing as theirs. A working garden in a living "
         "forest.", ""),
        ("Singapore Botanic Gardens", "Singapore",
         "The one that proves a city garden can be serious science and still be where "
         "people eat their lunch. The rainforest patch inside it predates the city.", ""),
    ],
    """
Kew is a glasshouse with a gift shop.

That is unfair and we will stand by it anyway. Kew is one of the great scientific institutions on Earth, and a visit to it is a paid walk between heritage structures with a queue for the Palm House. Botanical gardens are at their best when the place they are in is doing half the work, and in west London it is not.

Five that are worth a whole day:

01 KIRSTENBOSCH, Cape Town — planted on the eastern slope of Table Mountain, almost entirely with South African species, so the garden and the mountain behind it are continuous. Nothing else on this list manages that.

02 PERADENIYA, Kandy — inside a loop of the Mahaweli, with palm avenues you walk down like corridors and a single fig spreading across its own lawn. Begun under the British and now entirely Sri Lankan.

03 JARDÍN ETNOBOTÁNICO, Oaxaca — guided tours only, at fixed times, in a former convent. Every plant is there because somebody used it for something, and you leave understanding the valley.

04 JARDIM BOTÂNICO, Rio — imperial palms, Atlantic forest pressing in at the edges, marmosets overhead. A serious herbarium that happens to sit in a rainforest.

05 SINGAPORE BOTANIC GARDENS — the argument against our own premise, and it wins. Free, central, scientifically serious, full of people on their lunch break, with a patch of primary rainforest older than the city inside it.

This is opinion, and gardens are the most personal thing on Earth to rank.

Which one would you put first? And if you love Kew, tell us why we are wrong.
""",
    ["botanicalgardens", "kirstenbosch", "peradeniya", "oaxaca", "jardimbotanico",
     "singaporebotanicgardens", "plants", "gardens", "travelinspo", "earthbynumbers"],
)

top5(
    "top5-hill-stations",
    "Shimla is a<br>traffic jam<br>at altitude.",
    "Five hill stations that still work. Opinion, not fact.",
    [
        ("Munnar", "Kerala, India",
         "Tea on every slope in every direction, in a part of India that was never really "
         "about escaping the heat for the British. Cardamom hills behind, and rain you "
         "should plan around.", ""),
        ("Nuwara Eliya", "Sri Lanka",
         "Mock-Tudor hotels and a racecourse at altitude, which is absurd, and the tea "
         "country around it is the best train ride in Asia.", ""),
        ("Đà Lạt", "Lâm Đồng, Vietnam",
         "Built by the French to escape Saigon and now a Vietnamese holiday town with "
         "flower farms, pine forest and a genuinely odd architectural streak.", ""),
        ("Ziro Valley", "Arunachal Pradesh, India",
         "Apatani rice-and-fish terraces in a flat valley ringed by pine ridges. Needs a "
         "permit, which is exactly why it is still like this.", ""),
        ("Cameron Highlands", "Pahang, Malaysia",
         "Tea, strawberries and mossy forest a few hours from Kuala Lumpur. The most "
         "developed entry here, and the jungle trails above the plantations redeem it.", ""),
    ],
    """
Shimla is a traffic jam at altitude.

The original hill station has become a hill city: the Mall crowded, the ridge built out, and the road up queued bumper to bumper through the season. The point of a hill station was to leave the crowd behind. Shimla is now the crowd, at 2,000 metres.

Five that still do the job:

01 MUNNAR, Kerala — tea on every visible slope, cardamom hills behind it, and a landscape that is worth the trip rather than just cooler than the plains. Check the monsoon before you book.

02 NUWARA ELIYA, Sri Lanka — a racecourse and mock-Tudor hotels at altitude in the tropics, which is ridiculous and charming, and the train in through the tea estates is the best rail journey in Asia.

03 ĐÀ LẠT, Vietnam — built by the French to get out of Saigon, and now thoroughly a Vietnamese holiday town. Pine forest, flower farms, and some of the strangest buildings in the country.

04 ZIRO VALLEY, Arunachal Pradesh — Apatani terraces growing rice and fish in the same paddies, in a flat-bottomed valley ringed by pine. You need a permit to go, which is the whole reason it is still worth going.

05 CAMERON HIGHLANDS, Malaysia — the most built-up entry here, saved by the mossy forest trails above the tea. Easy to reach from Kuala Lumpur, which is both the appeal and the problem.

This is opinion. Hill stations are nostalgia with a view, and your nostalgia is not ours.

Which hill station still works for you? And defend Shimla if you can.
""",
    ["hillstation", "munnar", "nuwaraeliya", "dalat", "zirovalley", "cameronhighlands",
     "teacountry", "mountains", "travelinspo", "earthbynumbers"],
)

top5(
    "top5-whale-watching",
    "Reykjavík<br>harbour is the<br>worst base in<br>Iceland.",
    "Five places to actually see whales. Opinion, not fact.",
    [
        ("Península Valdés", "Chubut, Argentina",
         "Southern right whales calving in a sheltered gulf, close enough to watch from the "
         "shore without a boat at all. Orcas intentionally beach themselves here to hunt.",
         ""),
        ("Laguna San Ignacio", "Baja California Sur, Mexico",
         "Grey whales that approach the boats themselves, in a lagoon where the rules keep "
         "the number of boats down. The one place where the animal decides.", ""),
        ("Kaikōura", "New Zealand",
         "A submarine canyon close inshore means resident sperm whales year-round and a "
         "short run out to them. Dusky dolphins in the hundreds as a bonus.", ""),
        ("Azores", "Pico and Faial, Portugal",
         "Lookouts on the cliffs spot from land and radio the boats, a method inherited from "
         "whaling. Sperm whales resident, blues and fins passing through in spring.", ""),
        ("Skjálfandi Bay", "Húsavík, Iceland",
         "The Icelandic answer, four hours north of the one everyone books. Humpbacks in a "
         "shallow bay, and blue whales if the summer is kind.", ""),
    ],
    """
Reykjavík harbour is the worst place in Iceland to look for a whale.

It is also where most people book, because it is where they already are. You get a long motor out of a busy bay, a thin chance, and a refund voucher for another sailing you will not have time to take. Iceland is a superb place to see whales. The capital is not the place to leave from.

Five places to actually see them:

01 PENÍNSULA VALDÉS, Argentina — southern right whales come into sheltered gulfs to calve, close enough to watch from the cliffs without a boat. The orcas here deliberately strand themselves on the beach to take sea lions, which is behaviour recorded almost nowhere else.

02 LAGUNA SAN IGNACIO, Mexico — grey whales approach the boats on their own initiative, in a lagoon where boat numbers are capped. The only entry on this list where the whale is making the decision.

03 KAIKŌURA, New Zealand — a deep submarine canyon runs in close to shore, which means resident sperm whales all year and a short boat ride rather than a long one. Dusky dolphins arrive in the hundreds.

04 AZORES — the spotters still work from clifftop lookouts and radio the boats, a technique carried over directly from the whaling era. Resident sperm whales, with blue and fin whales passing in spring.

05 SKJÁLFANDI BAY, Húsavík — the Iceland trip worth taking, four hours north of the one everyone books. A shallow bay, humpbacks close in, and blue whales in a good summer.

This is opinion, and it is also animals, so nothing here is a guarantee. Anyone promising you a sighting is selling something.

Where have you actually seen one? And tell us if Reykjavík came good for you.
""",
    ["whalewatching", "peninsulavaldes", "lagunasanignacio", "kaikoura", "azores",
     "husavik", "wildlife", "oceanlife", "travelinspo", "earthbynumbers"],
)


def main():
    OUT.mkdir(exist_ok=True)
    for p in POSTS:
        (OUT / f"{p['slug']}.json").write_text(
            json.dumps(p, indent=2, ensure_ascii=False))
    print(f"wrote {len(POSTS)} posts")
    for p in POSTS:
        print(f"  {p['slug']:24s} {p['kind']:9s} {len(p['slides'])} slides  "
              f"{len(p['caption'])} caption chars  {len(p['tags'])} tags")


if __name__ == "__main__":
    main()
