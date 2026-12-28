# -*- coding: utf-8 -*-
"""Content for destination archives and static pages of Morocco Digital Guides."""
import html

esc = html.escape

# ---------------------------------------------------------------- destinations
DESTINATIONS = [
dict(
slug="marrakech", name="Marrakech", place_name="Marrakech, Morocco", region="Marrakech-Safi",
teaser="Souks, palaces, gardens and the theatre of Jemaa el-Fnaa.",
tagline="The Red City: a living medina at the foot of the High Atlas, and the gateway to southern Morocco.",
seo_title="Marrakech Travel Guide: Highlights, Areas & Planning",
seo_desc="Plan a trip to Marrakech: medina highlights, souks, gardens, where to stay and day trips, plus every Morocco Digital Guides article about the Red City.",
card_image="marrakech-koutoubia-sunset", hero_image="marrakech-koutoubia-sunset",
facts=[("Region", "Marrakech-Safi"), ("Best for", "Souks, palaces, riads and day trips"), ("Best time", "March–May and September–November"), ("Getting there", "Marrakech Menara Airport; trains from Casablanca, Rabat and Fes")],
intro_title="Why visit Marrakech",
intro="""<p>Marrakech was founded in the late eleventh century by the Almoravids and has been one of Morocco's great political and commercial centres ever since. The ochre walls of its medina, a UNESCO World Heritage Site since 1985, enclose palaces, madrasas, mosques and a dense network of souks, while the twentieth-century districts of Gueliz and Hivernage add cafés, galleries and gardens.</p>
<p>The city is also the most practical base in southern Morocco. The High Atlas begins less than an hour away, the road over the Tizi n'Tichka pass leads to Aït Benhaddou and the Sahara, and the Atlantic port of Essaouira is a few hours west. Our <a href="/articles/marrakech-travel-guide/">complete Marrakech travel guide</a> covers sights, neighbourhoods and practical tips in depth.</p>""",
highlights=[("Jemaa el-Fnaa.", "The great square comes alive from late afternoon with musicians, storytellers and evening food stalls."),
            ("Medina monuments.", "The Koutoubia minaret, Bahia Palace, Ben Youssef Madrasa and the Saadian Tombs."),
            ("The souks.", "Covered lanes of leatherworkers, metalworkers, dyers, spice sellers and carpet dealers."),
            ("Gardens.", "Jardin Majorelle, the Menara and the Agdal offer shade and calm outside the busy medina."),
            ("Day trips.", "The Ourika Valley, Imlil, the Agafay stone desert and Essaouira are all within reach.")],
plan_links=[("The ultimate guide to visiting Marrakech", "/articles/marrakech-travel-guide/"),
            ("Where to stay: riads vs hotels", "/travel-tips/#accommodation"),
            ("Getting around Morocco", "/travel-tips/#transportation"),
            ("Atlas Mountains day trips", "/destinations/atlas-mountains/"),
            ("Moroccan food to try", "/culture/#cuisine")],
),
dict(
slug="fes", name="Fes", place_name="Fes, Morocco", region="Fès-Meknès",
teaser="Morocco's oldest imperial city and its medieval medina.",
tagline="Founded in 789, Fes is Morocco's spiritual and artisanal heart, with one of the world's great medieval medinas.",
seo_title="Fes Travel Guide: Medina, Madrasas & Tanneries",
seo_desc="Discover Fes: the history and highlights of the Fes el-Bali medina, its madrasas and tanneries, Fes el-Jdid, day trips and practical tips for visitors.",
card_image="fes-historic-city-panorama", hero_image="fes-historic-city-panorama",
facts=[("Region", "Fès-Meknès"), ("Best for", "History, crafts and a medieval medina"), ("Best time", "March–May and September–November"), ("Getting there", "Fes–Saïss Airport; trains from Rabat, Casablanca, Tangier and Marrakech")],
intro_title="Why visit Fes",
intro="""<p>Fes was founded by Idris I in 789 and became the capital of several dynasties. Its old city, Fes el-Bali, was inscribed as a UNESCO World Heritage Site in 1981 and remains astonishingly intact: a car-free labyrinth of lanes where goods still travel by mule and hand cart, and where artisans work leather, brass, wood and clay much as they have for centuries.</p>
<p>The Marinid dynasty added the royal quarter of Fes el-Jdid in the thirteenth century, along with the richly decorated madrasas that are among the finest buildings in Morocco. For a step-by-step approach to the medina, read our guide to <a href="/articles/fes-medina-guide/">discovering the historic medina of Fes</a>.</p>""",
highlights=[("Fes el-Bali.", "The old walled city, entered through the blue-tiled Bab Bou Jeloud."),
            ("Madrasas.", "Bou Inania and Al-Attarine showcase Marinid carved cedar, stucco and zellige."),
            ("Chouara tannery.", "Hides dyed by hand in stone vats, seen from surrounding terraces."),
            ("Fes el-Jdid and the Mellah.", "The Marinid royal city, the former Jewish quarter and the palace gates."),
            ("Day trips.", "Meknes, Volubilis and Moulay Idriss Zerhoun are an easy day away.")],
plan_links=[("Discovering the historic medina of Fes", "/articles/fes-medina-guide/"),
            ("Moroccan crafts and architecture", "/culture/#crafts"),
            ("From Fes to the Sahara", "/articles/sahara-desert-morocco-guide/"),
            ("Trains and coaches in Morocco", "/travel-tips/#transportation"),
            ("Chefchaouen, a few hours north", "/destinations/chefchaouen/")],
),
dict(
slug="chefchaouen", name="Chefchaouen", place_name="Chefchaouen, Morocco", region="Tanger-Tétouan-Al Hoceïma",
teaser="Blue-washed lanes in the folds of the Rif mountains.",
tagline="A blue mountain town in the Rif, made for slow mornings, photography and walks in the hills.",
seo_title="Chefchaouen Travel Guide: The Blue City of Morocco",
seo_desc="Plan a visit to Chefchaouen, Morocco's blue city in the Rif mountains: what to see, hikes nearby, how to get there and how long to stay.",
card_image="chefchaouen-blue-city-panorama", hero_image="chefchaouen-blue-city-panorama",
facts=[("Region", "Tanger-Tétouan-Al Hoceïma"), ("Best for", "Blue lanes, mountain walks and slow travel"), ("Best time", "April–June and September–October"), ("Getting there", "Coach or grand taxi from Fes, Tangier or Tetouan; no railway")],
intro_title="Why visit Chefchaouen",
intro="""<p>Chefchaouen was founded in 1471 by Moulay Ali ben Rachid as a fortress in the Rif mountains. Today it is known around the world for the shades of blue that cover its houses, stairways and doorways; explanations for the tradition vary, and the town has embraced it as part of its identity.</p>
<p>Beyond the photographs, Chefchaouen is a relaxed place to slow down between the bigger cities. The surrounding mountains, including Talassemtane National Park, offer walks to viewpoints, villages and waterfalls. It fits naturally into a northern route alongside Fes and Tangier, as shown in our <a href="/articles/best-places-to-visit-in-morocco/">first-time itineraries</a>.</p>""",
highlights=[("The blue medina.", "Wander the stepped lanes early in the morning, before day-trippers arrive."),
            ("Outa el-Hammam square.", "The main square, overlooked by the Grand Mosque and the restored kasbah."),
            ("Ras el-Maa.", "The spring at the edge of town where the river leaves the mountain."),
            ("Spanish Mosque viewpoint.", "A short uphill walk for sunset views over the town."),
            ("Talassemtane National Park.", "Day hikes to Akchour's waterfalls and the natural rock arch known as God's Bridge.")],
plan_links=[("Best places to visit in Morocco", "/articles/best-places-to-visit-in-morocco/"),
            ("How to plan a trip to Morocco", "/articles/how-to-plan-a-trip-to-morocco/"),
            ("Coaches and grand taxis explained", "/travel-tips/#transportation"),
            ("Fes, the nearest imperial city", "/destinations/fes/")],
),
dict(
slug="sahara-desert", name="Sahara Desert", place_name="Sahara Desert, Morocco", region="Drâa-Tafilalet",
teaser="Golden dunes, desert camps and starry skies.",
tagline="Towering dunes at Merzouga, remote sands at Erg Chigaga and the kasbah route that leads to them.",
seo_title="Sahara Desert Morocco: Merzouga, Erg Chigaga & Desert Trips",
seo_desc="Everything about visiting the Moroccan Sahara: Merzouga and Erg Chebbi, Erg Chigaga, Zagora, desert camps, travel times from Marrakech and Fes, and the best season.",
card_image="merzouga-sand-dunes", hero_image="merzouga-sand-dunes",
facts=[("Region", "Drâa-Tafilalet"), ("Best for", "Dunes, desert camps and stargazing"), ("Best time", "October–April"), ("Getting there", "By road from Marrakech or Fes; airports at Errachidia, Ouarzazate and Zagora")],
intro_title="Visiting the Moroccan Sahara",
intro="""<p>The Moroccan Sahara is more varied than its postcard image. Much of it is stony plateau, and the famous sand seas are concentrated in a few places: Erg Chebbi near Merzouga, Erg Chigaga beyond M'Hamid, and smaller dunes around Zagora. Reaching them is a journey in itself, across the High Atlas or the Middle Atlas and through oases, gorges and kasbah villages.</p>
<p>Most visitors spend one or two nights in a desert camp. Our guide on <a href="/articles/sahara-desert-morocco-guide/">what to know before visiting the Sahara</a> compares the options, explains travel times and covers what to pack and when to go.</p>""",
highlights=[("Erg Chebbi.", "Orange dunes rising to around 150 metres beside the village of Merzouga."),
            ("Erg Chigaga.", "A larger, remote dune field reached by 4x4 from M'Hamid."),
            ("The kasbah route.", "Aït Benhaddou, Ouarzazate and the Dades and Todra gorges on the way south."),
            ("Desert nights.", "Camp dinners, music and some of the darkest skies in Morocco for stargazing."),
            ("Khamlia.", "A village near Merzouga known for its Gnawa music.")],
plan_links=[("What to know before visiting the Sahara", "/articles/sahara-desert-morocco-guide/"),
            ("Desert experiences and activities", "/things-to-do/#desert"),
            ("Best time to visit Morocco", "/travel-tips/#best-time"),
            ("The Atlas Mountains on the way", "/destinations/atlas-mountains/")],
),
dict(
slug="essaouira", name="Essaouira", place_name="Essaouira, Morocco", region="Marrakech-Safi",
teaser="A breezy, walled Atlantic port with a working harbour.",
tagline="Ramparts, a blue-boat harbour and Atlantic winds: Morocco's most relaxed medina.",
seo_title="Essaouira Travel Guide: Medina, Harbour & Beaches",
seo_desc="Discover Essaouira on Morocco's Atlantic coast: its UNESCO-listed medina, fishing port, ramparts, beaches, wind sports and how to get there from Marrakech.",
card_image="essaouira-blue-fishing-boats", hero_image="essaouira-blue-fishing-boats",
facts=[("Region", "Marrakech-Safi"), ("Best for", "A seafront medina, seafood and wind sports"), ("Best time", "Year-round; warmest April–October"), ("Getting there", "Coach or car from Marrakech; Essaouira-Mogador Airport")],
intro_title="Why visit Essaouira",
intro="""<p>Known for centuries as Mogador, Essaouira took its present form in the eighteenth century, when Sultan Mohammed ben Abdallah commissioned a new fortified port. Its medina, inscribed by UNESCO in 2001, is a well-preserved example of a European-influenced military town built into a North African setting.</p>
<p>Compared with Marrakech, Essaouira feels calm and airy. Fishing boats unload in the harbour each day, artists' workshops line the lanes and steady winds make the long beach a centre for kitesurfing and windsurfing. It is a popular addition to the routes in our <a href="/articles/best-places-to-visit-in-morocco/">first-time travel guide</a>.</p>""",
highlights=[("The harbour.", "Blue fishing boats, the morning catch and seafood grilled at stalls nearby."),
            ("Skala de la Ville.", "Seafront ramparts lined with old cannons, ideal at sunset."),
            ("The medina.", "Galleries, thuya-wood workshops and relaxed shopping."),
            ("The beach and wind sports.", "A long bay favoured by kitesurfers and windsurfers."),
            ("Music.", "Essaouira hosts an annual Gnaoua festival celebrating Gnawa music.")],
plan_links=[("Best places to visit in Morocco", "/articles/best-places-to-visit-in-morocco/"),
            ("Coast and surf experiences", "/things-to-do/#coast"),
            ("Day trips from Marrakech", "/articles/marrakech-travel-guide/#day-trips"),
            ("Gnawa and Moroccan music", "/articles/moroccan-culture-traditions-food/#music")],
),
dict(
slug="atlas-mountains", name="Atlas Mountains", place_name="Atlas Mountains, Morocco", region="High, Middle & Anti-Atlas",
teaser="High peaks, Amazigh villages and dramatic mountain roads.",
tagline="From the snow-capped High Atlas to the cedar forests of the Middle Atlas: Morocco's mountain backbone.",
seo_title="Atlas Mountains Morocco: Hiking, Villages & Mountain Roads",
seo_desc="Explore Morocco's Atlas Mountains: Imlil and Toubkal, the Ourika Valley, the Tizi n'Tichka pass, the Middle Atlas cedar forests and the best seasons to visit.",
card_image="atlas-mountains-palm-valley", hero_image="atlas-mountains-palm-valley",
facts=[("Ranges", "High, Middle and Anti-Atlas"), ("Best for", "Hiking, Amazigh villages and mountain roads"), ("Best time", "April–June and September–October"), ("Getting there", "By road from Marrakech to Imlil and Ourika; via Ifrane from Fes")],
intro_title="Exploring the Atlas Mountains",
intro="""<p>The Atlas Mountains run diagonally across Morocco and shape its climate, its roads and its cultures. The High Atlas, visible from Marrakech on clear days, includes Jebel Toubkal, at 4,167 metres the highest peak in North Africa. The Middle Atlas, further north, is a landscape of cedar forests and plateaus, while the Anti-Atlas in the south is known for rugged valleys around Tafraout.</p>
<p>The mountains are home to many Amazigh communities, and staying in a village guesthouse is one of the best ways to experience rural Moroccan life. Most travellers meet the Atlas on a day trip from Marrakech or on the road to the desert, described in our <a href="/articles/sahara-desert-morocco-guide/">Sahara guide</a>.</p>""",
highlights=[("Imlil and Toubkal.", "The main base for High Atlas treks; the Toubkal ascent usually takes two days."),
            ("Ourika Valley.", "A popular day trip from Marrakech, with riverside villages and waterfalls at Setti Fatma."),
            ("Tizi n'Tichka.", "The spectacular pass, at about 2,260 metres, on the road from Marrakech to Ouarzazate."),
            ("Middle Atlas cedars.", "Forests around Ifrane and Azrou, where Barbary macaques are often seen."),
            ("Dades and Todra gorges.", "Dramatic canyons on the southern side of the High Atlas.")],
plan_links=[("Hiking and mountain activities", "/things-to-do/#hiking"),
            ("Best places to visit in Morocco", "/articles/best-places-to-visit-in-morocco/"),
            ("Day trips from Marrakech", "/articles/marrakech-travel-guide/#day-trips"),
            ("When to go: seasons in Morocco", "/travel-tips/#best-time")],
),
]


# ---------------------------------------------------------------- culture page
def page_culture(ART, card, img, credit, figure):
    def block(id_, kicker, title, body, image, alt_caption, reverse=False):
        media = f'<div class="split-media">{img(image, "(max-width: 860px) 100vw, 600px")}</div>'
        text = f'<div><span class="kicker">{kicker}</span><h2 id="{id_}">{title}</h2>{body}<p class="muted" style="font-size:.85rem">{alt_caption} {credit(image)}</p></div>'
        inner = text + media if reverse else media + text
        return f'<section class="section{" section--sand" if reverse else ""}" aria-labelledby="{id_}"><div class="wrap split">{inner}</div></section>'

    main = f"""<div class="wrap page-intro narrow">
<p class="lead">Moroccan culture is a meeting of Amazigh, Arab, Andalusian, African and Mediterranean influences. These five themes are a starting point for understanding what you will see, taste and hear on your travels.</p>
<nav class="filters" aria-label="Culture topics"><a href="#cuisine">Cuisine</a><a href="#architecture">Architecture</a><a href="#traditions">Traditions</a><a href="#history">History</a><a href="#crafts">Arts and crafts</a></nav>
</div>
{block("cuisine", "Food and gastronomy", "Moroccan cuisine",
 '<p>Moroccan cooking is built on slow simmering, warm spices such as cumin, saffron, ginger and cinnamon, and the meeting of sweet and savoury. The tagine, named after its conical clay pot, is the everyday classic; couscous is traditionally the Friday family meal; and harira soup marks the breaking of the fast during Ramadan.</p><p>Meals are often shared from a single dish, eaten with the right hand and a piece of bread. Mint tea, sweet and poured from a height, closes most meals and opens most conversations.</p><a class="text-link" href="/articles/moroccan-culture-traditions-food/#food">Dishes to try and table etiquette</a>',
 "moroccan-lamb-tagine", "Lamb tagine with olives.")}
{block("architecture", "Buildings and design", "Moroccan architecture",
 '<p>Moroccan buildings turn inward. Riads and dars, the traditional townhouses of the medinas, present plain walls to the street and open onto courtyards with fountains or gardens. Religious and royal buildings are decorated with geometric zellige tilework, carved stucco and cedar, while the earthen kasbahs and ksour of the south are built from rammed earth and mud brick.</p><p>Some of the finest interiors open to visitors are the madrasas of Fes and Marrakech, such as Bou Inania and Ben Youssef.</p><a class="text-link" href="/articles/fes-medina-guide/#top-sights">See the madrasas of Fes</a>',
 "moroccan-madrasa-details", "Decorative detail in a Moroccan madrasa.", reverse=True)}
{block("traditions", "Everyday life", "Traditions and customs",
 '<p>Hospitality is central to Moroccan life: guests are offered tea and food, and family ties shape daily routines. Islam sets the rhythm of the day with five calls to prayer, and of the year with Ramadan and the two Eid festivals. The Amazigh New Year, Yennayer, has been an official national holiday since 2024.</p><p>Other traditions travellers often encounter include the weekly hammam, henna for celebrations, Gnawa music and the equestrian displays known as tbourida.</p><a class="text-link" href="/articles/moroccan-culture-traditions-food/#etiquette">Everyday etiquette for visitors</a>',
 "moroccan-tea-ceremony-tafilalet", "Serving mint tea in decorated glasses.")}
{block("history", "Heritage", "A brief history of Morocco",
 '<p>Amazigh peoples have lived in Morocco for millennia; the Roman city of Volubilis, near Meknes, recalls the province of Mauretania Tingitana. Idris I founded the first Moroccan Islamic state in the late eighth century, with Fes as its centre. The Almoravids founded Marrakech in the eleventh century, the Almohads raised the Koutoubia and the Hassan Tower in the twelfth, the Marinids built the madrasas of Fes, and the Saadians left the tombs and palaces of sixteenth-century Marrakech.</p><p>The Alaouite dynasty, which still reigns, came to power in the seventeenth century; Moulay Ismail made Meknes his capital. France and Spain established protectorates in 1912, and Morocco regained independence in 1956.</p><a class="text-link" href="/articles/best-places-to-visit-in-morocco/">Visit Morocco\'s historic sites</a>',
 "kasbah-palm-grove", "A historic kasbah in a southern palm grove.", reverse=True)}
{block("crafts", "Arts and crafts", "Moroccan arts and crafts",
 '<p>Craftsmanship is everywhere in Morocco, and many crafts are still organised by quarter in the medinas. Look for hand-painted ceramics from Fes and Safi, leather from the tanneries of Fes and Marrakech, Amazigh carpets and kilims, brass lanterns, thuya-wood marquetry from Essaouira and tadelakt, a polished lime plaster.</p><p>Buying directly from workshops and cooperatives helps you understand the work involved and supports artisans. Bargaining is customary in the souks.</p><a class="text-link" href="/articles/fes-medina-guide/#crafts">Crafts and shopping in Fes</a>',
 "moroccan-ceramics-display", "Hand-painted Moroccan ceramics.")}
<section class="section" aria-labelledby="culture-reads-h"><div class="wrap">
<div class="section-head"><div><span class="kicker">Read more</span><h2 id="culture-reads-h">Culture articles</h2></div><a class="text-link" href="/blog/">All articles</a></div>
<div class="grid grid-3">{card(ART["moroccan-culture-traditions-food"])}{card(ART["fes-medina-guide"])}{card(ART["marrakech-travel-guide"])}</div>
</div></section>"""
    return dict(title="Moroccan Culture: Cuisine, Architecture, Traditions & Crafts",
                desc="Discover Moroccan culture: cuisine and mint tea, riads and zellige, everyday traditions, a short history of Morocco and its arts and crafts.",
                crumb="Culture", h1="Moroccan culture", kicker="Culture",
                hero_text="Food, architecture, traditions, history and crafts: the living heritage behind every journey through Morocco.",
                hero_image="moroccan-zellige-column", main=main)


# ---------------------------------------------------------------- things to do
def page_things(ART, card, img, credit, figure):
    def act(id_, title, body, image, caption):
        return (f'<section class="section" aria-labelledby="{id_}" style="padding-bottom:0"><div class="wrap two-col">'
                f'<div class="prose"><h2 id="{id_}">{title}</h2>{body}</div>'
                f'<figure style="margin:0">{img(image, "(max-width: 960px) 100vw, 460px")}<figcaption>{caption} {credit(image)}</figcaption></figure>'
                f'</div></section>')

    main = f"""<div class="wrap page-intro narrow">
<p class="lead">From sunrise on the dunes to a cooking class in a riad, these are the experiences that define a trip to Morocco, with links to our detailed guides for each.</p>
<nav class="filters" aria-label="Activity types"><a href="#medinas">Medinas and souks</a><a href="#desert">Desert</a><a href="#hiking">Hiking</a><a href="#coast">Coast</a><a href="#food">Food</a><a href="#wellbeing">Hammam</a><a href="#workshops">Crafts</a></nav>
</div>
{act("medinas", "Explore the medinas and souks",
 '<p>Morocco\'s old walled cities are its most distinctive sight. Spend a morning with a licensed guide to understand the layout, then return alone to browse the souks, sit in a café and watch daily life. Marrakech is the liveliest, Fes the most historic, and Chefchaouen and Essaouira the most relaxed.</p><ul><li><a href="/articles/marrakech-travel-guide/">Marrakech: Jemaa el-Fnaa, palaces and souks</a></li><li><a href="/articles/fes-medina-guide/">Fes: madrasas, tanneries and artisans</a></li><li><a href="/destinations/chefchaouen/">Chefchaouen: the blue medina</a></li></ul>',
 "marrakech-souk-stalls", "A souk in Marrakech.")}
{act("desert", "Sleep under the stars in the Sahara",
 '<p>A camel ride at sunset, dinner in a desert camp and sunrise from the top of a dune are highlights for many travellers. Merzouga is the most accessible dune area; Erg Chigaga is more remote. Allow at least two nights for the round trip from Marrakech, or travel on from Merzouga to Fes.</p><p>Other desert activities include walking in the dunes at dawn, 4x4 excursions, visits to nomad families arranged through respectful operators and stargazing on clear nights.</p><p><a href="/articles/sahara-desert-morocco-guide/">Read our Sahara guide</a></p>',
 "sahara-hiker-dunes", "Walking in the Sahara dunes.")}
{act("hiking", "Hike in the Atlas Mountains",
 '<p>The High Atlas offers everything from gentle valley walks between Amazigh villages to the two-day ascent of Jebel Toubkal, the highest peak in North Africa. Imlil, around an hour and a half from Marrakech by road, is the usual base. Local mountain guides know the trails and can arrange mules and guesthouse stays.</p><p>In winter, snow covers the higher trails and specialist equipment is needed; spring and autumn are the most comfortable seasons.</p><p><a href="/destinations/atlas-mountains/">Explore the Atlas Mountains</a></p>',
 "atlas-tea-view-tachdirt", "Mint tea with a view of the High Atlas.")}
{act("coast", "Relax on the Atlantic coast",
 '<p>Essaouira combines a UNESCO-listed medina with a working fishing harbour and a long, windy beach popular with kitesurfers and windsurfers. Further south, the coast around Taghazout and Imsouane is known for surfing. Fresh fish grilled near the port is a must.</p><p><a href="/destinations/essaouira/">Discover Essaouira</a></p>',
 "essaouira-port-fort", "The port of Essaouira.")}
{act("food", "Taste Moroccan food",
 '<p>Cooking classes, often held in riads, usually begin with a visit to the market and end with a shared meal of tagine, salads and bread. Evening food stalls on Jemaa el-Fnaa, neighbourhood bakeries and street snacks such as msemen and sfenj give a taste of everyday eating. Do not leave without trying mint tea, harira and a proper couscous.</p><p><a href="/articles/moroccan-culture-traditions-food/#food">Moroccan dishes to try</a></p>',
 "moroccan-couscous-lamb", "Couscous with lamb and vegetables.")}
{act("wellbeing", "Experience a hammam",
 '<p>The hammam, or steam bath, is a weekly ritual in Morocco. Spa hammams offer a gentle introduction with black soap, a scrub and a massage; neighbourhood hammams are simpler and more local, with separate times or sections for men and women. Bring a change of clothes and plan a relaxed hour afterwards.</p><p><a href="/articles/moroccan-culture-traditions-food/#hammam">More about the hammam</a></p>',
 "ouarzazate-riad-pool-courtyard", "A riad courtyard, the setting of many spa hammams.")}
{act("workshops", "Meet artisans and learn a craft",
 '<p>Many medina workshops welcome visitors, and some offer short classes in pottery, zellige, leatherwork or weaving. Watching artisans at work in the metalworkers\' square in Fes or the dyers\' souk in Marrakech is free; buying from cooperatives supports their work.</p><p><a href="/culture/#crafts">Moroccan arts and crafts</a></p>',
 "moroccan-ceramics-display", "Painted ceramics in a Moroccan market.")}
<section class="section" aria-labelledby="by-dest-h"><div class="wrap narrow">
<span class="kicker">Quick reference</span><h2 id="by-dest-h">Top experiences by destination</h2>
<div class="table-wrap"><table>
<thead><tr><th scope="col">Destination</th><th scope="col">Don't miss</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="/destinations/marrakech/">Marrakech</a></th><td>Jemaa el-Fnaa at dusk, Ben Youssef Madrasa, a riad cooking class</td></tr>
<tr><th scope="row"><a href="/destinations/fes/">Fes</a></th><td>A guided medina walk, Bou Inania Madrasa, Chouara tannery, Marinid Tombs at sunset</td></tr>
<tr><th scope="row"><a href="/destinations/chefchaouen/">Chefchaouen</a></th><td>Early-morning photography, the Spanish Mosque viewpoint, a hike to Akchour</td></tr>
<tr><th scope="row"><a href="/destinations/sahara-desert/">Sahara Desert</a></th><td>Sunset camel ride, a night in a camp, sunrise from the dunes</td></tr>
<tr><th scope="row"><a href="/destinations/essaouira/">Essaouira</a></th><td>The harbour in the morning, the ramparts at sunset, a kitesurf lesson</td></tr>
<tr><th scope="row"><a href="/destinations/atlas-mountains/">Atlas Mountains</a></th><td>A village walk from Imlil, the Tizi n'Tichka drive, a guesthouse night</td></tr>
</tbody></table></div>
</div></section>
<section class="section section--sand" aria-labelledby="things-reads-h"><div class="wrap">
<div class="section-head"><div><span class="kicker">Plan the experience</span><h2 id="things-reads-h">Related guides</h2></div></div>
<div class="grid grid-3">{card(ART["sahara-desert-morocco-guide"])}{card(ART["best-places-to-visit-in-morocco"])}{card(ART["marrakech-travel-guide"])}</div>
</div></section>"""
    return dict(title="Things to Do in Morocco: Experiences & Activities",
                desc="The best things to do in Morocco: explore medinas and souks, sleep in the Sahara, hike the Atlas, relax in Essaouira, take a cooking class and visit a hammam.",
                crumb="Things to Do", h1="Things to do in Morocco", kicker="Experiences",
                hero_text="Medinas, dunes, mountain trails, Atlantic beaches and kitchens: the experiences that make a Moroccan journey memorable.",
                hero_image="rabat-bazaar-textiles", main=main)


# ---------------------------------------------------------------- travel tips
def page_tips(ART, card, img, credit, figure):
    main = f"""<div class="wrap page-intro narrow">
<p class="lead">The essentials for planning a smooth trip to Morocco. For a complete step-by-step checklist, read <a href="/articles/how-to-plan-a-trip-to-morocco/">how to plan a trip to Morocco</a>.</p>
<nav class="filters" aria-label="Travel tip topics"><a href="#transportation">Transportation</a><a href="#accommodation">Accommodation</a><a href="#budget">Budget</a><a href="#best-time">Best time to visit</a><a href="#practical-advice">Practical advice</a></nav>
</div>
<section class="section" style="padding-top:2.5rem"><div class="wrap two-col">
<div class="prose">
<h2 id="transportation">Transportation</h2>
<p>Morocco is easy to travel around once you know which option suits each leg of your journey.</p>
<ul>
<li><strong>Trains (ONCF)</strong> link Tangier, Rabat, Casablanca, Meknes, Fes and Marrakech. The Al Boraq high-speed line runs between Tangier, Rabat and Casablanca.</li>
<li><strong>Coaches</strong> run by CTM and Supratours reach places without a railway, including Chefchaouen, Essaouira, Ouarzazate and Merzouga.</li>
<li><strong>Grand taxis</strong> are shared intercity taxis that leave when full; <strong>petit taxis</strong> work within cities and should use the meter.</li>
<li><strong>Driving</strong> gives freedom in the mountains and the south. Traffic drives on the right; avoid driving into medinas and on mountain roads after dark.</li>
<li><strong>Private drivers and tours</strong> are the most common way to reach the Sahara. See <a href="/articles/sahara-desert-morocco-guide/#getting-there">how to get to the desert</a>.</li>
</ul>
{figure("marrakech-countryside-road-dusk", "Roads outside Marrakech lead quickly into open countryside.")}

<h2 id="accommodation">Accommodation</h2>
<p>Where you sleep is part of the Moroccan experience.</p>
<ul>
<li><strong>Riads and dars</strong> are traditional houses around a courtyard, usually inside the medina, ranging from simple guesthouses to boutique hotels.</li>
<li><strong>Hotels</strong> in the newer districts offer more space, parking and easier taxi access.</li>
<li><strong>Kasbahs</strong> are fortified earthen buildings in the south, some converted into atmospheric hotels.</li>
<li><strong>Mountain guesthouses (gîtes)</strong> in the Atlas offer simple rooms and home cooking.</li>
<li><strong>Desert camps</strong> range from basic tents to comfortable camps with private bathrooms.</li>
</ul>
<div class="callout"><strong>Before you book a riad</strong><p>Ask how to reach it with luggage, since cars cannot enter most medinas, and check whether rooms are heated if you travel in winter.</p></div>

<h2 id="budget">Travel budget</h2>
<p>Morocco can suit modest and generous budgets alike. Prices change, so rather than quote figures we suggest planning by category:</p>
<div class="table-wrap"><table>
<thead><tr><th scope="col">Category</th><th scope="col">How to keep costs down</th><th scope="col">Where it's worth spending</th></tr></thead>
<tbody>
<tr><td>Accommodation</td><td>Guesthouses and simple riads; travel outside peak periods</td><td>A memorable riad or desert camp</td></tr>
<tr><td>Transport</td><td>Trains and national coach companies</td><td>A private driver for the desert route</td></tr>
<tr><td>Food</td><td>Local cafés, food stalls and set lunches</td><td>A cooking class or a special dinner</td></tr>
<tr><td>Sights</td><td>Free walks through medinas and markets</td><td>A licensed guide for your first medina visit</td></tr>
<tr><td>Shopping</td><td>Compare in fixed-price shops before bargaining</td><td>Quality crafts bought directly from artisans</td></tr>
</tbody></table></div>
<p>Carry cash in Moroccan dirhams for medinas and taxis; cards are accepted mainly in hotels, larger restaurants and shops.</p>

<h2 id="best-time">Best time to visit Morocco</h2>
<p><strong>Spring (March to May)</strong> and <strong>autumn (September to November)</strong> are the most comfortable seasons for cities, mountains and the desert. <strong>Summer</strong> is very hot inland and in the Sahara, but pleasant on the Atlantic coast and in the high mountains. <strong>Winter</strong> brings mild, sunny days with cold nights and snow on the High Atlas.</p>
<p>Ramadan moves about eleven days earlier each year. Travelling during the holy month is possible and often rewarding, with quieter days and lively evenings, but some restaurants close during daylight hours.</p>

<h2 id="practical-advice">Practical advice</h2>
<ul>
<li><strong>Entry:</strong> many nationalities can visit visa-free for up to 90 days, but always check current rules for your passport.</li>
<li><strong>Money:</strong> the dirham (MAD) is a closed currency; exchange or withdraw after arrival and keep exchange receipts.</li>
<li><strong>Connectivity:</strong> local SIM cards are sold at airports and shops; bring your passport.</li>
<li><strong>Electricity:</strong> 220 V, type C and E sockets.</li>
<li><strong>Time:</strong> UTC+1 for most of the year, UTC+0 during Ramadan.</li>
<li><strong>Health:</strong> drink bottled or filtered water and take out travel insurance with medical cover.</li>
<li><strong>Safety:</strong> petty theft and pushy touts are the main nuisances; use licensed guides and keep valuables out of sight.</li>
<li><strong>Etiquette:</strong> dress modestly, ask before photographing people and learn a few greetings. Our <a href="/articles/moroccan-culture-traditions-food/#etiquette">culture guide</a> explains the essentials.</li>
<li><strong>Emergency numbers:</strong> police 19, Royal Gendarmerie 177, fire and ambulance 15.</li>
</ul>
</div>
<aside class="aside-box" style="position:sticky;top:96px" aria-labelledby="tips-aside-h">
<h2 id="tips-aside-h">Planning guides</h2>
<ul>
<li><a href="/articles/how-to-plan-a-trip-to-morocco/">How to plan a trip to Morocco</a></li>
<li><a href="/articles/best-places-to-visit-in-morocco/">Best places for first-time travellers</a></li>
<li><a href="/articles/sahara-desert-morocco-guide/">Before visiting the Sahara</a></li>
<li><a href="/articles/moroccan-culture-traditions-food/">Moroccan culture and etiquette</a></li>
<li><a href="/destinations/">All destinations</a></li>
</ul>
</aside>
</div></section>
<section class="section section--sand" aria-labelledby="tips-reads-h"><div class="wrap">
<div class="section-head"><div><span class="kicker">Go deeper</span><h2 id="tips-reads-h">Planning articles</h2></div></div>
<div class="grid grid-3">{card(ART["how-to-plan-a-trip-to-morocco"])}{card(ART["best-places-to-visit-in-morocco"])}{card(ART["sahara-desert-morocco-guide"])}</div>
</div></section>"""
    return dict(title="Morocco Travel Tips: Transport, Accommodation, Budget & Seasons",
                desc="Practical Morocco travel tips: getting around by train, coach and taxi, choosing riads and camps, budgeting, the best time to visit and essential advice.",
                crumb="Travel Tips", h1="Morocco travel tips", kicker="Travel Tips",
                hero_text="Transport, accommodation, budget, seasons and practical advice to help you plan with confidence.",
                hero_image="high-atlas-winding-roads", main=main)


# ---------------------------------------------------------------- about
def page_about(ART, card, img, credit, figure):
    main = f"""<section class="section"><div class="wrap split">
<div>
<span class="kicker">Our mission</span>
<h2>Helping travellers understand Morocco, not just see it</h2>
<p class="lead">Morocco Digital Guides is an independent editorial publication about travel, culture and heritage in Morocco.</p>
<p>We publish destination guides, cultural explainers, itineraries and practical advice for people planning a trip, whether it is their first visit or their fifth. Our aim is to give readers the context behind the sights and honest, usable information for every stage of planning.</p>
<p>We focus exclusively on Morocco: its cities and regions, its food and traditions, its history and the experiences that make travelling here distinctive.</p>
</div>
<div class="split-media">{img("morocco-valley-dusk", "(max-width: 860px) 100vw, 600px")}</div>
</div></section>
<section class="section section--sand"><div class="wrap">
<div class="section-head"><div><span class="kicker">What we cover</span><h2>Our editorial focus</h2></div></div>
<div class="grid grid-3">
<div class="aside-box"><h3>Destinations</h3><p class="mb-0">City and regional guides, from <a href="/destinations/marrakech/">Marrakech</a> and <a href="/destinations/fes/">Fes</a> to the <a href="/destinations/sahara-desert/">Sahara</a> and the <a href="/destinations/atlas-mountains/">Atlas Mountains</a>.</p></div>
<div class="aside-box"><h3>Culture and heritage</h3><p class="mb-0">Food, architecture, traditions, history and crafts, explained for curious visitors. See <a href="/culture/">Moroccan culture</a>.</p></div>
<div class="aside-box"><h3>Practical travel</h3><p class="mb-0">Transport, accommodation, seasons, money and etiquette. See our <a href="/travel-tips/">travel tips</a>.</p></div>
</div></div></section>
<section class="section"><div class="wrap narrow prose">
<h2 id="how-we-work">How we work</h2>
<p>Every article is researched, written and edited by the Morocco Digital Guides editorial team. We rely on official and reputable sources, such as UNESCO, national institutions and transport operators, for facts, dates and practical details, and we link to them so readers can check for themselves.</p>
<ul class="values">
<li><strong>Accuracy.</strong> We check facts before publication and review practical information regularly. Articles show when they were published and when they were last updated.</li>
<li><strong>Independence.</strong> We do not accept payment for favourable coverage. If we ever publish sponsored content or affiliate links, they will be clearly labelled.</li>
<li><strong>Respect.</strong> We write about Moroccan people and places with care, and we encourage responsible travel.</li>
<li><strong>Corrections.</strong> If something is wrong or out of date, we fix it and note significant changes.</li>
</ul>
<p>Read our full <a href="/editorial-policy/">editorial policy</a> for details.</p>
<h2 id="photography">About our photography</h2>
<p>The photographs on this site come from Pexels and are used under the Pexels License. Each image is credited to its photographer, and a full list is kept in our image credits file. We choose images that genuinely show the places described.</p>
<h2 id="get-in-touch">Get in touch</h2>
<p>We welcome corrections, story suggestions and feedback from readers and from people who live in Morocco. <a href="/contact/">Contact the editors</a>.</p>
</div></section>
<section class="section section--sand"><div class="wrap">
<div class="section-head"><div><span class="kicker">Start reading</span><h2>Popular guides</h2></div><a class="text-link" href="/blog/">All articles</a></div>
<div class="grid grid-3">{card(ART["best-places-to-visit-in-morocco"])}{card(ART["marrakech-travel-guide"])}{card(ART["how-to-plan-a-trip-to-morocco"])}</div>
</div></section>"""
    return dict(title="About Morocco Digital Guides",
                desc="About Morocco Digital Guides, an independent editorial publication about Moroccan travel, culture and heritage: our mission, coverage and editorial standards.",
                crumb="About", h1="About Morocco Digital Guides", kicker="About us",
                hero_text="An independent publication dedicated to Moroccan destinations, culture and practical travel.",
                hero_image="atlas-mountains-winding-road", main=main,
                ld=[{"@context": "https://schema.org", "@type": "AboutPage", "name": "About Morocco Digital Guides"}])


# ---------------------------------------------------------------- contact
def page_contact(email):
    main = f"""<section class="section"><div class="wrap two-col">
<div>
<h2>Write to the editors</h2>
<p>Questions about an article, a correction, a story idea or a partnership enquiry: we read every message. Please note that we are an editorial publication, not a travel agency, so we cannot book trips or accommodation.</p>
<form class="form" id="contact-form" data-to="{esc(email)}" action="mailto:{esc(email)}" method="post" enctype="text/plain">
<div class="form-row">
<div><label for="cf-name">Your name</label><input id="cf-name" name="name" type="text" autocomplete="name" required></div>
<div><label for="cf-topic">Topic</label><select id="cf-topic" name="topic"><option>General question</option><option>Correction</option><option>Story suggestion</option><option>Partnership</option><option>Photo credit</option></select></div>
</div>
<div><label for="cf-subject">Subject</label><input id="cf-subject" name="subject" type="text" required></div>
<div><label for="cf-message">Message</label><textarea id="cf-message" name="message" required></textarea>
<p class="hint">This form opens your own e-mail application with your message ready to send. Nothing is stored or sent by this website.</p></div>
<div><button class="btn btn--primary" type="submit">Compose e-mail</button></div>
</form>
</div>
<aside class="aside-box" aria-labelledby="contact-aside-h">
<h2 id="contact-aside-h">Other ways to reach us</h2>
<p>E-mail: <a href="mailto:{esc(email)}">{esc(email)}</a></p>
<h3>Corrections</h3>
<p>Please include the page address and the information you believe is incorrect, with a source if possible. See our <a href="/editorial-policy/">editorial policy</a>.</p>
<h3>Photo credits</h3>
<p>If you are a photographer and believe a credit is missing or wrong, tell us and we will correct it promptly.</p>
<h3>Privacy</h3>
<p class="mb-0">We only use the details you send to reply to you. Read our <a href="/privacy-policy/">privacy policy</a>.</p>
</aside>
</div></section>"""
    return dict(title="Contact Morocco Digital Guides",
                desc="Contact the Morocco Digital Guides editors with questions, corrections, story suggestions or partnership enquiries.",
                crumb="Contact", h1="Contact us", kicker="Contact",
                hero_text="Corrections, ideas and questions are always welcome.",
                hero_image="moroccan-tea-mint-leaves", main=main,
                ld=[{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Morocco Digital Guides"}])


# ---------------------------------------------------------------- legal & policy
def _legal(main_html):
    return f'<section class="section"><div class="wrap narrow prose">{main_html}</div></section>'


def page_editorial(email):
    main = _legal(f"""
<p class="lead">This policy explains how Morocco Digital Guides researches, writes, updates and corrects its content.</p>
<h2 id="purpose">Our purpose</h2>
<p>We publish independent, practical and accurate information about travel, culture and heritage in Morocco. Our content is written to help readers plan and understand their trip, not to promote particular businesses.</p>
<h2 id="research">Research and sources</h2>
<ul>
<li>We base factual statements, such as dates, historical events and heritage listings, on reputable sources including UNESCO, Moroccan national institutions, official tourism bodies and transport operators.</li>
<li>Where it helps readers, we link to the primary source so the information can be checked.</li>
<li>We do not invent statistics, quotations, reviews or personal experiences.</li>
<li>Practical details that change often, such as prices, timetables, opening hours and entry rules, are described in general terms and readers are encouraged to confirm them before travelling.</li>
</ul>
<h2 id="independence">Independence and commercial relationships</h2>
<p>We do not accept payment in exchange for favourable coverage. Should we publish sponsored content or use affiliate links in future, they will be clearly labelled on the page where they appear, and they will not influence our editorial judgement.</p>
<h2 id="updates">Updates</h2>
<p>Articles display their publication date and, when they have been meaningfully revised, an updated date. We review practical guides regularly.</p>
<h2 id="corrections">Corrections</h2>
<p>If we make a factual error, we correct it as quickly as possible. Significant corrections are noted at the end of the article. To report an error, e-mail <a href="mailto:{esc(email)}">{esc(email)}</a> with the page address and details.</p>
<h2 id="images">Images</h2>
<p>We use photographs that accurately represent the places and subjects described. Images are sourced from Pexels under the Pexels License and credited to their photographers. We do not present images of one place as another.</p>
<h2 id="respect">Respectful coverage</h2>
<p>We write about Moroccan people, communities and traditions with respect, avoid stereotypes, and encourage responsible travel practices, including animal welfare and environmental care.</p>
""")
    return dict(title="Editorial Policy", desc="How Morocco Digital Guides researches, writes, updates and corrects its travel and culture content, and how we stay independent.",
                crumb="Editorial Policy", h1="Editorial policy", hero_text="Our standards for accuracy, independence and corrections.", main=main)


def page_privacy(email, date):
    from datetime import date as _d
    pretty = _d.fromisoformat(date).strftime("%-d %B %Y")
    main = _legal(f"""
<p class="lead">Last updated: {pretty}. This policy explains what information is processed when you visit Morocco Digital Guides.</p>
<h2 id="summary">Summary</h2>
<p>This is a static website. We do not use cookies, analytics, advertising trackers or social media widgets, and we do not ask you to create an account or subscribe to anything on the site.</p>
<h2 id="hosting">Hosting</h2>
<p>The website is hosted on GitHub Pages, a service provided by GitHub, Inc. When you visit any website, your browser sends technical information such as your IP address and browser type to the server. GitHub may process this information to deliver the site and keep it secure. Please see the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener" target="_blank">GitHub General Privacy Statement</a> for details.</p>
<h2 id="fonts">Fonts and external resources</h2>
<p>Our fonts and images are served from this website itself, so loading a page does not send requests to font or image providers. Links to other websites, such as share buttons and sources, only contact those websites if you choose to click them.</p>
<h2 id="contact-form">Contact form and e-mail</h2>
<p>The contact form does not send data to us or store it on the website. It opens your own e-mail application with a message you can review before sending. If you e-mail us, we use your name, address and message only to reply, and we do not share them with third parties.</p>
<h2 id="newsletter">Newsletter</h2>
<p>We do not currently run a newsletter or collect e-mail addresses on the site. If we introduce one, we will update this policy first and ask for your explicit consent.</p>
<h2 id="rights">Your rights</h2>
<p>Depending on where you live, you may have the right to access, correct or delete personal data we hold about you, such as e-mails you have sent us. Contact <a href="mailto:{esc(email)}">{esc(email)}</a> to make a request.</p>
<h2 id="changes">Changes to this policy</h2>
<p>We will post any changes on this page and update the date above.</p>
""")
    return dict(title="Privacy Policy", desc="Privacy policy for Morocco Digital Guides: no cookies, no tracking and no data collection forms on this static website.",
                crumb="Privacy Policy", h1="Privacy policy", hero_text="Simple and transparent: no cookies, no tracking.", main=main)


def page_terms(email, date):
    from datetime import date as _d
    pretty = _d.fromisoformat(date).strftime("%-d %B %Y")
    main = _legal(f"""
<p class="lead">Last updated: {pretty}. By using Morocco Digital Guides, you agree to these terms.</p>
<h2 id="information">Information only</h2>
<p>Our content is provided for general information to help you plan travel in Morocco. We work to keep it accurate and up to date, but details such as prices, opening hours, transport schedules and entry requirements change. Always confirm important information with official sources before you travel. Our content is not legal, medical or financial advice.</p>
<h2 id="responsibility">Your responsibility</h2>
<p>You are responsible for your own travel decisions, safety and compliance with local laws. We are not liable for any loss or inconvenience arising from the use of information on this website, to the extent permitted by applicable law.</p>
<h2 id="copyright">Copyright</h2>
<p>The text, design and logo of Morocco Digital Guides are protected by copyright. You may share links to our pages and quote short extracts with attribution and a link. Please do not republish full articles without written permission.</p>
<h2 id="photos">Photographs</h2>
<p>Photographs are the work of their credited photographers and are used under the Pexels License. They are not owned by Morocco Digital Guides; please refer to the original source if you wish to reuse them.</p>
<h2 id="links">External links</h2>
<p>We link to external websites when they are useful to readers. We are not responsible for the content or practices of those websites.</p>
<h2 id="changes">Changes</h2>
<p>We may update these terms from time to time. The current version is always available on this page.</p>
<h2 id="contact">Contact</h2>
<p>Questions about these terms can be sent to <a href="mailto:{esc(email)}">{esc(email)}</a>.</p>
""")
    return dict(title="Terms of Use", desc="Terms of use for Morocco Digital Guides: information-only content, copyright, photo licensing and external links.",
                crumb="Terms of Use", h1="Terms of use", hero_text="The conditions for using this website and its content.", main=main)
