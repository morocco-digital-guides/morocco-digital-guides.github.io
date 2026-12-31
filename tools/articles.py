# -*- coding: utf-8 -*-
"""Article content for Morocco Digital Guides.

Body HTML uses root-relative links (/destinations/...) which the build script
converts to relative links. {{fig:image-name|Caption}} inserts a figure with
a photo credit. Every <h2> must have an id: it feeds the table of contents.
"""

AUTHOR = "Morocco Digital Guides Editorial Team"

ARTICLES = [
# ---------------------------------------------------------------------------
dict(
slug="marrakech-travel-guide",
title="The Ultimate Guide to Visiting Marrakech",
seo_title="Marrakech Travel Guide: What to See, Where to Stay & Tips",
desc="Plan your Marrakech trip with our complete guide: the medina's essential sights, where to stay, how to get around, food to try, day trips and practical tips.",
category="Destination Guide", category_url="/travel-guides/",
image="marrakech-jemaa-el-fnaa",
published="2026-12-02", updated=None,
destinations=["marrakech"],
intro="Marrakech rewards travellers who arrive with a plan and leave room for wandering. This guide covers the sights worth your time, the neighbourhoods to stay in, how to move around the medina and the habits that make a visit smoother.",
key_answer="<p><strong>In short:</strong> give Marrakech at least three full days. Spend one on the medina's monuments (Koutoubia, Bahia Palace, Ben Youssef Madrasa, Saadian Tombs), one on the souks and Jemaa el-Fnaa, and one on the gardens and Gueliz or a day trip to the Atlas foothills. Stay in a riad inside the medina for atmosphere, or in Gueliz for space and easy taxis. Spring and autumn are the most comfortable seasons.</p>",
body="""
<h2 id="why-visit">Why Marrakech belongs on your itinerary</h2>
<p>Founded in the late eleventh century under the Almoravid dynasty, Marrakech gave its name to the whole country in several European languages and remains one of Morocco's great imperial cities. Its walled medina has been a UNESCO World Heritage Site since 1985, and the city still works as a living market town as much as a monument.</p>
<p>For first-time visitors it is also the easiest entry point to Morocco: Marrakech Menara Airport has direct flights from many European cities, the medina is compact enough to explore on foot, and the High Atlas, the Agafay stone desert and the Atlantic coast are all within day-trip range. If you are still deciding where to go, our overview of the <a href="/articles/best-places-to-visit-in-morocco/">best places to visit in Morocco for first-time travellers</a> shows how Marrakech fits into a wider route.</p>

<h2 id="top-sights">Top sights in the medina</h2>
<h3>Jemaa el-Fnaa</h3>
<p>The main square is the heart of the old city. In the morning it is fairly quiet, with orange-juice stalls and a few henna artists; by late afternoon musicians, storytellers and acrobats gather, and at dusk rows of food stalls are set up. UNESCO recognised the square's tradition of oral culture in 2001, which is why it is often described as a living heritage site rather than simply a plaza.</p>
<p>Performers who pose for photos expect a tip, so agree before you raise your camera, or simply watch from one of the café terraces around the edge.</p>
<h3>Koutoubia Mosque</h3>
<p>The twelfth-century Almohad minaret, roughly 77 metres tall including its spire, is the city's main landmark and an easy way to get your bearings. Non-Muslims cannot enter the mosque, but the surrounding gardens are open and are pleasant in the late afternoon light.</p>
<h3>Bahia Palace</h3>
<p>Built in the second half of the nineteenth century for the grand viziers of the time, the Bahia is a sequence of courtyards, painted cedar ceilings and zellige tilework. Arrive at opening time to see the rooms before tour groups fill them.</p>
<h3>Ben Youssef Madrasa</h3>
<p>This former Quranic college, rebuilt in its current form in the sixteenth century under the Saadians, is one of the finest examples of Moroccan decorative art you can visit. Students once lived in the small rooms that surround the central courtyard and its reflecting pool.</p>
{{fig:marrakech-ben-youssef-madrasa|The courtyard of Ben Youssef Madrasa, with carved stucco, cedar wood and zellige tilework.}}
<h3>Saadian Tombs and the Kasbah quarter</h3>
<p>The Saadian Tombs date from the late sixteenth century and were sealed off for centuries before being rediscovered in 1917. Queues are common, so pair them with a walk through the Kasbah quarter and the nearby ruins of El Badi Palace.</p>
<h3>Jardin Majorelle</h3>
<p>Outside the medina walls, the garden created by painter Jacques Majorelle from the 1920s onwards is known for its cobalt-blue villa and cactus collection. Yves Saint Laurent and Pierre Bergé bought it in 1980, and the Musée Yves Saint Laurent next door opened in 2017. Tickets are sold for timed entry, so book ahead in busy seasons.</p>

<div class="table-wrap"><table>
<caption>Marrakech highlights at a glance</caption>
<thead><tr><th scope="col">Sight</th><th scope="col">Area</th><th scope="col">Best time to go</th><th scope="col">Allow</th></tr></thead>
<tbody>
<tr><td>Jemaa el-Fnaa</td><td>Medina centre</td><td>Late afternoon to evening</td><td>1–2 hours</td></tr>
<tr><td>Koutoubia gardens</td><td>Next to Jemaa el-Fnaa</td><td>Late afternoon</td><td>30 minutes</td></tr>
<tr><td>Bahia Palace</td><td>Mellah / Kasbah side</td><td>Opening time</td><td>1 hour</td></tr>
<tr><td>Ben Youssef Madrasa</td><td>Northern medina</td><td>Morning</td><td>45 minutes</td></tr>
<tr><td>Saadian Tombs</td><td>Kasbah quarter</td><td>Opening time</td><td>45 minutes</td></tr>
<tr><td>Jardin Majorelle</td><td>Gueliz side</td><td>First entry slot</td><td>1–1.5 hours</td></tr>
</tbody></table></div>

<h2 id="souks">Shopping in the souks</h2>
<p>North of Jemaa el-Fnaa, the souks spread out in a web of covered lanes, traditionally organised by craft: leather, metalwork, carpets, spices, lanterns and woodwork each have their own quarters. Getting a little lost is part of the experience, but a downloaded offline map helps you find your way back to a landmark.</p>
<ul>
<li><strong>Bargaining is expected</strong> for most handicrafts. Decide what an item is worth to you before asking the price, stay friendly, and feel free to walk away.</li>
<li><strong>Fixed-price shops</strong> and cooperatives are a good way to check what fair prices look like before you negotiate elsewhere.</li>
<li><strong>Be wary of unsolicited guides</strong> who offer to show you the way to a tannery or a "closing" market. A polite but firm "no, thank you" is enough.</li>
</ul>
{{fig:marrakech-souk-stalls|Souk stalls in the Marrakech medina, where many lanes are still grouped by trade.}}

<h2 id="where-to-stay">Where to stay in Marrakech</h2>
<p>Your choice of base shapes the trip more than any single sight.</p>
<ul>
<li><strong>The medina</strong> is the place for a riad: a traditional house built around an inner courtyard, often converted into a small guesthouse. You will be within walking distance of most monuments, but taxis cannot reach every door, so ask your riad to meet you on arrival.</li>
<li><strong>Gueliz and Hivernage</strong>, the twentieth-century districts outside the walls, offer larger hotels, wider streets, cafés and easier taxi access.</li>
<li><strong>The Palmeraie and the outskirts</strong> suit travellers who want a resort with gardens and pools and do not mind driving into town.</li>
</ul>
<p>For more on choosing between riads, hotels and guesthouses across the country, see the accommodation section of our <a href="/travel-tips/#accommodation">Morocco travel tips</a>.</p>

<h2 id="getting-around">Getting there and getting around</h2>
<p>Marrakech Menara Airport (RAK) sits a short drive from the medina. ONCF trains connect Marrakech with Casablanca, Rabat, Tangier and Fes, and long-distance coaches link it with most other cities. Inside the medina you will walk almost everywhere; for longer distances, the beige <em>petit taxis</em> should run on the meter, and if a driver declines, agree the fare before getting in.</p>
<div class="callout"><strong>Good to know</strong><p>Many medina lanes are shared with mopeds, hand carts and donkeys. Keep to one side, and step aside when you hear "balak", which means "watch out".</p></div>

<h2 id="food">What to eat</h2>
<p>Evening food stalls on Jemaa el-Fnaa serve harira soup, grilled meats, snails in broth and fried fish; choose busy stalls where food is cooked to order. Look out for <strong>tanjia</strong>, a Marrakech speciality of meat slow-cooked in a clay urn, and for mint tea served almost everywhere. Our guide to <a href="/articles/moroccan-culture-traditions-food/">Moroccan culture, traditions and food</a> explains the dishes and the etiquette around them.</p>

<h2 id="day-trips">Day trips from Marrakech</h2>
<ul>
<li><strong>The Atlas Mountains:</strong> the Ourika Valley and the village of Imlil, base for hikes towards Toubkal, are classic day trips. See our <a href="/destinations/atlas-mountains/">Atlas Mountains guide</a>.</li>
<li><strong>The Agafay desert:</strong> a stony desert landscape within an hour of the city, popular for sunset dinners and camel rides when there is no time for the Sahara.</li>
<li><strong>Essaouira:</strong> the walled Atlantic port is a long but rewarding day trip and even better overnight. See our <a href="/destinations/essaouira/">Essaouira guide</a>.</li>
<li><strong>Aït Benhaddou and Ouarzazate:</strong> possible in a very long day over the Tizi n'Tichka pass, though they fit more naturally into a multi-day trip towards the <a href="/destinations/sahara-desert/">Sahara</a>.</li>
</ul>

<h2 id="when-to-visit">Best time to visit Marrakech</h2>
<p>Spring (March to May) and autumn (September to November) bring warm days and comfortable evenings. Summer afternoons are often very hot, regularly above 35&nbsp;°C, so plan sightseeing for mornings and evenings. Winter days are usually mild and sunny, but nights can be cold, and many riads are not centrally heated, so pack a warm layer.</p>

<h2 id="faq">Marrakech FAQ</h2>
<div class="faq">
<details><summary>How many days do you need in Marrakech?</summary><p>Three full days let you see the main monuments, explore the souks and gardens, and add a half-day or day trip. Two days cover the highlights at a faster pace.</p></details>
<details><summary>Is Marrakech good for first-time visitors to Morocco?</summary><p>Yes. It has strong air connections, plenty of accommodation and a compact medina. Expect busy streets and persistent sales pitches; a calm, polite manner goes a long way.</p></details>
<details><summary>Do I need a guide for the Marrakech medina?</summary><p>Not necessarily, but an officially licensed guide for a first half-day can help you understand the history and find your bearings. Book through your accommodation or a reputable agency rather than accepting offers on the street.</p></details>
<details><summary>Can non-Muslims visit mosques in Marrakech?</summary><p>Non-Muslims cannot enter working mosques such as the Koutoubia, but they can visit historic religious buildings that are now monuments, such as Ben Youssef Madrasa.</p></details>
</div>

<h2 id="final-thoughts">Ready to plan your days in Marrakech?</h2>
<p>Marrakech is at its best when you balance its headline monuments with slow mornings in a riad courtyard and unplanned walks through the souks. Once you have your base, use the city as a springboard for the mountains, the coast or the desert.</p>
<div class="cta-box"><div><h3>Explore everything we cover on Marrakech</h3><p>Neighbourhoods, highlights and related guides in one place.</p></div><a class="btn btn--primary" href="/destinations/marrakech/">Open the Marrakech guide</a></div>
""",
related=["fes-medina-guide", "best-places-to-visit-in-morocco", "how-to-plan-a-trip-to-morocco"],
external=("UNESCO World Heritage Centre: Medina of Marrakesh", "https://whc.unesco.org/en/list/331/"),
),

# ---------------------------------------------------------------------------
dict(
slug="fes-medina-guide",
title="Discovering the Historic Medina of Fes",
seo_title="Fes Medina Guide: History, Sights, Tanneries & Tips",
desc="A practical guide to the medina of Fes: its history, the madrasas, Chouara tannery and souks worth seeking out, how to navigate Fes el-Bali and where to stay.",
category="Destination Guide", category_url="/travel-guides/",
image="fes-medina-aerial-tanneries",
published="2026-12-05", updated=None,
destinations=["fes"],
intro="Fes el-Bali, the old walled city of Fes, is one of the largest and best-preserved medieval medinas in the Arab world. Here is how to understand it, what to see and how to explore its lanes without feeling overwhelmed.",
key_answer="<p><strong>In short:</strong> allow two full days for Fes. Enter through Bab Bou Jeloud, follow Talaa Kebira down to the Qarawiyyin area, visit Bou Inania and Al-Attarine madrasas, see Chouara tannery from a terrace, and finish with the view from the Marinid Tombs at sunset. Hire a licensed guide for your first morning; the lanes are a maze.</p>",
body="""
<h2 id="history">A short history of Fes</h2>
<p>Fes was founded in 789 by Idris I and expanded by his son Idris II in the early ninth century, making it the oldest of Morocco's imperial cities. Families from Kairouan and from Andalusia settled on either bank of the Fes river, and the city grew into a centre of learning, trade and craftsmanship. In 859 Fatima al-Fihri founded the Qarawiyyin, widely cited as one of the oldest continuously operating institutions of learning in the world.</p>
<p>Under the Marinid dynasty in the thirteenth and fourteenth centuries, Fes reached a golden age: the Marinids built the new royal city of Fes el-Jdid in 1276 and endowed the madrasas that visitors admire today. The old city, Fes el-Bali, was inscribed as a UNESCO World Heritage Site in 1981.</p>

<h2 id="understanding-the-medina">Understanding Fes el-Bali</h2>
<p>The medina is often described as one of the world's largest car-free urban areas. Goods still move by hand cart, mule and donkey, and the lanes follow the slope of the valley down towards the river. Two main arteries help with orientation:</p>
<ul>
<li><strong>Talaa Kebira</strong> runs from Bab Bou Jeloud down to the Qarawiyyin area and passes many of the main sights.</li>
<li><strong>Talaa Seghira</strong> runs roughly parallel and is a useful alternative route back up.</li>
</ul>
<p>When you are lost, which will happen, remember that walking downhill generally leads towards the Qarawiyyin and walking uphill leads back to the gates.</p>

<h2 id="top-sights">The sights not to miss</h2>
<h3>Bab Bou Jeloud</h3>
<p>The most photographed gate in Fes was built in 1913. Its outer face is decorated in blue tiles, the colour associated with Fes, while the inner side is green, the colour of Islam. It is the natural starting point for a first walk.</p>
<h3>Bou Inania Madrasa</h3>
<p>Built between 1350 and 1355 for the Marinid sultan Abu Inan Faris, Bou Inania is one of the few religious buildings in Fes open to non-Muslim visitors. Its carved cedar, stucco and tilework rank among the finest in the country.</p>
<h3>Al-Attarine Madrasa</h3>
<p>Smaller than Bou Inania and completed in the 1320s, Al-Attarine sits beside the spice and perfume market that gives it its name. Its courtyard is a masterclass in Marinid decoration.</p>
{{fig:fes-carved-woodwork-detail|Carved cedar and plaster: the decorative crafts of Fes are still practised in the medina today.}}
<h3>The Qarawiyyin</h3>
<p>The mosque and university are closed to non-Muslims, but you can glimpse the courtyard through the main doorways. Be discreet and avoid photographing worshippers.</p>
<h3>Nejjarine Museum of Wooden Arts and Crafts</h3>
<p>Housed in a restored caravanserai, or funduq, this museum presents Moroccan woodwork, and its rooftop café offers a rare open view in the middle of the medina.</p>
<h3>Chouara tannery</h3>
<p>One of the oldest tanneries in Fes, Chouara is still worked by hand, with hides soaked in rows of stone vats. You view it from the terraces of the surrounding leather shops; entry is usually free with the expectation that you will at least browse, and staff often hand out sprigs of mint to soften the smell.</p>
{{fig:fes-leather-tanneries|Chouara tannery: hides are soaked and dyed in stone vats, a craft Fes has practised for centuries.}}
<h3>Fes el-Jdid, the Mellah and the Royal Palace gates</h3>
<p>The Marinid "new Fes" includes the former Jewish quarter, the Mellah, with its distinctive balconied houses, and the monumental brass doors of the Royal Palace, Dar el-Makhzen. The palace itself is not open to the public.</p>
<h3>Marinid Tombs viewpoint</h3>
<p>The ruined tombs on the hill north of the medina offer the classic panorama of Fes el-Bali, especially at sunset when the calls to prayer echo across the valley.</p>

<div class="table-wrap"><table>
<caption>A two-day plan for Fes</caption>
<thead><tr><th scope="col">When</th><th scope="col">Plan</th></tr></thead>
<tbody>
<tr><td>Day 1 morning</td><td>Bab Bou Jeloud, Bou Inania Madrasa, Talaa Kebira, Al-Attarine Madrasa, Qarawiyyin doorways</td></tr>
<tr><td>Day 1 afternoon</td><td>Nejjarine Museum, Seffarine (metalworkers') square, Chouara tannery</td></tr>
<tr><td>Day 1 sunset</td><td>Marinid Tombs viewpoint</td></tr>
<tr><td>Day 2 morning</td><td>Fes el-Jdid, the Mellah and the Royal Palace gates</td></tr>
<tr><td>Day 2 afternoon</td><td>Craft workshops, a cooking class or a hammam</td></tr>
</tbody></table></div>

<h2 id="crafts">Crafts and shopping</h2>
<p>Fes is known for leather, brass and copperware, embroidered textiles, cedar woodwork and blue-and-white pottery. Around Seffarine square you can hear metalworkers hammering trays and cauldrons. As in Marrakech, bargaining is normal; take your time and compare before you buy. Read more about these traditions in our guide to <a href="/articles/moroccan-culture-traditions-food/">Moroccan culture, traditions and food</a>.</p>

<h2 id="practical-tips">Practical tips for exploring the medina</h2>
<ul>
<li><strong>Hire a licensed guide for your first visit.</strong> Ask your accommodation to arrange an official guide who carries a badge. Agree the duration and whether shop visits are included.</li>
<li><strong>Decline unofficial guides politely.</strong> Young men may offer directions and then ask for payment or steer you to shops.</li>
<li><strong>Carry small change</strong> for snacks, tips and tannery terraces; card payment is not widely accepted in the lanes.</li>
<li><strong>Wear comfortable shoes</strong>: the lanes are steep, uneven and slippery after rain.</li>
<li><strong>Dress modestly</strong>, particularly near religious sites.</li>
</ul>

<h2 id="where-to-stay">Where to stay in Fes</h2>
<p>Staying in a riad or a dar (a traditional townhouse) inside Fes el-Bali gives you early-morning access to quiet lanes and rooftop views. Choose one near Bab Bou Jeloud or another gate if you have heavy luggage. The Ville Nouvelle, the modern district built in the twentieth century, has larger hotels, wider avenues and better taxi access.</p>

<h2 id="getting-there">Getting there and day trips</h2>
<p>Fes–Saïss Airport (FEZ) lies south of the city. ONCF trains link Fes with Meknes, Rabat, Casablanca, Tangier and Marrakech. Popular day trips include Meknes, another imperial city and UNESCO site, and the Roman ruins of Volubilis near the hilltop town of Moulay Idriss Zerhoun. Fes is also a common starting point for desert tours to Merzouga; see <a href="/articles/sahara-desert-morocco-guide/">what to know before visiting the Sahara</a>.</p>

<h2 id="faq">Fes FAQ</h2>
<div class="faq">
<details><summary>How many days should I spend in Fes?</summary><p>Two full days is a good minimum for the medina. Add a third day for Meknes and Volubilis.</p></details>
<details><summary>Fes or Marrakech: which is better for a first trip?</summary><p>Marrakech is livelier and easier for a first contact with Morocco; Fes feels more historic and less adapted to tourism. If you can, visit both. Our <a href="/destinations/marrakech/">Marrakech guide</a> helps you compare.</p></details>
<details><summary>Is it easy to get lost in the Fes medina?</summary><p>Yes. Offline maps help, but signal can be weak in narrow lanes. Note the gate you entered by and ask shopkeepers rather than accepting paid guidance from strangers.</p></details>
</div>

<h2 id="final-thoughts">Is Fes right for your Morocco trip?</h2>
<p>If you are drawn to history, craftsmanship and a medina that still runs on its own rhythm, Fes deserves at least two days. Go slowly, accept that you will get lost, and let the city's workshops and courtyards reveal themselves.</p>
<div class="cta-box"><div><h3>See our complete Fes destination guide</h3><p>History, highlights and related articles for planning your stay.</p></div><a class="btn btn--primary" href="/destinations/fes/">Open the Fes guide</a></div>
""",
related=["marrakech-travel-guide", "moroccan-culture-traditions-food", "sahara-desert-morocco-guide"],
external=("UNESCO World Heritage Centre: Medina of Fez", "https://whc.unesco.org/en/list/170/"),
),

# ---------------------------------------------------------------------------
dict(
slug="sahara-desert-morocco-guide",
title="What to Know Before Visiting the Sahara Desert in Morocco",
seo_title="Sahara Desert Morocco Guide: Merzouga, Erg Chigaga & Tips",
desc="Everything to know before a Sahara trip in Morocco: Merzouga vs Erg Chigaga vs Zagora, how to get there, how long you need, desert camps, what to pack and when to go.",
category="Desert Travel", category_url="/things-to-do/",
image="sahara-camel-caravan-dunes",
published="2026-12-09", updated=None,
destinations=["sahara-desert"],
intro="A night among the dunes is high on most Morocco wish lists, but distances are long and options vary widely. This guide explains where the dunes are, how to reach them, what a desert camp is really like and how to prepare.",
key_answer="<p><strong>In short:</strong> Morocco's best-known dune seas are <strong>Erg Chebbi</strong> near Merzouga, the most accessible, and <strong>Erg Chigaga</strong> beyond M'Hamid, more remote and reached by 4x4. From Marrakech, plan three days and two nights; from Fes, two days is possible but three is more relaxed. Go between October and April, and pack warm layers for cold desert nights.</p>",
body="""
<h2 id="where-are-the-dunes">Where are the dunes in Morocco?</h2>
<p>Most of Morocco's desert is stony plateau, called hamada, rather than sand. The classic sand dunes, or ergs, are concentrated in a few areas in the south-east of the country:</p>
<ul>
<li><strong>Erg Chebbi (Merzouga):</strong> a compact sea of orange dunes rising to around 150 metres, with paved road access to the edge of the sand and a wide choice of camps.</li>
<li><strong>Erg Chigaga (beyond M'Hamid):</strong> a larger and more isolated dune field reached by off-road tracks, usually by 4x4. Fewer visitors and a stronger sense of remoteness.</li>
<li><strong>Zagora and Tinfou:</strong> smaller dunes that make a shorter round trip from Marrakech possible, but they do not offer the scale of the large ergs.</li>
</ul>

<div class="table-wrap"><table>
<caption>Comparing Morocco's main desert destinations</caption>
<thead><tr><th scope="col"></th><th scope="col">Erg Chebbi (Merzouga)</th><th scope="col">Erg Chigaga</th><th scope="col">Zagora</th></tr></thead>
<tbody>
<tr><th scope="row">Dune scale</th><td>Tall, dramatic dunes</td><td>Extensive dune field</td><td>Small dunes</td></tr>
<tr><th scope="row">Access</th><td>Paved road to the dunes</td><td>4x4 on desert tracks</td><td>Paved road</td></tr>
<tr><th scope="row">Typical trip from Marrakech</th><td>3 days / 2 nights</td><td>3 days / 2 nights</td><td>2 days / 1 night</td></tr>
<tr><th scope="row">From Fes</th><td>2–3 days</td><td>Rarely combined</td><td>Rarely combined</td></tr>
<tr><th scope="row">Atmosphere</th><td>Many camps and services</td><td>Remote and quiet</td><td>Short taste of the desert</td></tr>
</tbody></table></div>

<h2 id="getting-there">How to get to the Sahara</h2>
<h3>From Marrakech</h3>
<p>The road to Merzouga is roughly 550 kilometres and crosses the High Atlas via the Tizi n'Tichka pass, at about 2,260 metres. Few people drive it in one go: most itineraries stop at Aït Benhaddou, Ouarzazate and the Dades or Todra gorges, which is why three-day tours are standard. Our <a href="/destinations/atlas-mountains/">Atlas Mountains guide</a> covers the mountain section of the route.</p>
<h3>From Fes</h3>
<p>The route south from Fes is a little shorter. It passes the cedar forests of the Middle Atlas around Ifrane and Azrou, where Barbary macaques are often seen, then descends through Midelt and the Ziz Valley. A two-day trip is feasible, three days less rushed. See our <a href="/articles/fes-medina-guide/">Fes medina guide</a> if you are starting there.</p>
<h3>Other options</h3>
<p>Errachidia airport is the closest to Merzouga, and Ouarzazate and Zagora also have airports. Supratours runs coach services to Merzouga, and renting a car is straightforward on paved roads, but never drive into the sand without a guide and a suitable vehicle.</p>

<h2 id="how-long">How long do you need?</h2>
<p>One night in a desert camp is the minimum, but two nights in the region are better: you arrive tired after a long drive, and the second day lets you see sunrise, explore the dunes on foot and visit nearby villages such as Khamlia, known for its Gnawa music. Day trips to the large ergs from Marrakech or Fes are not realistic.</p>
{{fig:erg-chebbi-lone-hiker|Walking in Erg Chebbi: the dunes near Merzouga are easy to explore on foot early in the morning.}}

<h2 id="desert-camps">What a desert camp is like</h2>
<p>Camps range from simple Berber tents with shared facilities to comfortable "luxury" camps with private bathrooms, beds and electricity. Most stays include dinner, often tagine and music around a fire, followed by breakfast. Arrival is commonly by dromedary at sunset, with luggage taken separately by vehicle.</p>
<ul>
<li><strong>Ask what is included:</strong> private or shared bathroom, heating or blankets in winter, transport of luggage, sunrise excursion.</li>
<li><strong>Check animal welfare:</strong> camels should look healthy, be unburdened by excessive loads and rest between rides. Choose operators who take this seriously.</li>
<li><strong>Respect the environment:</strong> carry out your rubbish and avoid leaving plastic in the dunes.</li>
</ul>

<h2 id="best-time">Best time to visit the desert</h2>
<p>October to April is the most comfortable period. Days are warm and nights can be very cold in December and January, sometimes close to freezing. Summer daytime temperatures often exceed 40&nbsp;°C, so if you travel then, plan activities for early morning and evening. Spring can bring sandy winds that reduce visibility.</p>

<h2 id="what-to-pack">What to pack</h2>
<div class="table-wrap"><table>
<caption>Desert packing list</caption>
<thead><tr><th scope="col">Item</th><th scope="col">Why it matters</th></tr></thead>
<tbody>
<tr><td>Warm layers and a hat</td><td>Desert nights get cold, especially in winter.</td></tr>
<tr><td>Scarf or cheche</td><td>Protects against sun and wind-blown sand.</td></tr>
<tr><td>Sunglasses and high-factor sunscreen</td><td>Light reflects strongly off the sand.</td></tr>
<tr><td>Headlamp</td><td>Camps can be dark at night away from the main tent.</td></tr>
<tr><td>Small overnight bag</td><td>Main luggage often stays in the vehicle.</td></tr>
<tr><td>Reusable water bottle</td><td>Stay hydrated and cut plastic waste.</td></tr>
<tr><td>Power bank</td><td>Charging may be limited in simpler camps.</td></tr>
</tbody></table></div>

<h2 id="choosing-a-tour">Choosing a desert tour</h2>
<p>Shared group tours are the most economical; private tours offer flexibility over stops and pace. Before you book, compare the number of driving hours per day, the type of camp, group size and what is included. Licensed operators and clear written itineraries are good signs. For broader planning advice, read <a href="/articles/how-to-plan-a-trip-to-morocco/">how to plan a trip to Morocco</a>.</p>
{{fig:merzouga-camel-caravan-sunset|A camel caravan crossing a dune ridge near Merzouga at sunset.}}

<h2 id="faq">Sahara FAQ</h2>
<div class="faq">
<details><summary>Is a Sahara trip from Marrakech worth it?</summary><p>For most travellers, yes, as long as you accept long driving days. The route itself, with the High Atlas, kasbahs and gorges, is a highlight, not just the night in the dunes.</p></details>
<details><summary>Can I visit the Sahara in summer?</summary><p>You can, but it is extremely hot. Choose a camp with good shade, keep activities to early morning and evening, and drink plenty of water.</p></details>
<details><summary>Merzouga or Erg Chigaga?</summary><p>Choose Merzouga for easier access and more choice of camps; choose Erg Chigaga for remoteness and fewer people, accepting a 4x4 journey.</p></details>
<details><summary>Is the desert safe?</summary><p>Organised trips with reputable operators are generally safe. The main risks are heat, dehydration and driving into sand without experience.</p></details>
</div>

<h2 id="final-thoughts">Which desert experience suits you?</h2>
<p>If you want the classic image of towering dunes with reliable road access, Merzouga is the easiest choice. If solitude matters more than convenience, Erg Chigaga repays the extra effort. Either way, give the journey enough time to enjoy the landscapes on the way.</p>
<div class="cta-box"><div><h3>Plan your desert journey</h3><p>Routes, seasons and related guides for the Moroccan Sahara.</p></div><a class="btn btn--primary" href="/destinations/sahara-desert/">Open the Sahara guide</a></div>
""",
related=["best-places-to-visit-in-morocco", "how-to-plan-a-trip-to-morocco", "marrakech-travel-guide"],
external=("Visit Morocco, the official tourism website", "https://www.visitmorocco.com/en"),
),

# ---------------------------------------------------------------------------
dict(
slug="moroccan-culture-traditions-food",
title="Moroccan Culture: Traditions, Food and Everyday Life",
seo_title="Moroccan Culture Guide: Traditions, Food, Etiquette & Daily Life",
desc="An introduction to Moroccan culture for travellers: languages, faith and festivals, mint tea and the dishes to try, crafts, music, hammams and everyday etiquette.",
category="Culture", category_url="/culture/",
image="moroccan-mint-tea-set",
published="2026-12-12", updated=None,
destinations=["marrakech", "fes"],
intro="Morocco's culture blends Amazigh, Arab, Andalusian, African and Mediterranean influences. Understanding a few of its customs, from how tea is served to how meals are shared, makes every encounter richer.",
key_answer="<p><strong>In short:</strong> Moroccan culture is built on hospitality, family and faith. Expect to be offered mint tea, eat with your right hand when sharing a dish, dress modestly outside beach resorts, ask before photographing people, and learn a few words of greeting. Arabic and Amazigh are the official languages; French is widely used.</p>",
body="""
<h2 id="identity">A layered identity</h2>
<p>The Amazigh (Berber) peoples are the original inhabitants of North Africa, and their languages, music and crafts remain central to Moroccan identity, especially in the mountains and the south. Arab dynasties, Andalusian refugees, trans-Saharan trade and, later, French and Spanish colonial rule all left their mark on the country.</p>
<p>The 2011 constitution recognises both Arabic and Amazigh (Tamazight) as official languages. In everyday life most people speak Moroccan Arabic, known as Darija; French is common in business and education, and Spanish is heard in parts of the north. Since 2024, the Amazigh New Year, Yennayer, has been an official national holiday.</p>

<h2 id="faith">Faith and the rhythm of the day</h2>
<p>Islam shapes daily life in Morocco. The call to prayer sounds five times a day, Friday is the most important day of communal prayer, and the holy month of Ramadan changes the rhythm of the whole country: many restaurants close during daylight hours, and streets come alive after sunset when families break the fast, traditionally with dates and harira soup. Major celebrations include Eid al-Fitr at the end of Ramadan and Eid al-Adha.</p>
<p>Non-Muslims generally cannot enter mosques in Morocco. The Hassan II Mosque in Casablanca is a notable exception, open to visitors on guided tours.</p>

<h2 id="hospitality">Hospitality and mint tea</h2>
<p>Being offered tea is a gesture of welcome, whether in a family home, a carpet shop or a desert camp. Moroccan mint tea is made with green tea, fresh mint and, usually, generous amounts of sugar, and it is poured from a height to create a light foam. It is polite to accept at least one glass.</p>
{{fig:moroccan-tea-ceremony-tafilalet|Serving tea in decorated glasses, a daily ritual of hospitality across Morocco.}}

<h2 id="food">Moroccan food: dishes to try</h2>
<p>Moroccan cuisine is built on slow cooking, spices such as cumin, saffron, ginger and cinnamon, preserved lemons and olives, and the combination of sweet and savoury flavours.</p>
<div class="table-wrap"><table>
<caption>Classic Moroccan dishes</caption>
<thead><tr><th scope="col">Dish</th><th scope="col">What it is</th><th scope="col">When you'll find it</th></tr></thead>
<tbody>
<tr><td>Tagine</td><td>A slow-cooked stew named after the conical clay pot it is cooked in; chicken with preserved lemon and olives is a classic.</td><td>Everywhere, every day</td></tr>
<tr><td>Couscous</td><td>Steamed semolina topped with vegetables and meat.</td><td>Traditionally the Friday family meal</td></tr>
<tr><td>Harira</td><td>A tomato, lentil and chickpea soup.</td><td>Breaking the fast in Ramadan, and all year</td></tr>
<tr><td>Pastilla (bastilla)</td><td>A flaky pastry pie, often filled with pigeon or chicken, almonds and cinnamon.</td><td>Celebrations and restaurants</td></tr>
<tr><td>Tanjia</td><td>Meat slow-cooked in a clay urn in the embers of a hammam furnace.</td><td>A Marrakech speciality</td></tr>
<tr><td>Msemen and amlou</td><td>Layered flatbread; a spread of argan oil, almonds and honey.</td><td>Breakfast</td></tr>
</tbody></table></div>
<p>In 2020 UNESCO inscribed the knowledge and practices around couscous, shared by Morocco, Algeria, Mauritania and Tunisia, on its list of Intangible Cultural Heritage. The practices surrounding the argan tree of south-west Morocco were recognised in 2014.</p>
{{fig:moroccan-couscous-lamb|Couscous with lamb, vegetables and chickpeas, traditionally shared from one large dish.}}

<h2 id="table-etiquette">Table etiquette</h2>
<ul>
<li>Wash your hands before eating; a basin and jug are often brought to the table.</li>
<li>Eat from the section of the shared dish in front of you, using your right hand or a piece of bread as a scoop.</li>
<li>Bread is considered a blessing and should not be wasted or thrown away carelessly.</li>
<li>Your host will keep offering more food. Saying you are full, politely and more than once, is perfectly acceptable.</li>
</ul>

<h2 id="crafts-and-architecture">Crafts and architecture</h2>
<p>Moroccan craftsmanship is visible everywhere: geometric <strong>zellige</strong> tilework, carved plaster and cedar, polished <strong>tadelakt</strong> lime plaster, hand-knotted and woven carpets, leather, brass lanterns and painted ceramics. Traditional houses, called riads and dars, turn inward around a courtyard, offering privacy and cool air. Our guides to the medinas of <a href="/articles/fes-medina-guide/">Fes</a> and <a href="/articles/marrakech-travel-guide/">Marrakech</a> show where to see these crafts being made.</p>

<h2 id="music">Music and festivals</h2>
<p><strong>Gnawa</strong> music, rooted in the spiritual traditions of communities of sub-Saharan origin, is known for its hypnotic rhythms played on the guembri lute and metal castanets called qraqeb; UNESCO inscribed Gnawa as Intangible Cultural Heritage in 2019, and Essaouira hosts an annual Gnaoua festival. Amazigh music, Andalusian classical music and the equestrian tradition of <strong>tbourida</strong>, or fantasia, are also important parts of Moroccan cultural life.</p>
{{fig:moroccan-musicians-traditional-dress|Musicians in traditional dress performing with frame drums.}}

<h2 id="hammam">The hammam</h2>
<p>The public bathhouse is a weekly ritual for many Moroccans: steam, black olive soap and a vigorous scrub with a kessa glove. Neighbourhood hammams have separate hours or sections for men and women; spa hammams in hotels offer a gentler, private version for visitors.</p>

<h2 id="etiquette">Everyday etiquette for visitors</h2>
<ul>
<li><strong>Greetings matter.</strong> "Salam alaikum" (peace be upon you) is a respectful greeting; "shukran" means thank you.</li>
<li><strong>Dress modestly</strong> outside beach areas, covering shoulders and knees, particularly in rural areas and near religious sites.</li>
<li><strong>Ask before photographing people.</strong> Some will decline or ask for a tip.</li>
<li><strong>Use your right hand</strong> for eating and for passing or receiving things.</li>
<li><strong>Public displays of affection</strong> are best kept discreet.</li>
<li><strong>During Ramadan</strong>, avoid eating, drinking or smoking in public during the day as a courtesy.</li>
</ul>

<h2 id="faq">Moroccan culture FAQ</h2>
<div class="faq">
<details><summary>What language should I use in Morocco?</summary><p>A few words of Darija or Tamazight are warmly received. French is widely understood in cities, and English is increasingly common in tourist areas.</p></details>
<details><summary>Is it rude to refuse tea in Morocco?</summary><p>Not rude, but accepting at least one glass is the gracious thing to do, especially when invited into a home.</p></details>
<details><summary>Can tourists visit a hammam?</summary><p>Yes. Spa hammams are the easiest introduction; in a neighbourhood hammam, bring your own soap, glove and towel, and follow what locals do.</p></details>
</div>

<h2 id="final-thoughts">How can you experience Moroccan culture respectfully?</h2>
<p>Slow down, accept invitations to tea, learn a few greetings and spend time in places where daily life happens: markets, cafés and neighbourhood bakeries. The more curiosity and respect you bring, the warmer the welcome tends to be.</p>
<div class="cta-box"><div><h3>Discover more about Moroccan culture</h3><p>Food, architecture, traditions, history and crafts.</p></div><a class="btn btn--primary" href="/culture/">Explore Moroccan culture</a></div>
""",
related=["fes-medina-guide", "marrakech-travel-guide", "how-to-plan-a-trip-to-morocco"],
external=("UNESCO Intangible Cultural Heritage: Gnawa", "https://ich.unesco.org/en/RL/gnawa-01170"),
),

# ---------------------------------------------------------------------------
dict(
slug="best-places-to-visit-in-morocco",
title="Best Places to Visit in Morocco for First-Time Travelers",
seo_title="Best Places to Visit in Morocco for First-Time Travellers",
desc="The best places to visit in Morocco on a first trip: Marrakech, Fes, Chefchaouen, the Sahara, Essaouira, the Atlas Mountains and more, with sample 7, 10 and 14-day routes.",
category="Itineraries", category_url="/travel-guides/",
image="ait-benhaddou-ksar",
published="2026-12-16", updated=None,
destinations=["marrakech", "fes", "chefchaouen", "sahara-desert", "essaouira", "atlas-mountains"],
intro="Morocco packs imperial cities, blue mountain towns, Atlantic ports, high peaks and Saharan dunes into a single country. These are the places that work best on a first visit, and how to combine them.",
key_answer="<p><strong>In short:</strong> for a first trip, combine <strong>Marrakech</strong> and <strong>Fes</strong> for medinas and monuments, a night in the <strong>Sahara</strong> at Merzouga, a stay in <strong>Chefchaouen</strong> in the Rif mountains, and either the <strong>Atlas Mountains</strong> or coastal <strong>Essaouira</strong> to slow down. Ten to fourteen days lets you see most of these without rushing.</p>",
body="""
<h2 id="marrakech">1. Marrakech</h2>
<p>The Red City is the easiest place to start: busy souks, the theatre of Jemaa el-Fnaa, palaces and gardens, and plenty of riads to choose from. It is also the best base for the High Atlas and the road south to the desert. Read our full <a href="/articles/marrakech-travel-guide/">Marrakech travel guide</a>.</p>

<h2 id="fes">2. Fes</h2>
<p>Founded in 789, Fes is Morocco's oldest imperial city, and its medina, Fes el-Bali, is a UNESCO World Heritage Site. Expect madrasas, tanneries and artisans' workshops in a car-free maze of lanes. Our guide to <a href="/articles/fes-medina-guide/">discovering the medina of Fes</a> explains how to explore it.</p>

<h2 id="chefchaouen">3. Chefchaouen</h2>
<p>Founded in 1471 in the Rif mountains, Chefchaouen is famous for its blue-washed lanes and relaxed pace. It is a good place to slow down between cities and a base for walks in the surrounding hills, including Talassemtane National Park. See our <a href="/destinations/chefchaouen/">Chefchaouen guide</a>.</p>
{{fig:chefchaouen-blue-house|Blue walls and steps in Chefchaouen, the mountain town founded in the fifteenth century.}}

<h2 id="sahara">4. The Sahara at Merzouga</h2>
<p>A night in a desert camp among the dunes of Erg Chebbi is the experience many travellers remember most. It takes time to get there, so plan at least two nights in the south. Read <a href="/articles/sahara-desert-morocco-guide/">what to know before visiting the Sahara</a>.</p>

<h2 id="essaouira">5. Essaouira</h2>
<p>This fortified Atlantic port, laid out in the eighteenth century under Sultan Mohammed ben Abdallah, has a walkable medina inscribed by UNESCO in 2001, a working fishing harbour and a breezy, artistic atmosphere. Its steady winds make it popular for kitesurfing. See our <a href="/destinations/essaouira/">Essaouira guide</a>.</p>
{{fig:essaouira-port-fort|Fishing boats in the port of Essaouira, beneath the eighteenth-century sea walls.}}

<h2 id="atlas">6. The Atlas Mountains</h2>
<p>The High Atlas rises within sight of Marrakech. Villages such as Imlil are bases for hiking, and Jebel Toubkal, at 4,167 metres the highest peak in North Africa, draws trekkers from spring to autumn. Our <a href="/destinations/atlas-mountains/">Atlas Mountains guide</a> covers the region.</p>

<h2 id="ait-benhaddou">7. Aït Benhaddou and the kasbah route</h2>
<p>The fortified village of Aït Benhaddou, a UNESCO site since 1987, is a striking example of earthen architecture and has appeared in many films. It sits on the road between Marrakech and the desert, together with Ouarzazate and the Dades and Todra gorges.</p>

<h2 id="rabat-casablanca">8. Rabat and Casablanca</h2>
<p>Rabat, the capital, is calmer than the other big cities, with the Kasbah of the Udayas, the Hassan Tower and a modern centre recognised by UNESCO. Casablanca, the economic capital, is home to the Hassan II Mosque, completed in 1993 and one of the few mosques in Morocco open to non-Muslim visitors on guided tours.</p>

<h2 id="itineraries">Sample itineraries for a first trip</h2>
<div class="table-wrap"><table>
<caption>Three first-time routes through Morocco</caption>
<thead><tr><th scope="col">Length</th><th scope="col">Route</th><th scope="col">Best for</th></tr></thead>
<tbody>
<tr><td>7 days</td><td>Marrakech (3 nights) → Atlas Mountains (1 night) → Aït Benhaddou and the road to Merzouga (2 nights, desert camp) → back towards Marrakech or on to Fes</td><td>A taste of the city, mountains and desert</td></tr>
<tr><td>10 days</td><td>Marrakech (3 nights) → kasbah route and Merzouga (2 nights) → Fes (3 nights) → Chefchaouen (2 nights)</td><td>The classic loop of imperial cities and dunes</td></tr>
<tr><td>14 days</td><td>Casablanca or Rabat (1 night) → Chefchaouen (2 nights) → Fes (3 nights) → Merzouga (2 nights) → Dades or Todra and Aït Benhaddou (2 nights) → Marrakech (3 nights) → Essaouira (1 night or more)</td><td>A full picture of Morocco at a comfortable pace</td></tr>
</tbody></table></div>
<p>Distances are larger than they look on a map, especially across the mountains, so avoid long drives on consecutive days where possible. For transport options, see the <a href="/travel-tips/#transportation">transportation section of our travel tips</a>.</p>
{{fig:kasbah-palm-grove|Earthen kasbahs and palm groves line the routes between the High Atlas and the desert.}}

<h2 id="faq">First-trip FAQ</h2>
<div class="faq">
<details><summary>How many days do you need for a first trip to Morocco?</summary><p>Seven days covers Marrakech, the mountains and the desert at a brisk pace. Ten to fourteen days lets you add Fes, Chefchaouen and the coast.</p></details>
<details><summary>Where should I fly into?</summary><p>Fly into Marrakech for southern routes and the desert. Fly into Fes, Tangier or Casablanca if you plan to start in the north. An open-jaw ticket, arriving in one city and leaving from another, avoids backtracking.</p></details>
<details><summary>What is the best region for a short trip?</summary><p>For four or five days, base yourself in Marrakech and add a day or overnight in the Atlas Mountains or Essaouira.</p></details>
</div>

<h2 id="final-thoughts">Where will your first Morocco trip begin?</h2>
<p>There is no single right route. Choose two or three experiences that matter most to you, whether medinas, mountains, dunes or the coast, and build around them with enough time to enjoy each place.</p>
<div class="cta-box"><div><h3>Browse all Moroccan destinations</h3><p>City and region guides to help you shape your route.</p></div><a class="btn btn--primary" href="/destinations/">Explore destinations</a></div>
""",
related=["how-to-plan-a-trip-to-morocco", "marrakech-travel-guide", "sahara-desert-morocco-guide"],
external=("UNESCO World Heritage Centre: Morocco's World Heritage properties", "https://whc.unesco.org/en/statesparties/ma"),
),

# ---------------------------------------------------------------------------
dict(
slug="how-to-plan-a-trip-to-morocco",
title="How to Plan a Trip to Morocco: Practical Travel Tips",
seo_title="How to Plan a Trip to Morocco: Practical Travel Tips",
desc="Plan your Morocco trip step by step: entry requirements, when to go, money, transport, where to stay, budgeting, connectivity, safety and cultural etiquette.",
category="Travel Tips", category_url="/travel-tips/",
image="atlas-mountains-winding-road",
published="2026-12-19", updated="2026-12-27",
destinations=["marrakech", "fes", "chefchaouen", "sahara-desert", "essaouira", "atlas-mountains"],
intro="Planning a trip to Morocco is straightforward once you understand a few essentials: seasons, money, transport and local customs. This step-by-step guide covers what to sort out before you go and what to expect on arrival.",
key_answer="<p><strong>In short:</strong> check entry requirements for your passport, travel in spring or autumn if you can, carry Moroccan dirhams in cash for medinas, use trains between the main cities and organised transport for the desert, book riads for atmosphere, and dress modestly. Always confirm official information before you travel, as rules and prices change.</p>",
body="""
<h2 id="entry-requirements">Step 1: Check entry requirements</h2>
<p>Citizens of many countries, including the European Union, the United Kingdom, the United States, Canada and Australia, can currently enter Morocco without a visa for short tourist stays of up to 90 days. Requirements depend on your nationality and can change, so always confirm with the Moroccan embassy or consulate for your country before booking. Make sure your passport is valid for the whole stay; many travellers allow at least six months of validity to avoid problems with airlines.</p>

<h2 id="when-to-go">Step 2: Choose when to go</h2>
<div class="table-wrap"><table>
<caption>Morocco by season</caption>
<thead><tr><th scope="col">Season</th><th scope="col">What to expect</th><th scope="col">Good for</th></tr></thead>
<tbody>
<tr><td>Spring (Mar–May)</td><td>Warm days, green landscapes, wildflowers in the mountains</td><td>Cities, hiking, desert</td></tr>
<tr><td>Summer (Jun–Aug)</td><td>Very hot inland and in the desert; milder on the Atlantic coast</td><td>Coast, high mountains</td></tr>
<tr><td>Autumn (Sep–Nov)</td><td>Warm and settled weather, comfortable evenings</td><td>Everything</td></tr>
<tr><td>Winter (Dec–Feb)</td><td>Mild sunny days, cold nights, snow on the High Atlas</td><td>Cities, desert days</td></tr>
</tbody></table></div>
<p>Ramadan follows the Islamic lunar calendar and moves about eleven days earlier each year. Travelling during Ramadan is perfectly possible and can be rewarding, but expect shorter opening hours and fewer daytime restaurants; check the dates for your travel year.</p>

<h2 id="money">Step 3: Sort out money</h2>
<ul>
<li><strong>Currency:</strong> the Moroccan dirham (MAD) is a closed currency, which generally means you obtain it after arrival. Exchange offices at airports, banks and in town are easy to find; keep your receipts if you want to change money back when you leave.</li>
<li><strong>ATMs</strong> are common in cities and towns, less so in villages and the desert.</li>
<li><strong>Cash is essential</strong> in medinas, markets, small restaurants and taxis. Larger hotels and shops accept cards.</li>
<li><strong>Tipping</strong> is customary for guides, drivers, porters and restaurant staff.</li>
</ul>

<h2 id="transportation">Step 4: Plan how you'll get around</h2>
<div class="table-wrap"><table>
<caption>Getting around Morocco</caption>
<thead><tr><th scope="col">Option</th><th scope="col">Best for</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>Train (ONCF)</td><td>Marrakech, Casablanca, Rabat, Fes, Meknes, Tangier</td><td>Comfortable and good value. The Al Boraq high-speed line links Tangier with Rabat and Casablanca.</td></tr>
<tr><td>Long-distance coach</td><td>Routes trains don't cover, such as Chefchaouen, Essaouira and Merzouga</td><td>CTM and Supratours are the main national companies.</td></tr>
<tr><td>Grand taxi</td><td>Short intercity hops</td><td>Shared taxis that leave when full; you can pay for all seats to travel privately.</td></tr>
<tr><td>Petit taxi</td><td>Getting around within a city</td><td>Ask for the meter or agree the fare first.</td></tr>
<tr><td>Rental car</td><td>Mountains, the south and the coast</td><td>Traffic drives on the right; avoid driving in medinas and at night on mountain roads.</td></tr>
<tr><td>Private driver or tour</td><td>The desert route</td><td>Saves long self-drives; compare itineraries carefully.</td></tr>
</tbody></table></div>
<p>For desert-specific advice, read <a href="/articles/sahara-desert-morocco-guide/">what to know before visiting the Sahara</a>.</p>

<h2 id="accommodation">Step 5: Choose where to stay</h2>
<p>Morocco's signature stay is the <strong>riad</strong>, a traditional house around an inner courtyard, usually inside the medina. Other options include international hotels in the newer districts, <strong>kasbahs</strong> in the south, mountain guesthouses (gîtes) in the Atlas, and desert camps near the dunes.</p>
{{fig:marrakech-riad-courtyard-pool|A riad courtyard in Marrakech: the inward-looking layout keeps the house quiet and cool.}}
<ul>
<li>Ask how to reach the property, since cars cannot enter most medinas.</li>
<li>In winter, check whether rooms are heated.</li>
<li>Read recent reviews for noise, especially near busy squares.</li>
</ul>

<h2 id="budget">Step 6: Set a realistic budget</h2>
<p>Morocco suits a wide range of budgets. Instead of fixed figures, which change quickly, think in terms of the main cost categories and where you can save:</p>
<ul>
<li><strong>Accommodation</strong> is usually the largest expense; medina riads range from simple to luxurious.</li>
<li><strong>Transport</strong>: trains and coaches are economical, while private drivers and desert tours cost considerably more.</li>
<li><strong>Food</strong>: local cafés and food stalls are inexpensive, and restaurants in riads or upmarket districts cost more.</li>
<li><strong>Entry fees and guides</strong> for monuments, museums and gardens add up over a trip.</li>
<li><strong>Shopping</strong>: set a limit before you enter the souks.</li>
</ul>
<p>Check current prices directly with accommodation and transport providers when you plan.</p>

<h2 id="practicalities">Step 7: Handle the practicalities</h2>
<ul>
<li><strong>Time zone:</strong> Morocco uses UTC+1 for most of the year and moves to UTC+0 during Ramadan.</li>
<li><strong>Electricity:</strong> 220 V with European-style type C and E sockets.</li>
<li><strong>Mobile data:</strong> local SIM cards from Maroc Telecom, Orange and inwi are sold at airports and shops; bring your passport to register.</li>
<li><strong>Water:</strong> most visitors drink bottled or filtered water.</li>
<li><strong>Insurance:</strong> travel insurance that covers medical care is strongly recommended.</li>
<li><strong>Drones:</strong> do not bring one unless you have the required authorisation; drones can be confiscated at customs.</li>
<li><strong>Emergency numbers:</strong> police 19, Royal Gendarmerie (outside cities) 177, fire and ambulance 15.</li>
</ul>

<h2 id="safety-etiquette">Step 8: Stay safe and respectful</h2>
<p>Morocco welcomes millions of visitors each year, and most trips are trouble-free. Petty theft and persistent touts are the most common annoyances. Keep valuables out of sight, use licensed guides, agree prices in advance and stay polite but firm when you are not interested. Dress modestly, ask before photographing people and learn a few words of greeting; our guide to <a href="/articles/moroccan-culture-traditions-food/">Moroccan culture and traditions</a> explains the customs that matter most.</p>

<h2 id="route">Step 9: Build your route</h2>
<p>With the essentials in place, choose your destinations. Our list of the <a href="/articles/best-places-to-visit-in-morocco/">best places to visit for first-time travellers</a> includes sample 7, 10 and 14-day routes, and our destination guides for <a href="/destinations/marrakech/">Marrakech</a>, <a href="/destinations/fes/">Fes</a> and <a href="/destinations/chefchaouen/">Chefchaouen</a> go into detail.</p>
{{fig:essaouira-spice-market|Spices in a Moroccan market: cash and a little bargaining go a long way in the souks.}}

<h2 id="faq">Trip planning FAQ</h2>
<div class="faq">
<details><summary>Is Morocco suitable for independent travellers?</summary><p>Yes. Trains, coaches and accommodation are easy to book, and the main cities are well set up for visitors. Many independent travellers still choose an organised tour for the desert.</p></details>
<details><summary>Should I book accommodation in advance?</summary><p>For popular riads and peak periods such as spring, autumn and year-end holidays, booking ahead is wise. Outside peak times you have more flexibility.</p></details>
<details><summary>Can I use credit cards in Morocco?</summary><p>In hotels, larger restaurants and shops, yes. In medinas, markets and taxis, cash is the norm.</p></details>
<details><summary>Is it easy to travel in Morocco without speaking French or Arabic?</summary><p>In tourist areas, English is increasingly common. Learning a few words of greeting and thanks is appreciated everywhere.</p></details>
</div>

<h2 id="final-thoughts">Ready to start planning your Morocco trip?</h2>
<p>Settle your dates, entry requirements and money first, then choose a route that matches your pace. Leave a little slack in the schedule: some of the best moments in Morocco come from an unplanned glass of tea or a detour through a market.</p>
<div class="cta-box"><div><h3>More practical advice for your trip</h3><p>Transport, accommodation, budgeting and the best time to visit.</p></div><a class="btn btn--primary" href="/travel-tips/">Read all travel tips</a></div>
""",
related=["best-places-to-visit-in-morocco", "sahara-desert-morocco-guide", "moroccan-culture-traditions-food"],
external=("ONCF, Morocco's national railway (timetables and tickets)", "https://www.oncf.ma/en"),
),

# ---------------------------------------------------------------------------
dict(
slug="traiteur-tanger-mariage-reception",
lang="fr",
title="Traiteur à Tanger : organiser un mariage ou une réception dans le Nord du Maroc",
seo_title="Traiteur Tanger : guide du mariage et des réceptions",
desc="Mariage à Tanger : déroulé des festivités, rôle du traiteur, menu traditionnel, formats de réception et questions à poser avant de réserver un service traiteur.",
category="Culture", category_url="/culture/",
image="moroccan-mint-tea-set",
published="2026-12-28", updated=None,
destinations=[],
intro="Au Maroc, un mariage n'est pas une seule fête mais une succession de rendez-vous, et à Tanger comme dans tout le Nord, la cuisine, la musique et le rythme de la soirée suivent leurs propres codes. Que vous organisiez votre propre mariage, une réception depuis l'étranger ou que vous soyez simplement invité, ce guide explique comment se déroule une célébration et comment choisir ceux qui vont nourrir vos invités.",
key_answer="<p><strong>En bref :</strong> un mariage à Tanger s'étale généralement sur plusieurs événements, de la soirée du henné à la grande réception, et le repas principal est servi tard dans la nuit. Au Maroc, on parle de <em>traiteur</em> : un traiteur complet fournit souvent les plats, le personnel de service, la vaisselle et parfois la décoration. Réservez tôt pour l'été, choisissez le format de service avant de comparer les devis et demandez combien de serveurs sont prévus par table.</p>",
body="""
<h2 id="deroulement-mariage">Comment se déroule un mariage marocain</h2>
<p>Le mariage marocain traditionnel s'étendait sur plusieurs jours et réunissait deux familles. Aujourd'hui, beaucoup de couples le resserrent en deux ou trois événements, mais les grandes étapes restent reconnaissables dans tout le pays, Tanger comprise.</p>
<ul>
<li><strong>Les fiançailles (<em>khotba</em>)</strong>, lorsque les familles se rencontrent officiellement et échangent des cadeaux.</li>
<li><strong>Le hammam et la soirée du henné</strong>, un moment plutôt féminin au cours duquel une <em>nqacha</em> dessine le henné sur les mains et les pieds de la mariée. L'ambiance est plus intime, avec des pâtisseries, du thé à la menthe et une table plus légère.</li>
<li><strong>La grande réception</strong>, organisée dans une salle des fêtes, un hôtel ou une villa familiale : les invités sont accueillis avec du lait et des dattes, la mariée change plusieurs fois de tenue et le couple est porté sur l'<em>amaria</em>, un palanquin décoré.</li>
</ul>
<p>La <em>neggafa</em> mérite une mention à part : elle gère les tenues, les bijoux et les entrées de la mariée, et son minutage donne le rythme de toute la soirée. Pour mieux comprendre l'hospitalité et les usages marocains, lisez notre guide (en anglais) sur <a href="/articles/moroccan-culture-traditions-food/">la culture, les traditions et la cuisine du Maroc</a>.</p>

<h2 id="specificites-nord">Ce qui distingue Tanger et le Nord</h2>
<p>Tanger regarde le détroit de Gibraltar, et ses fêtes reflètent ce carrefour. La musique andalouse, très liée aux villes du Nord comme Tétouan, ouvre souvent la soirée avant que des orchestres plus festifs prennent le relais. Les produits de la mer apparaissent plus souvent sur les menus que dans les villes de l'intérieur, et de nombreuses familles de la région ont des proches en Espagne, en France ou en Belgique, ce qui influence la liste des invités comme le calendrier.</p>
<p>C'est un point clé pour l'organisation : juillet et août sont les mois les plus demandés, quand les proches installés à l'étranger rentrent au pays, et les salles comme les traiteurs sont réservés longtemps à l'avance. L'hiver, Tanger connaît pluie et vent marin, ce qui rend les lieux couverts plus sûrs d'environ novembre à mars. Si vous invitez des proches venant de l'étranger, notre guide pratique (en anglais) explique <a href="/articles/how-to-plan-a-trip-to-morocco/#when-to-go">quelle saison choisir pour voyager au Maroc</a>.</p>

<h2 id="role-traiteur">Le rôle du traiteur</h2>
<p>Au Maroc, on emploie le mot français <em>traiteur</em>, et c'est en cherchant un traiteur à Tanger que la plupart des familles commencent leurs démarches. Son rôle dépasse largement la cuisine : un traiteur complet peut fournir le personnel de service, les tables, les chaises, le linge, la vaisselle, le service du thé d'accueil et parfois la décoration de la salle.</p>
<p>Certaines maisons vont plus loin et réunissent restauration, wedding planning et scénographie, pour qu'une seule équipe gère le menu, l'estrade des mariés, les fleurs et la lumière. C'est le modèle de Luxury Events by Fouad, <a href="https://luxuryeventsbyfouad.com/">traiteur Tanger</a> et wedding planner qui intervient dans toute la région du Nord avec un seul interlocuteur, du premier rendez-vous au dernier invité. Quel que soit votre choix, la vraie question reste la même : qui est responsable le soir même si quelque chose prend du retard ?</p>

<h2 id="menu-traditionnel">Le menu traditionnel du mariage</h2>
<p>Le menu varie selon les familles et le budget, mais une réception classique dans le Nord suit un déroulé familier :</p>
<ol>
<li><strong>L'accueil :</strong> lait et dattes pour les invités, puis thé à la menthe et pâtisseries aux amandes comme les cornes de gazelle (<em>kaab el ghzal</em>) et la <em>ghriba</em>.</li>
<li><strong>La pastilla :</strong> la tourte sucrée-salée, traditionnellement au pigeon ou au poulet et aux amandes ; la pastilla aux fruits de mer est très appréciée dans les villes côtières.</li>
<li><strong>Le plat principal :</strong> souvent un méchoui ou un tajine de poulet au citron confit et aux olives, parfois suivi d'un tajine d'agneau aux pruneaux et aux amandes.</li>
<li><strong>Fruits et desserts :</strong> plateaux de fruits de saison, puis une dernière tournée de thé et de pâtisseries tard dans la nuit.</li>
</ol>
<p>De plus en plus de couples ajoutent un buffet international, un cocktail avec amuse-bouches ou une table de desserts pour les plus jeunes et pour ceux qui ne mangent pas d'agneau. Un <a href="https://luxuryeventsbyfouad.com/">service traiteur Tanger</a> complet sait généralement proposer les deux registres ; demandez simplement si la même équipe de cuisine prépare l'ensemble ou si une partie du menu est sous-traitée.</p>

<h2 id="formats-service">Choisir un format de service</h2>
<p>Décider comment les plats seront servis passe avant le choix des recettes, car ce choix détermine le personnel, l'espace et le budget.</p>
<div class="table-wrap"><table>
<caption>Les formats de réception les plus courants</caption>
<thead><tr><th scope="col">Format</th><th scope="col">Idéal pour</th><th scope="col">Ce qu'il demande</th><th scope="col">Point de vigilance</th></tr></thead>
<tbody>
<tr><td>Dîner servi à table, plats à partager</td><td>Réceptions traditionnelles</td><td>Beaucoup de serveurs, tables rondes de 8 à 10 personnes</td><td>Garder les derniers plats chauds après minuit</td></tr>
<tr><td>Buffet</td><td>Menus mixtes, grands nombres d'invités</td><td>De l'espace pour les stands et les files, un réassort régulier</td><td>Des stands vides avant le passage des derniers invités</td></tr>
<tr><td>Cocktail dînatoire</td><td>Fiançailles, mariage civil, événements professionnels</td><td>Amuse-bouches servis en salle, mange-debout, horaires plus souples</td><td>Des invités qui attendent un vrai repas</td></tr>
<tr><td>Format mixte</td><td>Mariages avec des invités venus de l'étranger</td><td>Un minutage clair entre cocktail, dîner et desserts</td><td>Des invités qui ne savent plus quand le repas principal arrive</td></tr>
</tbody></table></div>

<h2 id="decoration-details">Décoration et détails : là où tout se joue</h2>
<p>Le soir du mariage, les invités retiennent rarement le nom des plats, mais ils se souviennent d'une salle bien éclairée, d'une table généreuse et d'un service qui ne faiblit pas à deux heures du matin. Ce niveau d'exigence, que l'on associe volontiers aux <a href="https://luxuryeventsbyfouad.com/">luxury events</a>, tient surtout à la coordination : l'estrade des mariés pensée en fonction des entrées de la <em>neggafa</em>, une lumière adaptée aux photos, des tables dressées avant l'arrivée des premiers invités. Quand décoration et restauration sont gérées par la même équipe, ces détails se règlent en une seule réunion.</p>

<h2 id="questions-a-poser">Les questions à poser avant de réserver</h2>
<ul>
<li>Combien de serveurs prévoyez-vous pour mon nombre d'invités, et qui les encadre le soir même ?</li>
<li>La vaisselle, le linge, le service du thé et la mise en place sont-ils inclus ou facturés à part ?</li>
<li>Peut-on organiser une dégustation, et les plats du jour J viendront-ils de la même cuisine ?</li>
<li>Comment gérez-vous une soirée qui dépasse 2 heures du matin ? Y a-t-il un supplément ?</li>
<li>Intervenez-vous hors de la ville, dans une villa ou une salle ailleurs dans le Nord ?</li>
<li>Qui sera mon interlocuteur unique, et comment vous coordonnez-vous avec la salle, l'orchestre et la <em>neggafa</em> ?</li>
</ul>
<div class="callout"><strong>Bon à savoir</strong><p>Au Maroc, les devis sont généralement établis par personne. Comparez ce que comprend ce prix plutôt que le montant affiché : personnel, vaisselle, transport et décoration peuvent faire varier fortement deux devis qui semblent proches.</p></div>

<h2 id="conseils-invites">Conseils si vous êtes invité</h2>
<p>Prévoyez une longue soirée. Les réceptions commencent souvent en début de soirée et le repas principal peut arriver vers minuit : mangez un peu avant si vous n'avez pas l'habitude de dîner tard. Une tenue soignée est de rigueur ; pour les femmes, un caftan ou une <em>takchita</em> est toujours apprécié, sans être exigé des invitées étrangères. Les cadeaux se remettent en général au couple, et l'on part rarement avant le gâteau et le dernier thé. Si vous poursuivez votre séjour vers la ville bleue, notre <a href="/destinations/chefchaouen/">guide de Chefchaouen</a> présente cette petite ville située à quelques heures au sud de Tanger.</p>

<h2 id="faq">FAQ : traiteur et mariage à Tanger</h2>
<div class="faq">
<details><summary>Que signifie « traiteur » au Maroc ?</summary><p>C'est le terme courant pour désigner l'entreprise de restauration d'un événement. Un traiteur marocain fournit souvent le personnel, la vaisselle et la mise en place en plus des plats, et certains proposent aussi la décoration et l'organisation complète du mariage.</p></details>
<details><summary>Combien de temps à l'avance réserver un traiteur à Tanger ?</summary><p>Pour une date en juillet ou en août, beaucoup de familles réservent six mois à un an à l'avance. En dehors de la haute saison, quelques mois suffisent souvent, mais les salles les plus demandées se remplissent vite le week-end.</p></details>
<details><summary>Que sert-on lors d'un mariage marocain ?</summary><p>En général : lait et dattes à l'arrivée, thé à la menthe et pâtisseries, pastilla, un plat principal comme le méchoui ou le tajine de poulet au citron confit, puis des fruits et de nouvelles pâtisseries tard dans la nuit.</p></details>
<details><summary>Peut-on mélanger cuisine marocaine et internationale ?</summary><p>Oui. De nombreux couples associent un menu traditionnel à un buffet international ou à un cocktail. Demandez au traiteur comment les deux parties sont préparées et servies pour que le déroulé reste fluide.</p></details>
</div>

<h2 id="pour-finir">Qu'est-ce qui rend une fête à Tanger inoubliable ?</h2>
<p>Les plus belles réceptions de Tanger ont un point commun : une table généreuse, un service attentif jusqu'au bout de la nuit et un rythme qui laisse chaque famille profiter de chaque étape. Choisissez d'abord le format, privilégiez les prestataires qui vous posent des questions précises et confiez la soirée à une seule personne responsable. Pour un exemple concret de cette approche, le <a href="https://luxuryeventsbyfouad.com/">traiteur Fouad</a> présente ses prestations de décoration, de restauration et d'organisation pour les mariages, le henné et les réceptions privées à Tanger et dans le Nord.</p>
<div class="cta-box"><div><h3>Découvrez la culture marocaine</h3><p>Traditions, cuisine, artisanat et savoir-vivre expliqués aux voyageurs.</p></div><a class="btn btn--primary" href="/culture/">Explorer la culture marocaine</a></div>
""",
related=["moroccan-culture-traditions-food", "how-to-plan-a-trip-to-morocco", "best-places-to-visit-in-morocco"],
external=("Visit Morocco (Office national marocain du tourisme) : Tanger", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="organisation-mariage-tanger-wedding-planning",
lang="fr",
title="Organisation de mariage à Tanger : le guide du wedding planning, étape par étape",
seo_title="Organisation de mariage à Tanger : guide wedding planning",
desc="Calendrier, choix du lieu, prestataires, budget et jour J : comment organiser un mariage à Tanger, seul ou avec un wedding planner, sans rien oublier.",
category="Culture", category_url="/culture/",
image="moroccan-musicians-traditional-dress",
published="2026-12-28", updated=None,
destinations=[],
intro="Un mariage à Tanger mobilise deux familles, une dizaine de prestataires et souvent des invités venus d'Europe. Entre la médina, les villas de la Vieille Montagne et les jardins face au détroit, la ville offre des décors superbes, mais elle impose aussi ses contraintes : haute saison très demandée, vent marin, accès parfois difficiles. Ce guide reprend, dans l'ordre, les décisions à prendre pour organiser la fête sereinement.",
key_answer="<p><strong>En bref :</strong> pour organiser un mariage à Tanger, comptez neuf à douze mois de préparation pour une date d'été. Fixez d'abord la date, le nombre d'invités et l'enveloppe globale, réservez le lieu, puis le traiteur, la <em>neggafa</em>, la musique et le photographe. Préparez une feuille de route horaire commune à tous les prestataires et confiez la coordination du jour J à une seule personne, proche ou professionnel.</p>",
body="""
<h2 id="cadre">Fixer le cadre : date, invités, budget</h2>
<p>Trois chiffres conditionnent toute l'organisation. La <strong>date</strong> d'abord : juillet et août sont les mois les plus demandés, quand les familles installées à l'étranger rentrent au pays ; mai, juin et septembre offrent un bon équilibre entre douceur et disponibilité. Le <strong>nombre d'invités</strong> ensuite, qui détermine les lieux possibles. Le <strong>budget</strong> enfin, à répartir par postes avant de visiter quoi que ce soit.</p>
<p>Pensez aussi au calendrier religieux : les familles évitent le Ramadan et la période de l'Aïd mobilise beaucoup de monde.</p>

<h2 id="calendrier">Le calendrier de préparation</h2>
<div class="table-wrap"><table>
<caption>Rétroplanning indicatif pour un mariage d'été à Tanger</caption>
<thead><tr><th scope="col">Quand</th><th scope="col">Ce qu'il faut faire</th></tr></thead>
<tbody>
<tr><td>12 à 9 mois avant</td><td>Date, budget, liste d'invités provisoire, réservation du lieu</td></tr>
<tr><td>9 à 6 mois avant</td><td>Traiteur, <em>neggafa</em>, orchestre ou DJ, photographe et vidéaste</td></tr>
<tr><td>6 à 3 mois avant</td><td>Décoration, tenues et essayages, save-the-date, hébergements des invités</td></tr>
<tr><td>3 à 1 mois avant</td><td>Dégustation, faire-part, transferts, plan de table</td></tr>
<tr><td>Dernière semaine</td><td>Feuille de route horaire, réunion finale sur place, règlements préparés</td></tr>
</tbody></table></div>

<h2 id="lieu">Choisir le lieu de réception</h2>
<p>Chaque type de lieu a ses atouts. Le <strong>riad de la médina</strong> convient à une fête intime ou à la soirée du henné, mais ses ruelles compliquent les livraisons. La <strong>villa</strong> sur la Vieille Montagne ou le long de la côte permet une réception en plein air avec vue sur le détroit, à condition de tout apporter. La <strong>salle de réception</strong> reste la solution la plus simple pour plusieurs centaines d'invités. Pour toute fête en extérieur, exigez un espace couvert de repli : le vent peut se lever sans prévenir.</p>

<h2 id="prestataires">Constituer l'équipe de prestataires</h2>
<ul>
<li><strong>Le traiteur</strong> : menu, personnel de service, vaisselle, thé et pâtisseries. Notre guide <a href="/articles/traiteur-tanger-mariage-reception/">traiteur à Tanger</a> détaille les formats de service et les questions à poser.</li>
<li><strong>La <em>neggafa</em></strong> : tenues, bijoux, <em>amaria</em> et mise en scène des entrées de la mariée.</li>
<li><strong>La musique</strong> : orchestre andalou en début de soirée, orchestre chaâbi ou DJ pour danser, <em>dakka</em> pour les entrées.</li>
<li><strong>Le photographe et le vidéaste</strong>, à réserver tôt pour la haute saison.</li>
<li><strong>La décoration</strong> : estrade des mariés, fleurs, éclairage, dressage des tables.</li>
</ul>
<p>Pour comprendre la place de ces traditions dans la vie marocaine, lisez aussi notre guide (en anglais) sur <a href="/articles/moroccan-culture-traditions-food/">la culture, les traditions et la cuisine du Maroc</a>.</p>

<h2 id="wedding-planner">Organiser seul ou avec un wedding planner ?</h2>
<p>Une petite fête organisée sur place, avec des prestataires que la famille connaît déjà, peut très bien se préparer sans aide extérieure. Dès que le mariage dépasse la centaine d'invités, ou que les mariés vivent loin, la coordination devient un travail à part entière : comparer les devis, suivre les acomptes, caler les horaires de chaque équipe, gérer les invités venus de l'étranger.</p>
<p>C'est le rôle d'un service de <a href="https://luxuryeventsbyfouad.com/wedding-planning/">Wedding planning à Tanger</a> : sélectionner les prestataires, tenir le budget et diriger la soirée pour que les mariés et leurs parents en profitent pleinement. Les formules vont de l'accompagnement complet à la simple coordination du jour J.</p>

<h2 id="invites">Penser aux invités venus de loin</h2>
<p>Annoncez la date six mois à l'avance : billets d'avion et traversées en ferry depuis Tarifa ou Algeciras sont plus chers à l'approche de l'été. Envoyez un guide pratique avec le programme, le code vestimentaire, des hébergements recommandés et un contact joignable sur WhatsApp. Une navette depuis l'aéroport Ibn Battouta et le port simplifie beaucoup les arrivées. Pour occuper une journée libre, une excursion vers <a href="/destinations/chefchaouen/">Chefchaouen</a> plaît presque toujours.</p>

<h2 id="jour-j">Le jour J : tout repose sur la feuille de route</h2>
<p>Un grand mariage marocain dure souvent jusqu'au petit matin, avec plusieurs entrées de la mariée, un dîner servi vers minuit et des danses entre chaque moment fort. Les horaires glissent toujours un peu ; l'essentiel est que la <em>neggafa</em>, l'orchestre, le photographe et le traiteur suivent le même document. Lors d'un <a href="https://luxuryeventsbyfouad.com/wedding-planning/">mariage à Tanger</a> bien coordonné, une seule personne répond aux prestataires, et la famille n'a plus à décrocher son téléphone.</p>
<div class="callout"><strong>Bon à savoir</strong><p>Préparez une petite trousse d'urgence (épingles, aiguilles, médicaments de base, chargeurs) et confiez les enveloppes de règlement à un proche désigné avant le début de la soirée.</p></div>

<h2 id="faq">FAQ : organiser un mariage à Tanger</h2>
<div class="faq">
<details><summary>Combien de temps faut-il pour organiser un mariage à Tanger ?</summary><p>Neuf à douze mois pour une date de haute saison, notamment pour réserver le lieu et les prestataires les plus demandés. En basse saison, six mois suffisent souvent.</p></details>
<details><summary>Quelle est la meilleure période pour se marier à Tanger ?</summary><p>Mai, juin et septembre offrent des températures douces et plus de disponibilités. Juillet et août réunissent davantage de proches vivant à l'étranger, mais demandent de réserver très tôt.</p></details>
<details><summary>Peut-on organiser un mariage à Tanger depuis l'étranger ?</summary><p>Oui, à condition d'avoir un relais fiable sur place pour visiter les lieux, rencontrer les prestataires et suivre l'avancement, que ce soit un proche ou un wedding planner local.</p></details>
<details><summary>Que fait un wedding planner le jour du mariage ?</summary><p>Il vérifie le montage, accueille chaque prestataire, synchronise les entrées de la mariée avec la musique et le photographe, gère les imprévus et supervise la fin de soirée.</p></details>
</div>

<h2 id="pour-finir">Par où commencer dès aujourd'hui ?</h2>
<p>Posez les trois chiffres de base, date, nombre d'invités et budget, puis réservez le lieu : tout le reste en découle. Gardez ensuite une seule feuille de route et une seule personne responsable de la coordination. Si vous préférez déléguer, une <a href="https://luxuryeventsbyfouad.com/wedding-planning/">Organisation de mariage à Tanger</a> confiée à une équipe locale vous permet de garder la main sur les choix importants tout en laissant la logistique à des professionnels. Pour d'autres idées autour des traditions marocaines, parcourez notre rubrique <a href="/culture/">Culture</a>.</p>
""",
related=["traiteur-tanger-mariage-reception", "moroccan-culture-traditions-food", "how-to-plan-a-trip-to-morocco"],
external=("Visit Morocco (Office national marocain du tourisme) : Tanger", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="planificar-ruta-tanger-desierto-marrakech-una-semana",
lang="es",
title="De Tánger a Marrakech por el Sahara: cómo planificar la ruta en una semana",
seo_title="Ruta de Tánger a Marrakech por el desierto en 7 días",
desc="Cómo organizar un viaje de una semana de Tánger a Marrakech pasando por Chefchaouen, Fez y Merzouga: transporte, etapas, alojamiento, presupuesto y preguntas frecuentes.",
category="Itineraries", category_url="/travel-guides/",
image="merzouga-camel-caravan-sunset",
published="2026-12-29", updated=None,
destinations=[],
intro="Para quien llega a Marruecos desde España, Tánger es la puerta de entrada más natural, y Marrakech el final perfecto antes de volar de regreso. Entre ambas ciudades, dando un rodeo por el Sahara, cabe uno de los viajes más completos que se pueden hacer en el país. Esta guía explica cómo organizarlo en siete días: qué etapas tienen sentido, cómo desplazarse y qué conviene decidir antes de salir.",
key_answer="<p><strong>En resumen:</strong> en una semana se puede ir de Tánger a Marrakech pasando por Chefchaouen, Fez, el Atlas Medio, las dunas de Merzouga, las gargantas del Dades y Ait Ben Haddou. Las distancias son largas, así que la mayoría de viajeros elige un circuito con conductor en lugar de conducir por su cuenta. Lo esencial es reservar con antelación el campamento del desierto y prever efectivo para almuerzos, entradas y propinas.</p>",
body="""
<h2 id="por-que-tanger">Por qué empezar en Tánger y terminar en Marrakech</h2>
<p>Empezar en el norte permite recorrer el país en una sola dirección, sin volver sobre los propios pasos. Tánger se alcanza en ferry desde Tarifa o Algeciras, o en avión, y Marrakech tiene conexiones aéreas con numerosas ciudades europeas. Además, el viaje gana en coherencia: primero el Rif y las ciudades históricas, después la montaña y el desierto, y al final el bullicio de la ciudad roja.</p>

<h2 id="etapas">Las etapas de la ruta</h2>
<div class="table-wrap"><table>
<caption>Reparto habitual de una semana entre Tánger y Marrakech</caption>
<thead><tr><th scope="col">Día</th><th scope="col">Recorrido</th><th scope="col">Imprescindibles</th></tr></thead>
<tbody>
<tr><td>1</td><td>Tánger – Tetuán – Chefchaouen</td><td>Montañas del Rif, medina azul</td></tr>
<tr><td>2</td><td>Chefchaouen – Fez</td><td>Plaza Uta el Hammam, manantial de Ras el Maa</td></tr>
<tr><td>3</td><td>Fez</td><td>Bab Boujloud, medersas, curtidurías</td></tr>
<tr><td>4</td><td>Fez – Ifrane – Azrou – Midelt – Merzouga</td><td>Cedros del Atlas, camellos y noche en las dunas</td></tr>
<tr><td>5</td><td>Merzouga – Rissani – Tinghir – Dades</td><td>Amanecer en el Erg Chebbi, gargantas</td></tr>
<tr><td>6</td><td>Dades – Ait Ben Haddou – Marrakech</td><td>Ksar de adobe, paso del Tizi n'Tichka</td></tr>
<tr><td>7</td><td>Marrakech</td><td>Jemaa el-Fna, Koutoubia, palacios y jardines</td></tr>
</tbody></table></div>
<p>Para profundizar en cada etapa, consulta nuestras guías (en inglés) de <a href="/destinations/chefchaouen/">Chefchaouen</a>, de <a href="/articles/fes-medina-guide/">la medina de Fez</a> y del <a href="/articles/sahara-desert-morocco-guide/">desierto del Sahara</a>.</p>

<h2 id="transporte">Cómo desplazarse</h2>
<h3>Coche de alquiler</h3>
<p>Ofrece libertad total, pero implica conducir muchas horas por carreteras de montaña, orientarse en las entradas de las medinas y reservar cada alojamiento, incluido el campamento de Merzouga, que normalmente exige dejar el coche y continuar en camello o 4x4.</p>
<h3>Transporte público</h3>
<p>El tren conecta Tánger con Fez y con Marrakech, y los autobuses de línea llegan a Merzouga, pero las combinaciones son lentas y no permiten parar en lugares como Ifrane, Azrou o Ait Ben Haddou. Es una opción para viajeros con más tiempo.</p>
<h3>Circuito privado con conductor</h3>
<p>Es la fórmula más habitual para esta ruta en una semana: un vehículo para el grupo, un conductor que conoce las paradas y los alojamientos reservados de antemano. Muchas agencias ofrecen <a href="https://viajerosamarrakech.com/project/tour-de-7-dias-desde-tanger-al-desierto-pasando-por-marrakech/">tours desde Tánger</a> con este esquema; conviene comparar qué incluye cada propuesta y si los guías hablan español.</p>

<h2 id="alojamiento">Dónde dormir</h2>
<p>En Chefchaouen, Fez y Marrakech lo más agradable es alojarse en un riad, una casa tradicional con patio interior. En el valle del Dades predominan los hoteles. En Merzouga se duerme en un campamento entre las dunas: pregunta si las carpas son privadas y si tienen baño.</p>

<h2 id="presupuesto">Qué incluir en el presupuesto</h2>
<ul>
<li><strong>Normalmente incluido en un circuito:</strong> transporte, alojamiento con desayuno y cena, paseo en camello y noche en el desierto.</li>
<li><strong>Normalmente aparte:</strong> almuerzos, bebidas, entradas a monumentos, propinas y compras.</li>
</ul>
<div class="callout"><strong>Conviene saber</strong><p>Lleva dirhams en efectivo y billetes pequeños: en las zonas rurales los cajeros escasean y las propinas se dan en metálico.</p></div>

<h2 id="cuando">Cuándo viajar</h2>
<p>La primavera y el otoño ofrecen el mejor equilibrio. En verano el calor del sur es intenso durante el día; en invierno las noches en el desierto son frías y puede nevar en el Alto Atlas. Para más detalles, lee nuestra guía (en inglés) sobre <a href="/articles/how-to-plan-a-trip-to-morocco/#when-to-go">la mejor época para viajar a Marruecos</a>.</p>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Siete días son suficientes para ir de Tánger a Marrakech por el desierto?</summary><p>Sí, si se acepta que algunas jornadas, sobre todo la que va de Fez a Merzouga, tienen bastantes horas de carretera. Con más días, las etapas se acortan y se pueden añadir Mequinez, Volubilis o una segunda noche en el desierto.</p></details>
<details><summary>¿Es mejor ir por libre o con un circuito?</summary><p>Por libre es posible, pero exige conducir mucho y organizar cada etapa. Un circuito con conductor simplifica la logística y permite aprovechar las paradas del camino.</p></details>
<details><summary>¿Hace falta reservar el campamento del desierto con antelación?</summary><p>Es recomendable, especialmente en Semana Santa, puentes y fin de año, cuando la demanda es alta.</p></details>
<details><summary>¿Se puede hacer la ruta en sentido contrario?</summary><p>Sí. Empezar en Marrakech y terminar en Tánger funciona igual de bien si el vuelo o el ferry de regreso salen del norte.</p></details>
</div>

<h2 id="para-terminar">¿Por dónde empezar a organizar el viaje?</h2>
<p>Decide primero cómo vas a desplazarte, porque de eso depende todo lo demás. Si prefieres no conducir, revisa un itinerario detallado antes de reservar: el <a href="https://viajerosamarrakech.com/project/tour-de-7-dias-desde-tanger-al-desierto-pasando-por-marrakech/">tour de 7 días desde Tánger</a> de Viajeros a Marrakech, por ejemplo, publica el recorrido día por día y la lista de servicios incluidos, lo que facilita comparar propuestas. Después, reserva el campamento, prepara la maleta por capas y deja espacio para los zocos.</p>
""",
related=["sahara-desert-morocco-guide", "fes-medina-guide", "how-to-plan-a-trip-to-morocco"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
# ---------------------------------------------------------------------------
dict(
slug="circuito-10-dias-marruecos-desde-marrakech",
lang="es",
title="Circuito de 10 días por Marruecos desde Marrakech: ciudades imperiales y desierto",
seo_title="Circuito de 10 días por Marruecos desde Marrakech",
desc="Cómo es un circuito circular de diez días desde Marrakech por Rabat, el norte, Mequinez, Fez, el Sahara y Ait Ben Haddou: etapas, ritmo, qué incluye y cómo prepararlo.",
category="Itineraries", category_url="/travel-guides/",
image="fes-historic-city-panorama",
published="2026-12-29", updated=None,
destinations=[],
intro="Para un primer viaje largo a Marruecos, diez días permiten algo que una semana no siempre logra: ver las cuatro ciudades imperiales, el norte azul y el desierto en un mismo recorrido, sin volver sobre los propios pasos. Esta guía explica cómo se organiza un circuito circular desde Marrakech, qué etapas lo componen y qué conviene saber antes de reservarlo.",
key_answer="<p><strong>En resumen:</strong> un circuito de diez días desde Marrakech suele subir por la costa atlántica (Casablanca y Rabat) hasta Tánger, recorrer Chefchaouen, Volubilis, Mequinez y Fez, cruzar el Atlas Medio hasta el Sahara y volver por las gargantas del Todra, Ouarzazate y Ait Ben Haddou. Es un viaje completo pero con varias jornadas largas de carretera, por lo que la mayoría de viajeros lo hace con conductor.</p>",
body="""
<h2 id="por-que-circular">Por qué un circuito circular desde Marrakech</h2>
<p>Marrakech es el aeropuerto con más conexiones del sur del país, y empezar y terminar allí simplifica los vuelos de ida y vuelta. El bucle evita repetir carreteras: se sube por la costa y el norte y se vuelve por el sur. Además, los dos días iniciales en la ciudad sirven para aclimatarse antes de las etapas largas. Si es tu primera vez en la ciudad roja, nuestra <a href="/articles/marrakech-travel-guide/">guía de Marrakech</a> (en inglés) te ayudará a aprovechar esos días.</p>

<h2 id="etapas">Las etapas, una a una</h2>
<div class="table-wrap"><table>
<caption>Reparto habitual de un circuito de diez días desde Marrakech</caption>
<thead><tr><th scope="col">Días</th><th scope="col">Etapa</th><th scope="col">Lo esencial</th></tr></thead>
<tbody>
<tr><td>1–2</td><td>Marrakech</td><td>Jemaa el-Fna, Koutoubia, palacios, jardín Majorelle</td></tr>
<tr><td>3–4</td><td>Casablanca, Rabat y Tánger</td><td>Mezquita Hassan II, kasbah de los Oudayas, Torre Hassan</td></tr>
<tr><td>5</td><td>Chefchaouen, Volubilis, Mequinez</td><td>Medina azul, ruinas romanas, Bab Mansour</td></tr>
<tr><td>6</td><td>Fez</td><td>Fez el-Bali, medersas, curtidurías, Mellah</td></tr>
<tr><td>7</td><td>Atlas Medio y Tafilalet</td><td>Ifrane, cedros de Azrou, Midelt, Erfoud</td></tr>
<tr><td>8</td><td>Desierto y valles del sur</td><td>Dunas de Merzouga, Tinghir, gargantas del Todra, Kelaa M'Gouna</td></tr>
<tr><td>9</td><td>Ouarzazate y Ait Ben Haddou</td><td>Kasbah de Taourirt, ksar UNESCO, Tizi n'Tichka</td></tr>
<tr><td>10</td><td>Marrakech</td><td>Regreso</td></tr>
</tbody></table></div>

<h2 id="ciudades-imperiales">Las cuatro ciudades imperiales</h2>
<p>El gran atractivo de esta duración es poder visitar las cuatro antiguas capitales: Marrakech, Rabat, Mequinez y Fez. Cada una tiene una personalidad distinta, de la animación de Marrakech al ambiente medieval de Fez. Para preparar la visita más larga, consulta nuestra <a href="/articles/fes-medina-guide/">guía de la medina de Fez</a> (en inglés).</p>

<h2 id="desierto">El desierto</h2>
<p>La llegada al Sahara se hace por el Atlas Medio, pasando por Ifrane y los bosques de cedros de Azrou, hasta el Tafilalet. En Merzouga, las dunas del Erg Chebbi se recorren en camello. Lee nuestra guía (en inglés) sobre <a href="/articles/sahara-desert-morocco-guide/">el desierto del Sahara en Marruecos</a> para saber qué esperar del campamento.</p>

<h2 id="ritmo">El ritmo: jornadas largas y cómo llevarlas</h2>
<ul>
<li><strong>Días con más carretera:</strong> la subida de Casablanca a Tánger pasando por Rabat, la jornada de Tánger a Fez con tres paradas y la bajada de Fez al Tafilalet.</li>
<li><strong>Cómo llevarlas:</strong> salir temprano, aprovechar las paradas para caminar y dejar la tarde libre cuando sea posible.</li>
<li><strong>Si prefieres menos coche:</strong> una versión más corta, de una semana, puede empezar en Tánger y terminar en Marrakech; la explicamos en nuestra guía de la <a href="/articles/planificar-ruta-tanger-desierto-marrakech-una-semana/">ruta de Tánger a Marrakech por el Sahara</a>.</li>
</ul>

<h2 id="que-incluye">Qué suele incluir un circuito de este tipo</h2>
<p>Los <a href="https://viajerosamarrakech.com/project/tour-de-10-dias-desde-marrakech/">tours al desierto desde Marrakech</a> de esta duración suelen incluir transporte privado con conductor, alojamiento en riad u hotel con desayuno y cena, paseo en camello y noche en campamento en las dunas. Almuerzos, bebidas, entradas a monumentos y propinas se pagan normalmente aparte.</p>
<div class="callout"><strong>Conviene saber</strong><p>Antes de reservar, pide el itinerario día por día y confirma en qué noche se duerme en el desierto, qué tipo de carpa se ofrece y si las visitas guiadas de Fez y Marrakech están incluidas.</p></div>

<h2 id="cuando">Cuándo hacerlo</h2>
<p>Primavera y otoño son las mejores épocas para un circuito que combina costa, montaña y desierto. En invierno las noches del Sahara y del Atlas son frías; en verano, el calor del sur obliga a ajustar los horarios.</p>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Diez días son suficientes para ver Marruecos?</summary><p>Para un primer viaje, sí: permiten ver las cuatro ciudades imperiales, el norte y el desierto. Quedan fuera la costa sur (Essaouira, Agadir) y algunos valles del Atlas.</p></details>
<details><summary>¿En qué sentido conviene hacer el circuito?</summary><p>Ir primero al norte y dejar el desierto para el final funciona bien, porque las etapas del sur son las más cansadas y se termina cerca del aeropuerto.</p></details>
<details><summary>¿Es mejor ir por libre?</summary><p>Es posible, pero implica muchas horas de conducción y reservar cada etapa. Un circuito con conductor simplifica la logística.</p></details>
<details><summary>¿Se puede alargar?</summary><p>Sí: una noche extra en Fez o en el desierto, o unos días en Essaouira al final, son las ampliaciones más habituales.</p></details>
</div>

<h2 id="para-terminar">¿Cómo dar el siguiente paso?</h2>
<p>Empieza por fijar las fechas y el sentido del recorrido, y compara itinerarios concretos. El <a href="https://viajerosamarrakech.com/project/tour-de-10-dias-desde-marrakech/">Tour de 10 días desde Marrakech</a> de Viajeros a Marrakech, por ejemplo, publica este mismo bucle día por día, con guías de habla hispana y la lista de servicios incluidos, lo que facilita comparar propuestas antes de decidir.</p>
""",
related=["planificar-ruta-tanger-desierto-marrakech-una-semana", "marrakech-travel-guide", "fes-medina-guide"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
# ---------------------------------------------------------------------------
dict(
slug="excursion-2-dias-fez-desierto-merzouga",
lang="es",
title="Excursión de 2 días de Fez al desierto de Merzouga: ruta, horarios y qué esperar",
seo_title="Excursión de 2 días de Fez al desierto de Merzouga",
desc="Cómo es una escapada de dos días desde Fez a las dunas del Erg Chebbi: ruta por Ifrane, Azrou y Midelt, noche en campamento, qué suele incluir y para quién merece la pena.",
category="Itineraries", category_url="/travel-guides/",
image="sahara-camel-caravan-dunes",
published="2026-12-29", updated=None,
destinations=[],
intro="Fez es la gran ciudad imperial más cercana al Erg Chebbi, y eso permite algo que desde Marrakech no es realista: ir al desierto, dormir entre las dunas y volver en solo dos días. Esta guía explica cómo se organiza esa escapada corta, qué se ve por el camino, cómo se reparte el tiempo y qué conviene saber antes de reservarla.",
key_answer="<p><strong>En resumen:</strong> una excursión de dos días desde Fez recorre unos 470 km hasta Merzouga pasando por Ifrane, los cedros de Azrou, Midelt y el valle del Ziz. Se llega a las dunas por la tarde, se va en dromedario hasta un campamento del Erg Chebbi, se cena y se duerme allí, y al día siguiente, tras el amanecer, se regresa a Fez. Es intensa en horas de carretera, pero es la forma más rápida de pasar una noche en el Sahara desde el norte de Marruecos.</p>",
body="""
<h2 id="por-que-desde-fez">Por qué Fez es buen punto de partida</h2>
<p>Desde Fez no hace falta cruzar el puerto del Tizi n'Tichka ni pasar una noche intermedia en el camino: la carretera atraviesa el Atlas Medio y el Alto Atlas oriental y llega al Tafilalet en una sola jornada. Por eso la versión de dos días encaja bien en viajes centrados en el norte (Fez, Mequinez, Chefchaouen). Si vas a pasar unos días en la ciudad antes de salir, nuestra <a href="/articles/fes-medina-guide/">guía de la medina de Fez</a> (en inglés) te ayudará a organizarlos.</p>

<h2 id="ruta">La ruta, tramo a tramo</h2>
<div class="table-wrap"><table>
<caption>Tramos habituales entre Fez y Merzouga (distancias aproximadas)</caption>
<thead><tr><th scope="col">Tramo</th><th scope="col">Distancia aprox.</th><th scope="col">Lo esencial</th></tr></thead>
<tbody>
<tr><td>Fez → Ifrane</td><td>65 km</td><td>Subida al Atlas Medio, ciudad de estilo alpino</td></tr>
<tr><td>Ifrane → Azrou</td><td>17 km</td><td>Bosque de cedros y macacos de Berbería</td></tr>
<tr><td>Azrou → Midelt</td><td>125 km</td><td>Meseta alta y parada para comer</td></tr>
<tr><td>Midelt → Errachidia</td><td>140 km</td><td>Paso del Alto Atlas y gargantas del Ziz</td></tr>
<tr><td>Errachidia → Erfoud</td><td>75 km</td><td>Palmeral del valle del Ziz</td></tr>
<tr><td>Erfoud → Merzouga</td><td>55 km</td><td>Llegada al Erg Chebbi</td></tr>
</tbody></table></div>
<p>Las cifras son orientativas y dependen de la ruta exacta; en total son unos 470–480 km.</p>

<h2 id="dia-1">Día 1: del Atlas Medio a las dunas</h2>
<ul>
<li><strong>Mañana:</strong> recogida en Fez y subida a Ifrane. Después, el bosque de cedros cerca de Azrou, donde es habitual ver macacos de Berbería, una especie en peligro que no debe alimentarse.</li>
<li><strong>Mediodía:</strong> almuerzo en Midelt, al pie del Alto Atlas. El almuerzo no suele estar incluido.</li>
<li><strong>Tarde:</strong> paso del Alto Atlas, miradores del valle del Ziz y Erfoud.</li>
<li><strong>Atardecer:</strong> paseo en dromedario de alrededor de hora y media hasta el campamento.</li>
<li><strong>Noche:</strong> cena en el campamento y cielo estrellado si está despejado.</li>
</ul>

<h2 id="dia-2">Día 2: amanecer en el Erg Chebbi y regreso</h2>
<p>El segundo día empieza antes del sol para verlo salir desde una duna. Después se vuelve en dromedario a Merzouga, se desayuna y se inicia el regreso a Fez por el mismo eje (Erfoud, Ziz, Midelt), con llegada al final de la tarde o ya de noche. Para entender mejor el entorno de las dunas, consulta nuestra guía (en inglés) sobre <a href="/articles/sahara-desert-morocco-guide/">el desierto del Sahara en Marruecos</a>.</p>

<h2 id="que-incluye">Qué suele incluir</h2>
<p>En las escapadas privadas de este tipo lo habitual es que se incluyan el transporte con conductor, la recogida en el alojamiento, el paseo en dromedario, la noche en el campamento y la cena y el desayuno. Suelen pagarse aparte el almuerzo, las bebidas, las entradas y las propinas.</p>
<div class="callout"><strong>Conviene saber</strong><p>Antes de reservar, confirma a qué hora te recogen, si la carpa es privada y tiene baño, y qué ocurre con la maleta durante la noche en el desierto (normalmente se queda en el vehículo).</p></div>

<h2 id="para-quien">¿Para quién merece la pena?</h2>
<ul>
<li><strong>Sí, si:</strong> tienes poco tiempo, tu viaje gira en torno a Fez o el norte, o solo quieres una primera noche en el desierto.</li>
<li><strong>Mejor alargar, si:</strong> te mareas en carretera, viajas con niños muy pequeños o quieres ver Rissani, Khamlia o las gargantas del Todra con calma.</li>
<li><strong>Otra opción:</strong> si tu vuelo sale de Marrakech, una ruta de tres días de Fez a Marrakech por el desierto evita repetir carretera. Lo explicamos en nuestra guía de la <a href="/articles/planificar-ruta-tanger-desierto-marrakech-una-semana/">ruta de Tánger a Marrakech por el Sahara</a>.</li>
</ul>

<h2 id="que-llevar">Qué llevar</h2>
<ul>
<li>Una mochila pequeña para la noche.</li>
<li>Ropa de abrigo: las noches del desierto son frías, sobre todo de noviembre a febrero.</li>
<li>Pañuelo o turbante, gafas de sol y protector solar.</li>
<li>Efectivo para el almuerzo y pequeñas compras.</li>
<li>Batería externa, porque en el campamento la electricidad puede ser limitada.</li>
</ul>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Cuántas horas de carretera son?</summary><p>Con paradas, la ida ocupa la mayor parte del primer día y la vuelta buena parte del segundo. Es el principal inconveniente del formato corto.</p></details>
<details><summary>¿Se puede terminar en Marrakech?</summary><p>Sí, pero entonces el viaje necesita al menos tres días, porque la ruta hacia Marrakech pasa por el Todra, el Dades y Ouarzazate.</p></details>
<details><summary>¿Cuál es la mejor época?</summary><p>Primavera y otoño. En invierno los días son soleados pero las noches frías; en verano conviene evitar las horas centrales.</p></details>
<details><summary>¿Es adecuada para niños?</summary><p>Sí, si toleran bien los trayectos largos. Un viaje privado permite hacer más paradas.</p></details>
</div>

<h2 id="para-terminar">¿Cómo elegir tu escapada?</h2>
<p>Compara itinerarios concretos y fíjate en la hora de salida, el tipo de campamento y lo que está incluido. Como referencia, el <a href="https://viajerosamarrakech.com/project/tour-de-2-dias-al-desierto-de-merzouga-desde-fez/">tour de 2 días desde Fez a Merzouga</a> de Viajeros a Marrakech publica la ruta completa, con guía de habla hispana o inglesa, noche en carpa privada, cena y desayuno, y regreso a Fez al día siguiente.</p>
""",
related=["sahara-desert-morocco-guide", "fes-medina-guide", "circuito-10-dias-marruecos-desde-marrakech"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
# ---------------------------------------------------------------------------
dict(
slug="que-ver-alrededor-de-merzouga-rissani-khamlia",
lang="es",
title="Qué ver alrededor de Merzouga: Rissani, Khamlia, Dayet Srji y los fósiles de Erfoud",
seo_title="Qué ver alrededor de Merzouga: Rissani, Khamlia y Erfoud",
desc="Los lugares que rodean las dunas del Erg Chebbi: el zoco de Rissani, la música gnawa de Khamlia, el lago estacional Dayet Srji y los talleres de fósiles de Erfoud, con consejos para encajarlos en tu viaje.",
category="Itineraries", category_url="/travel-guides/",
image="moroccan-musicians-traditional-dress",
published="2026-12-30", updated=None,
destinations=[],
intro="La mayoría de viajeros llega a Merzouga con un objetivo claro: las dunas del Erg Chebbi. Pero alrededor del desierto hay pueblos, mercados y paisajes que explican mucho mejor la región del Tafilalet. Esta guía repasa los lugares más interesantes cerca de Merzouga y cómo encajarlos según los días que tengas.",
key_answer="<p><strong>En resumen:</strong> cerca de Merzouga merecen la pena Khamlia (pueblo de música gnawa, a pocos kilómetros al sur), Rissani (zoco tradicional y cuna de la dinastía alauí, a unos 40 km), el lago estacional Dayet Srji (solo tiene agua tras lluvias abundantes) y Erfoud (talleres de fósiles y mármol negro). En una escapada de dos días suele dar tiempo, como mucho, a una parada breve en Erfoud; para el resto conviene una noche más.</p>",
body="""
<h2 id="khamlia">Khamlia: la música gnawa junto a las dunas</h2>
<p>A pocos kilómetros al sur de Merzouga, Khamlia es un pueblo pequeño conocido por sus grupos de música gnawa, una tradición de raíces subsaharianas que la UNESCO inscribió en 2019 en su lista de Patrimonio Cultural Inmaterial. Las visitas suelen incluir un té y una actuación breve con guembri y qraqeb. Para conocer mejor la cultura marroquí, consulta nuestra guía (en inglés) sobre <a href="/articles/moroccan-culture-traditions-food/">cultura, tradiciones y gastronomía de Marruecos</a>.</p>

<h2 id="rissani">Rissani: zoco y cuna de la dinastía alauí</h2>
<p>Rissani fue heredera de Siyilmasa, una gran ciudad caravanera del comercio transahariano, y de esta región salió la dinastía alauí que reina hoy en Marruecos. Su zoco, especialmente animado los días de mercado, es uno de los más auténticos del sur. Cerca se encuentran el mausoleo de Mulay Ali Cherif y varios ksour de adobe.</p>

<h2 id="dayet-srji">Dayet Srji: un lago que aparece y desaparece</h2>
<p>Al oeste de las dunas, Dayet Srji es normalmente una llanura de barro seco. Tras inviernos o primaveras lluviosos se llena de agua y puede atraer aves acuáticas, a veces flamencos. Es un fenómeno irregular: conviene preguntar en Merzouga si tiene agua antes de desplazarse.</p>

<h2 id="erfoud">Erfoud: fósiles y mármol negro</h2>
<p>Erfoud es la última ciudad antes de las dunas para quien llega desde el norte. Es famosa por sus fósiles marinos (amonites, trilobites, ortoceras) y por la piedra oscura pulida con la que se fabrican mesas y lavabos. Si compras, pregunta si la pieza es auténtica o reconstruida.</p>

<h2 id="tabla">Distancias y tiempo recomendado</h2>
<div class="table-wrap"><table>
<caption>Lugares cerca de Merzouga (distancias aproximadas)</caption>
<thead><tr><th scope="col">Lugar</th><th scope="col">Distancia aprox. desde Merzouga</th><th scope="col">Tiempo recomendado</th></tr></thead>
<tbody>
<tr><td>Khamlia</td><td>7 km</td><td>1 hora</td></tr>
<tr><td>Dayet Srji</td><td>Junto a las dunas, al oeste</td><td>1 hora (si tiene agua)</td></tr>
<tr><td>Rissani</td><td>40 km</td><td>2–3 horas</td></tr>
<tr><td>Erfoud</td><td>55 km</td><td>1–2 horas</td></tr>
</tbody></table></div>

<h2 id="como-encajarlo">Cómo encajarlo según tus días</h2>
<ul>
<li><strong>Dos días desde Fez:</strong> el primer día está dedicado a la carretera y se llega a Merzouga para el atardecer, así que lo realista es una parada breve en Erfoud. Explicamos la ruta en nuestra guía de la <a href="/articles/excursion-2-dias-fez-desierto-merzouga/">excursión de 2 días de Fez al desierto</a>.</li>
<li><strong>Tres días o más:</strong> una noche extra permite recorrer Khamlia, Rissani y Dayet Srji con calma, por ejemplo en 4x4.</li>
<li><strong>Circuitos largos:</strong> si vienes desde Marrakech o sigues hacia el sur, consulta nuestra guía (en inglés) sobre <a href="/articles/sahara-desert-morocco-guide/">el desierto del Sahara en Marruecos</a>.</li>
</ul>

<div class="callout"><strong>Conviene saber</strong><p>Pide permiso antes de fotografiar a las personas en los pueblos y mercados, y lleva efectivo en monedas pequeñas para compras y propinas.</p></div>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Se puede visitar Khamlia sin guía?</summary><p>Sí, está a pocos kilómetros de Merzouga, pero ir con un guía local facilita el contacto con los músicos y la visita.</p></details>
<details><summary>¿Qué día hay mercado en Rissani?</summary><p>El zoco funciona varios días a la semana; pregunta en tu alojamiento los días de mercado más animados antes de ir.</p></details>
<details><summary>¿Siempre hay flamencos en Dayet Srji?</summary><p>No. Depende de que el lago tenga agua, lo que solo ocurre tras lluvias abundantes, y de las migraciones.</p></details>
</div>

<h2 id="para-terminar">¿Cuánto tiempo necesitas de verdad?</h2>
<p>Si solo quieres las dunas, una noche basta; si quieres entender la región, suma un día. Para una escapada corta, el <a href="https://viajerosamarrakech.com/project/tour-de-2-dias-al-desierto-de-merzouga-desde-fez/">tour de 2 días desde Fez a Merzouga</a> de Viajeros a Marrakech recorre Ifrane, Azrou, Midelt y Erfoud antes de la noche en el Erg Chebbi; pregunta al reservar si es posible añadir alguna de estas paradas o una noche más.</p>
""",
related=["excursion-2-dias-fez-desierto-merzouga", "sahara-desert-morocco-guide", "moroccan-culture-traditions-food"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
# ---------------------------------------------------------------------------
dict(
slug="ruta-7-dias-marrakech-desierto-valle-del-draa",
lang="es",
title="Ruta de 7 días desde Marrakech al desierto: ida por el Dades y vuelta por el valle del Draa",
seo_title="Ruta de 7 días desde Marrakech al desierto de Merzouga",
desc="Cómo es un circuito circular de una semana desde Marrakech: dos días en la ciudad, el Tizi n'Tichka, el Dades y el Todra, una noche en las dunas de Merzouga y el regreso por el Anti Atlas, el valle del Draa y Telouet.",
category="Itineraries", category_url="/travel-guides/",
image="atlas-mountains-winding-road",
published="2026-12-30", updated=None,
destinations=[],
intro="Una semana es la duración más habitual para un primer viaje a Marruecos con el desierto incluido. Desde Marrakech, la forma más completa de aprovecharla es un circuito que va al Sahara por una ruta y vuelve por otra. Esta guía explica cómo se reparten los días, qué se ve en cada tramo y qué conviene saber antes de reservar.",
key_answer="<p><strong>En resumen:</strong> un circuito de siete días desde Marrakech suele dedicar dos días a la ciudad, cruzar el Alto Atlas por el Tizi n'Tichka hasta las gargantas del Dades, seguir por el Todra y Erfoud hasta una noche en las dunas de Merzouga, y regresar por Rissani, el Anti Atlas, N'Kob y el valle del Draa hasta Ouarzazate, con Ait Ben Haddou y Telouet el último día de ruta. Tres jornadas tienen muchas horas de carretera, por lo que lo habitual es hacerlo con conductor.</p>",
body="""
<h2 id="por-que-circular">Por qué ir por una ruta y volver por otra</h2>
<p>Muchas rutas cortas al desierto repiten el eje Dades–Todra a la ida y a la vuelta. Con siete días se puede cerrar un bucle: subir por el norte del Atlas y regresar por el sur, de modo que cada jornada trae paisajes nuevos. Si es tu primera vez en la ciudad, nuestra <a href="/articles/marrakech-travel-guide/">guía de Marrakech</a> (en inglés) te ayudará a aprovechar los dos primeros días.</p>

<h2 id="etapas">Las etapas, día a día</h2>
<div class="table-wrap"><table>
<caption>Reparto habitual de un circuito de 7 días desde Marrakech (distancias aproximadas)</caption>
<thead><tr><th scope="col">Día</th><th scope="col">Etapa</th><th scope="col">Lo esencial</th></tr></thead>
<tbody>
<tr><td>1</td><td>Llegada a Marrakech</td><td>Paseo por la medina</td></tr>
<tr><td>2</td><td>Marrakech</td><td>Koutoubia, tumbas saadíes, palacios de la Bahía y El Badi, Majorelle</td></tr>
<tr><td>3</td><td>Marrakech → Dades (unos 330 km)</td><td>Tizi n'Tichka, Ait Ben Haddou, Skoura, valle de las Rosas</td></tr>
<tr><td>4</td><td>Dades → Merzouga (unos 300 km)</td><td>Gargantas del Todra, Erfoud, noche en el Erg Chebbi</td></tr>
<tr><td>5</td><td>Merzouga → Ouarzazate (unos 360 km)</td><td>Rissani, Alnif, N'Kob, valle del Draa, Tizi n'Tinififft</td></tr>
<tr><td>6</td><td>Ouarzazate → Marrakech (unos 200 km)</td><td>Ait Ben Haddou, kasbah de Telouet</td></tr>
<tr><td>7</td><td>Marrakech</td><td>Tiempo libre y traslado al aeropuerto</td></tr>
</tbody></table></div>

<h2 id="alto-atlas">El Alto Atlas y la ruta de las kasbahs</h2>
<p>El tercer día cruza el Tizi n'Tichka, a unos 2.260 metros, y baja hacia Ait Ben Haddou, el ksar de adobe Patrimonio Mundial que ha servido de escenario a numerosas películas. La tarde sigue por el oasis de Skoura y el valle de las Rosas hasta las gargantas del Dades.</p>

<h2 id="desierto">El desierto de Merzouga</h2>
<p>Tras las gargantas del Todra y una parada en Erfoud, famosa por su mármol negro con fósiles, se llega a Merzouga para el paseo en dromedario al atardecer y la noche en un campamento del Erg Chebbi. Para saber qué esperar, lee nuestra guía (en inglés) sobre <a href="/articles/sahara-desert-morocco-guide/">el desierto del Sahara en Marruecos</a>, y si te interesan los alrededores, la de <a href="/articles/que-ver-alrededor-de-merzouga-rissani-khamlia/">qué ver alrededor de Merzouga</a>.</p>

<h2 id="vuelta">La vuelta por el sur</h2>
<p>El quinto día es el más diferente: desde Rissani la carretera atraviesa el Anti Atlas por Alnif, conocida por sus trilobites, Tazzarine y N'Kob, con sus numerosas kasbahs, antes de llegar al palmeral del Draa y subir el Tizi n'Tinififft, a unos 1.660 metros, hasta Ouarzazate. El sexto día vuelve a Ait Ben Haddou y visita la kasbah de Telouet, antiguo palacio de la familia Glaoui, antes de regresar a Marrakech por el Tichka.</p>

<div class="callout"><strong>Conviene saber</strong><p>Los días 3, 4 y 5 concentran muchas horas de carretera. Pide el itinerario detallado, confirma el tipo de carpa en el desierto y revisa qué comidas y entradas están incluidas.</p></div>

<h2 id="cuando">Cuándo hacerlo</h2>
<p>Primavera y otoño son las mejores épocas. En invierno el Tichka puede tener nieve y las noches del desierto son frías; en verano el calor del sur obliga a madrugar. Si te interesa una versión más larga que incluya el norte y las ciudades imperiales, consulta nuestro <a href="/articles/circuito-10-dias-marruecos-desde-marrakech/">circuito de 10 días desde Marrakech</a>.</p>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Se puede hacer en menos días?</summary><p>Sí, existen versiones de 3, 4 o 5 días desde Marrakech, pero suelen repetir carretera y dejar fuera el valle del Draa y Telouet.</p></details>
<details><summary>¿Cuántas noches se pasan en el desierto?</summary><p>Normalmente una, en un campamento del Erg Chebbi.</p></details>
<details><summary>¿Es mejor ir por libre?</summary><p>Es posible, pero implica conducir muchas horas en carreteras de montaña. Un circuito con conductor simplifica la logística.</p></details>
</div>

<h2 id="para-terminar">¿Cómo comparar propuestas?</h2>
<p>Fíjate en si la vuelta repite o no el camino de ida, en el tipo de alojamiento y en lo que incluye cada día. Como referencia, el <a href="https://viajerosamarrakech.com/project/tour-de-7-dias-desde-marrakech-al-desierto/">Tour de 7 días desde Marrakech al desierto</a> de Viajeros a Marrakech publica este mismo bucle día a día, con guías de habla hispana y noche en carpa privada en Merzouga.</p>
""",
related=["que-ver-alrededor-de-merzouga-rissani-khamlia", "circuito-10-dias-marruecos-desde-marrakech", "sahara-desert-morocco-guide"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
# ---------------------------------------------------------------------------
dict(
slug="decor-mariage-nord-maroc-scenographie",
lang="fr",
title="Décor de mariage dans le Nord du Maroc : comment se construit une scénographie",
seo_title="Décor de mariage au Maroc : guide de la scénographie",
desc="Scène, fleurs, lumière, tables : comment se conçoit le décor d'un mariage à Tanger et dans le Nord du Maroc, selon le lieu, la saison et les différentes soirées de la fête.",
category="Culture", category_url="/culture/",
image="marrakech-riad-courtyard-pool",
published="2026-12-30", updated=None,
destinations=[],
intro="Dans un mariage marocain, le décor ne se limite pas à quelques bouquets sur les tables. Il donne le ton de la soirée, met en valeur les entrées de la mariée et sert de cadre à des centaines de photos. Ce guide explique comment se construit une scénographie de réception dans le Nord du Maroc, de la salle vide jusqu'à l'arrivée des invités.",
key_answer="<p><strong>En bref :</strong> une scénographie de mariage part du lieu, pas d'un catalogue. On définit d'abord le plan (scène, tables, piste, circulation), puis une palette de deux ou trois couleurs, avant de travailler quatre piliers : la scène et le salon des mariés, les fleurs, la lumière et le dressage des tables. Dans le Nord, le vent, l'humidité du soir et la haute saison d'été pèsent sur les choix ; réservez le décorateur dès que la date et le lieu sont fixés.</p>",
body="""
<h2 id="scenographie">Ce que recouvre la scénographie d'un mariage</h2>
<p>Le mot peut sembler technique, mais l'idée est simple : organiser un espace pour qu'il raconte une ambiance. Pour un mariage, la scénographie englobe la disposition des tables et de la scène, les volumes (drapés, ciel de salle, arches), la lumière, les fleurs et le parcours des invités, de l'entrée jusqu'à leur place. Un décor réussi est cohérent : chaque élément répond aux autres au lieu de s'additionner.</p>
<p>Dans un mariage marocain, cette cohérence compte d'autant plus que la soirée est longue et rythmée par plusieurs entrées de la mariée. Pour situer le décor dans l'ensemble de la préparation, notre guide de <a href="/articles/organisation-mariage-tanger-wedding-planning/">l'organisation d'un mariage à Tanger</a> reprend le calendrier complet.</p>

<h2 id="partir-du-lieu">Partir du lieu de réception</h2>
<p>Le lieu décide d'une grande partie du décor avant même le choix des couleurs. Les trois grands types de lieux du Nord n'appellent pas les mêmes réponses.</p>
<table>
<thead><tr><th>Lieu</th><th>Atouts</th><th>Contraintes</th><th>Priorité du décor</th></tr></thead>
<tbody>
<tr><td>Salle d'hôtel ou salle des fêtes</td><td>Couvert, climatisé, mobilier fourni</td><td>Espaces souvent neutres, plafonds très hauts ou très bas</td><td>Habiller les volumes et remplacer l'éclairage d'origine</td></tr>
<tr><td>Villa ou riad</td><td>Architecture et charme existants</td><td>Capacité limitée, logistique à prévoir, règles de voisinage</td><td>Mettre en valeur l'existant, créer plusieurs ambiances</td></tr>
<tr><td>Jardin ou terrasse</td><td>Lumière naturelle, végétation, vue</td><td>Vent, humidité, sol, météo</td><td>Stabilité des éléments, éclairage du soir, plan B</td></tr>
</tbody>
</table>
<p>Quel que soit le lieu, visitez-le à l'heure prévue de la réception avec le décorateur : c'est le moment de repérer la lumière, les prises électriques, les accès pour le matériel et les horaires d'installation autorisés.</p>

<h2 id="plan">Le plan d'implantation, avant les fleurs</h2>
<p>Le décor commence sur un plan. On place d'abord le point focal, presque toujours la scène avec le salon des mariés, puis les tables, la piste de danse, l'emplacement de l'orchestre et les coulisses où la mariée change de tenue. Trois parcours doivent rester libres toute la soirée : celui des mariés (y compris pour une entrée en <em>amaria</em>), celui du service et celui des invités vers les sorties.</p>
<p>Testez ensuite la vue depuis les tables les plus éloignées. Une estrade, un éclairage dédié ou un léger réagencement suffit souvent à rendre la scène visible de partout.</p>

<h2 id="quatre-piliers">Les quatre piliers du décor</h2>
<h3>La scène et le salon des mariés</h3>
<p>C'est l'élément le plus photographié. Il comprend l'assise (canapé, fauteuils, banquette), le fond de scène (mur floral, drapés, panneau sculpté, structure lumineuse) et souvent une estrade. Comme la mariée change plusieurs fois de tenue, un fond trop marqué peut jurer avec certaines d'entre elles ; un décor plus neutre, enrichi par la lumière et les fleurs, s'adapte mieux.</p>
<h3>Les fleurs</h3>
<p>Naturelles, artificielles ou un mélange des deux : beaucoup de décors utilisent des fleurs artificielles de qualité pour les grandes structures vues de loin et des fleurs fraîches pour ce qui se voit de près, comme les centres de table et la table d'honneur. En été, la chaleur abîme vite les compositions fraîches, d'où l'intérêt d'une installation au dernier moment.</p>
<h3>La lumière</h3>
<p>Elle est souvent prévue en dernier, alors que c'est elle qui décide de ce que verront les invités une fois la nuit tombée. On distingue l'éclairage d'ambiance, chaud et tamisé, la mise en lumière des points forts (scène, arche, gâteau) et les détails (bougies, lanternes, guirlandes). Pensez aux photos : une lumière chaude et suffisante sur les visages vaut mieux qu'un effet coloré spectaculaire.</p>
<h3>Le dressage des tables</h3>
<p>Les invités passent des heures à leur table : c'est là qu'ils regardent le décor de plus près. Une base neutre (blanc, ivoire, lin) et une seule couche « vedette » (nappe, vaisselle ou centre de table) donnent un résultat plus élégant qu'une accumulation. Coordonnez-vous avec le traiteur sur la vaisselle et l'espace nécessaire pour les plats ; notre article sur <a href="/articles/traiteur-tanger-mariage-reception/">le rôle du traiteur à Tanger</a> détaille ce point.</p>

<h2 id="specificites-nord">Ce qui change dans le Nord du Maroc</h2>
<ul>
<li><strong>Le vent</strong> : en extérieur, surtout près du détroit, préférez des compositions basses et lestées, fixez les voilages et remplacez les bougies nues par des photophores ou des LED.</li>
<li><strong>L'humidité du soir</strong> : elle peut affecter tissus, papeterie et éclairages en plein air.</li>
<li><strong>La haute saison</strong> : en été, décorateurs et lieux sont très demandés ; il faut réserver tôt.</li>
<li><strong>L'architecture</strong> : villas de la Vieille Montagne, jardins face à la mer, patios de médina offrent des fonds naturels qu'il vaut mieux sublimer que masquer.</li>
</ul>

<h2 id="plusieurs-soirees">Un décor par soirée : fiançailles, henné, mariage</h2>
<p>Beaucoup de familles organisent plusieurs réceptions. Chacune mérite son propre décor plutôt qu'une copie réduite de la grande soirée.</p>
<ul>
<li><strong>Les fiançailles</strong> : un coin des fiancés, une table des présents et une entrée soignée suffisent souvent.</li>
<li><strong>Le henné</strong> : une ambiance de salon, avec coussins, plateaux et lumière douce, sans oublier un éclairage net pour la <em>nqacha</em> qui dessine.</li>
<li><strong>Le mariage</strong> : la vraie scénographie, avec scène, allée, tables et mise en lumière des entrées.</li>
</ul>
<p>Un fil conducteur (une couleur, une fleur, un motif) relie les trois soirées sans qu'elles se ressemblent.</p>

<div class="callout"><strong>Conseil</strong><p>Gardez une dizaine d'images d'inspiration seulement et notez pour chacune ce qui vous plaît (couleur, lumière, forme). Le décorateur pourra transposer l'essentiel à votre lieu plutôt que copier une photo prise ailleurs.</p></div>

<h2 id="calendrier">Le calendrier du décor</h2>
<ul>
<li><strong>Dès que la date et le lieu sont fixés</strong> : premiers contacts et vérification des disponibilités.</li>
<li><strong>Plusieurs mois avant</strong> : inspirations, visite du lieu, première proposition d'ambiance et réservation.</li>
<li><strong>Quelques mois avant</strong> : ajustements, coordination avec le traiteur et le lieu, décor des autres soirées.</li>
<li><strong>Un mois avant</strong> : liste définitive des éléments, nombre de tables, horaires de montage et de démontage.</li>
<li><strong>Le jour J</strong> : installation avant l'arrivée des invités, vérifiée par une personne de confiance.</li>
</ul>

<h2 id="questions">Les questions à poser au décorateur</h2>
<ul>
<li>Quels éléments sont inclus : scène, fleurs, lumière, tables, allée ?</li>
<li>Quelles fleurs sont naturelles et lesquelles sont artificielles ?</li>
<li>Peut-on voir des réalisations dans des lieux comparables au nôtre ?</li>
<li>Combien de temps faut-il pour le montage et qui sera présent sur place ?</li>
<li>Qu'est-ce qui est prévu en cas de météo défavorable pour une réception en extérieur ?</li>
</ul>

<h2 id="faq">FAQ : décor de mariage dans le Nord du Maroc</h2>
<div class="faq">
<details><summary>Quand faut-il réserver la décoration d'un mariage ?</summary><p>Dès que la date et le lieu sont connus. Pour un mariage d'été, les décorateurs les plus demandés ont souvent un agenda chargé plusieurs mois à l'avance.</p></details>
<details><summary>Peut-on décorer un jardin exposé au vent ?</summary><p>Oui, à condition d'adapter le décor : compositions basses et lestées, structures fixées, éclairage protégé et solution de repli décidée à l'avance.</p></details>
<details><summary>Faut-il un décor différent pour le henné ?</summary><p>C'est préférable. Le henné est souvent plus intime et se vit assis : une ambiance de salon convient mieux qu'une grande scène.</p></details>
<details><summary>Louer ou acheter les éléments du décor ?</summary><p>Pour les grandes pièces utilisées une seule fois, la location est généralement plus simple et plus économique ; l'achat se justifie surtout pour les objets que vous souhaitez garder.</p></details>
</div>

<h2 id="pour-finir">Par quoi commencer pour votre décor ?</h2>
<p>Commencez par trois choses : des photos de votre lieu à l'heure de la réception, deux ou trois couleurs, et une dizaine d'images qui vous ressemblent. Avec ces éléments, un professionnel peut déjà proposer une ambiance réaliste. Pour une réception à Tanger ou dans le Nord, Luxury Events by Fouad présente sa démarche de <a href="https://luxuryeventsbyfouad.com/decoration-scenographie/">décoration et scénographie à Tanger</a>, de l'inspiration jusqu'à l'installation sur place.</p>
""",
related=["organisation-mariage-tanger-wedding-planning", "traiteur-tanger-mariage-reception", "moroccan-culture-traditions-food"],
external=("Visit Morocco (Office national marocain du tourisme) : Tanger", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="mariage-mixte-maroc-concilier-deux-cultures",
lang="fr",
title="Mariage mixte au Maroc : concilier deux cultures dans une même fête",
seo_title="Mariage mixte au Maroc : organiser une fête entre deux cultures",
desc="Traditions marocaines, invités venus d'Europe, langues, déroulé et démarches : comment organiser un mariage mixte au Maroc qui parle aux deux familles.",
category="Culture", category_url="/culture/",
image="moroccan-tea-ceremony-tafilalet",
published="2026-12-30", updated=None,
destinations=[],
intro="De plus en plus de couples qui se marient au Maroc réunissent deux cultures : un conjoint marocain et l'autre européen, deux familles qui ne parlent pas toujours la même langue, des invités qui découvrent pour la première fois un mariage marocain. Ce guide aborde ce que cela change concrètement dans l'organisation, et comment construire une fête où chacun se retrouve.",
key_answer="<p><strong>En bref :</strong> pour réussir un mariage mixte au Maroc, réglez d'abord les démarches administratives auprès des autorités compétentes et des consulats concernés, plusieurs mois à l'avance. Ensuite, choisissez avec les deux familles les traditions à garder, prévoyez un déroulé expliqué aux invités étrangers, pensez à la langue (animation, livret, signalétique) et à la logistique des voyageurs. Un coordinateur unique facilite beaucoup les échanges entre familles et prestataires.</p>",
body="""
<h2 id="demarches">Commencer par les démarches, pas par la fête</h2>
<p>C'est le point qui demande le plus d'anticipation. Les démarches pour un mariage mixte dépendent de la nationalité de chacun, du pays de résidence et du type de mariage envisagé. Elles peuvent impliquer plusieurs administrations et des documents à faire traduire ou légaliser. Renseignez-vous directement auprès des autorités marocaines compétentes et du consulat du pays concerné, et vérifiez la liste des pièces à fournir plusieurs mois avant la date envisagée. Ne vous fiez pas aux informations de seconde main : elles changent et varient selon les situations.</p>
<p>Ce n'est qu'une fois ce cadre clarifié qu'il devient raisonnable de réserver un lieu et des prestataires.</p>

<h2 id="traditions">Choisir ensemble les traditions à garder</h2>
<p>Un mariage marocain comporte souvent plusieurs temps forts : fiançailles, hammam, soirée du henné, grande réception avec changements de tenue de la mariée, entrée en <em>amaria</em>, musique traditionnelle. Un mariage mixte peut tous les garder, en adapter certains ou en ajouter d'autres venus de l'autre culture.</p>
<ul>
<li><strong>Listez les incontournables de chaque famille</strong> : souvent un ou deux éléments comptent vraiment pour chacune.</li>
<li><strong>Cherchez les ponts</strong> : une robe blanche peut trouver sa place parmi les tenues traditionnelles, un discours ou une première danse peuvent s'insérer entre deux entrées.</li>
<li><strong>Évitez la juxtaposition</strong> : mieux vaut un déroulé cohérent qu'une succession de séquences qui ne se parlent pas.</li>
</ul>
<p>Pour mieux comprendre les usages et l'hospitalité marocaine, les proches qui découvrent le pays peuvent lire notre guide (en anglais) sur <a href="/articles/moroccan-culture-traditions-food/">la culture et les traditions du Maroc</a>.</p>

<h2 id="deroule">Un déroulé pensé pour tous les invités</h2>
<p>Pour des invités habitués à des mariages plus courts, une soirée marocaine peut surprendre : accueil prolongé, repas servi tard, absences de la mariée pendant les changements de tenue, fête qui se poursuit tard dans la nuit. Rien de tout cela n'est un problème si c'est expliqué.</p>
<ul>
<li>Envoyez avant le voyage un petit guide du déroulé : horaires approximatifs, moments forts, tenue conseillée.</li>
<li>Prévoyez des temps de transition animés pendant les changements de tenue.</li>
<li>Placez les invités étrangers près de proches bilingues qui pourront leur expliquer ce qui se passe.</li>
</ul>

<h2 id="langues">La question des langues</h2>
<p>Darija, arabe, amazigh, français, espagnol, anglais : dans un mariage mixte, plusieurs langues se croisent. Quelques choix simples aident :</p>
<ul>
<li>Un animateur ou un maître de cérémonie capable de passer d'une langue à l'autre.</li>
<li>Une signalétique et un plan de table bilingues.</li>
<li>Des discours courts, éventuellement traduits ou résumés.</li>
<li>Un livret ou une page en ligne expliquant les traditions de la soirée.</li>
</ul>

<h2 id="menu-musique">Menu et musique : deux terrains de rencontre</h2>
<p>Le repas et la musique sont les moments où les deux cultures se rencontrent le plus facilement. Un menu traditionnel peut être complété par quelques plats plus familiers pour les invités étrangers ; notre article sur <a href="/articles/traiteur-tanger-mariage-reception/">le traiteur de mariage à Tanger</a> présente les formats possibles. Côté musique, alterner orchestre, troupe traditionnelle et DJ permet à chacun de trouver son moment sur la piste.</p>

<h2 id="logistique">La logistique des invités qui voyagent</h2>
<ul>
<li>Annoncez la date très tôt : les billets pour l'été montent vite.</li>
<li>Proposez une sélection d'hébergements proches du lieu et des transferts le soir de la fête.</li>
<li>Désignez un référent pour accueillir les invités étrangers et répondre à leurs questions.</li>
<li>Rappelez les informations pratiques : monnaie, météo, distances, tenue.</li>
</ul>
<p>Notre guide de <a href="/articles/organisation-mariage-tanger-wedding-planning/">l'organisation d'un mariage à Tanger</a> détaille aussi l'accueil des invités venus de loin.</p>

<div class="callout"><strong>Conseil</strong><p>Organisez une rencontre entre les deux familles, en personne ou en visioconférence, avant de fixer le programme. Beaucoup de malentendus disparaissent quand chacun a pu expliquer ce qui compte pour lui.</p></div>

<h2 id="coordination">Pourquoi un coordinateur unique aide</h2>
<p>Dans un mariage mixte, les échanges se font souvent à distance, en plusieurs langues et avec deux familles aux habitudes différentes. Un interlocuteur unique, qu'il s'agisse d'un proche organisé ou d'un professionnel, centralise les décisions, traduit les attentes des uns et des autres auprès des prestataires et tient le déroulé le jour J.</p>

<h2 id="faq">FAQ : mariage mixte au Maroc</h2>
<div class="faq">
<details><summary>Combien de temps à l'avance faut-il préparer un mariage mixte au Maroc ?</summary><p>Prévoyez large, surtout pour les démarches : renseignez-vous plusieurs mois avant la date auprès des autorités et des consulats concernés, puis réservez le lieu et les prestataires dès que le cadre est clair.</p></details>
<details><summary>Peut-on combiner traditions marocaines et européennes dans la même soirée ?</summary><p>Oui. Beaucoup de couples intègrent par exemple une robe blanche, un discours ou une première danse à un déroulé marocain. L'essentiel est de construire un programme cohérent et expliqué aux invités.</p></details>
<details><summary>Comment aider les invités étrangers à profiter de la fête ?</summary><p>Envoyez un petit guide du déroulé avant le voyage, prévoyez une signalétique bilingue et placez-les près de proches qui pourront leur expliquer les traditions.</p></details>
</div>

<h2 id="pour-finir">Comment faire de deux cultures une seule fête ?</h2>
<p>En partant de ce qui compte pour chaque famille, en expliquant les traditions plutôt qu'en les imposant, et en préparant la logistique avec un temps d'avance. Pour structurer la préparation étape par étape (date, budget, lieu, prestataires), le guide de Luxury Events by Fouad sur l'<a href="https://luxuryeventsbyfouad.com/organiser-mariage-maroc/">organisation de mariage au Maroc</a> propose un calendrier mois par mois et aborde le cas des couples dont un conjoint vit à l'étranger.</p>
""",
related=["organisation-mariage-tanger-wedding-planning", "traiteur-tanger-mariage-reception", "moroccan-culture-traditions-food"],
external=("Visit Morocco (Office national marocain du tourisme)", "https://www.visitmorocco.com/fr"),
),
# ---------------------------------------------------------------------------
dict(
slug="traiteur-evenement-tanger-receptions-privees-professionnelles",
lang="fr",
title="Traiteur pour événement à Tanger : réceptions privées et professionnelles",
seo_title="Traiteur pour événement à Tanger : guide pratique",
desc="Anniversaire, fête de famille, séminaire, inauguration : comment choisir le format, préparer le menu et travailler avec un traiteur pour un événement à Tanger.",
category="Culture", category_url="/culture/",
image="moroccan-tea-mint-leaves",
published="2026-12-30", updated=None,
destinations=[],
intro="On associe souvent le traiteur au mariage, mais à Tanger, beaucoup d'autres occasions réunissent des dizaines, voire des centaines d'invités : fêtes de famille, réussites, anniversaires, séminaires, inaugurations, dîners d'entreprise. Ce guide explique comment préparer ce type d'événement avec un traiteur, du premier échange jusqu'au service.",
key_answer="<p><strong>En bref :</strong> pour un événement à Tanger, commencez par fixer le format (dîner assis, buffet, cocktail ou pause café), le nombre d'invités et le lieu. Transmettez ensuite au traiteur un brief écrit avec la date, les horaires, les contraintes du lieu et les régimes particuliers. Demandez un devis détaillé qui précise les plats, les quantités, le personnel et le matériel, et confirmez le nombre définitif d'invités quelques jours avant.</p>",
body="""
<h2 id="occasions">Les occasions les plus courantes</h2>
<ul>
<li><strong>Les fêtes de famille</strong> : naissance, réussite scolaire, anniversaire, retour d'un proche, fête religieuse.</li>
<li><strong>Les réceptions privées</strong> : dîner entre amis, fiançailles intimes, soirée du henné à la maison.</li>
<li><strong>Les événements professionnels</strong> : séminaires, formations, inaugurations, lancements de produit, dîners d'entreprise.</li>
</ul>
<p>Pour un mariage, le déroulé et les attentes sont différents ; notre article sur <a href="/articles/traiteur-tanger-mariage-reception/">le traiteur de mariage à Tanger</a> détaille ce cas particulier.</p>

<h2 id="formats">Choisir le bon format</h2>
<table>
<thead><tr><th>Format</th><th>Ambiance</th><th>Idéal pour</th><th>Point d'attention</th></tr></thead>
<tbody>
<tr><td>Dîner assis</td><td>Formel, confortable</td><td>Fête de famille, dîner d'affaires</td><td>Personnel de service suffisant</td></tr>
<tr><td>Buffet</td><td>Convivial, varié</td><td>Séminaire, grande fête de famille</td><td>Nombre de stations pour éviter les files</td></tr>
<tr><td>Cocktail</td><td>Debout, animé</td><td>Inauguration, lancement, soirée entre amis</td><td>Quantités suffisantes si aucun repas ne suit</td></tr>
<tr><td>Pause café</td><td>Rapide</td><td>Formation, conférence</td><td>Service très rapide, horaires stricts</td></tr>
</tbody>
</table>

<h2 id="brief">Préparer un brief clair</h2>
<p>Un traiteur ne peut proposer un devis juste qu'avec des informations précises. Préparez :</p>
<ul>
<li>la date, les horaires et le lieu (domicile, salle, hôtel, locaux d'entreprise, jardin) ;</li>
<li>le nombre approximatif d'invités, enfants compris, et sa marge de variation ;</li>
<li>le format souhaité et les plats incontournables ;</li>
<li>les régimes particuliers : végétarien, allergies, sans gluten, sucre limité ;</li>
<li>ce que le lieu fournit déjà : cuisine, vaisselle, tables, nappage.</li>
</ul>

<h2 id="menu">Composer le menu</h2>
<p>La cuisine marocaine se prête à tous les formats : grands plats à partager pour un dîner familial (tajines, méchoui, couscous), pièces en format bouchée pour un cocktail (mini pastillas, briouates, brochettes), plateaux de pâtisseries avec le thé à la menthe. Pour un public international, un mélange de plats marocains et internationaux permet à chacun de trouver son bonheur. Les invités qui découvrent le pays apprécieront aussi quelques explications ; notre guide (en anglais) sur <a href="/articles/moroccan-culture-traditions-food/">la culture et la cuisine marocaines</a> peut les y aider.</p>

<h2 id="lieu">Les contraintes du lieu</h2>
<ul>
<li><strong>À domicile</strong> : vérifiez la place en cuisine, l'espace pour dresser et le stockage.</li>
<li><strong>Dans une salle ou un hôtel</strong> : le traiteur est-il libre ou imposé ? Des frais de cuisine s'appliquent-ils ?</li>
<li><strong>Dans des locaux d'entreprise</strong> : accès, horaires, ascenseurs, sécurité.</li>
<li><strong>En extérieur</strong> : vent, chaleur, solution de repli en cas de pluie.</li>
</ul>

<div class="callout"><strong>Conseil</strong><p>Pour un événement professionnel, transmettez au traiteur le programme minute par minute. Une pause café qui démarre dix minutes trop tard décale toute une journée de conférence.</p></div>

<h2 id="devis">Lire et comparer les devis</h2>
<ul>
<li>Liste détaillée des plats et des quantités par personne.</li>
<li>Nombre de serveurs et horaires de présence.</li>
<li>Matériel inclus : vaisselle, nappage, tables hautes, plats de présentation.</li>
<li>Installation, service, débarrassage et rangement.</li>
<li>Conditions de réservation, d'acompte et de modification du nombre d'invités.</li>
</ul>

<h2 id="jour-j">Le jour de l'événement</h2>
<p>Désignez une personne de contact pour accueillir l'équipe du traiteur, confirmer les horaires et régler les imprévus. Les hôtes peuvent ainsi se consacrer à leurs invités.</p>

<h2 id="faq">FAQ : traiteur pour événement à Tanger</h2>
<div class="faq">
<details><summary>Combien de temps à l'avance faut-il réserver un traiteur ?</summary><p>Dès que la date et le lieu sont connus. Les périodes chargées, notamment l'été, se remplissent vite ; pour un événement professionnel, prévoyez aussi le temps de validation interne du devis.</p></details>
<details><summary>Un traiteur peut-il intervenir à domicile ?</summary><p>Oui, à condition de vérifier ensemble l'espace en cuisine, le stockage et l'organisation du service.</p></details>
<details><summary>Peut-on combiner cuisine marocaine et internationale ?</summary><p>Oui, c'est fréquent, en particulier pour les événements qui accueillent des invités étrangers.</p></details>
</div>

<h2 id="pour-finir">Par où commencer ?</h2>
<p>Notez la date, le lieu, le nombre d'invités et le format souhaité, puis contactez un ou deux traiteurs avec ces informations. Luxury Events by Fouad propose par exemple un <a href="https://luxuryeventsbyfouad.com/service-traiteur/">service traiteur à Tanger</a> pour les mariages, fiançailles, henné, réceptions privées et événements professionnels, avec un menu composé selon l'événement et les invités.</p>
""",
related=["traiteur-tanger-mariage-reception", "organisation-mariage-tanger-wedding-planning", "moroccan-culture-traditions-food"],
external=("Visit Morocco (Office national marocain du tourisme) : Tanger", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="mariage-bord-de-mer-nord-maroc-choisir-lieu",
lang="fr",
title="Mariage en bord de mer dans le Nord du Maroc : bien choisir un lieu face à la mer",
seo_title="Mariage en bord de mer au Maroc : choisir son lieu",
desc="Villa avec vue, terrasse, jardin sur la côte : atouts, contraintes et questions à poser pour un mariage face à la mer à Tanger et dans le Nord du Maroc.",
category="Culture", category_url="/culture/",
image="ouarzazate-riad-pool-courtyard",
published="2026-12-30", updated=None,
destinations=[],
intro="Entre l'Atlantique et la Méditerranée, le Nord du Maroc offre des cadres spectaculaires pour un mariage face à la mer : villas sur les hauteurs de Tanger, terrasses ouvertes sur le détroit, jardins près des plages. Ce guide aide à évaluer un lieu en bord de mer et à anticiper ses contraintes, pour que la vue reste un atout jusqu'au bout de la soirée.",
key_answer="<p><strong>En bref :</strong> un lieu face à la mer offre un décor naturel exceptionnel, mais il expose au vent, à l'humidité et à la fraîcheur du soir. Visitez-le à l'heure de la réception, vérifiez l'existence d'un espace couvert de repli, la capacité réelle, l'accès et le parking, et prévoyez un décor stable et un éclairage adapté. Réservez tôt : les lieux avec vue sont très demandés en été.</p>",
body="""
<h2 id="atouts">Les atouts d'un lieu face à la mer</h2>
<ul>
<li><strong>Un décor naturel</strong> : la vue fait une grande partie du travail, le décor peut rester plus léger.</li>
<li><strong>La lumière de fin de journée</strong> : idéale pour l'accueil des invités et les photos.</li>
<li><strong>Une ambiance détendue</strong>, appréciée pour un cocktail ou une réception plus intime.</li>
</ul>

<h2 id="contraintes">Les contraintes à anticiper</h2>
<table>
<thead><tr><th>Contrainte</th><th>Conséquence</th><th>Solution</th></tr></thead>
<tbody>
<tr><td>Vent</td><td>Voilages, bougies et compositions instables</td><td>Décor bas et lesté, LED, structures fixées</td></tr>
<tr><td>Humidité du soir</td><td>Tissus et papeterie qui souffrent</td><td>Matériaux adaptés, installation tardive</td></tr>
<tr><td>Fraîcheur nocturne</td><td>Invités âgés frigorifiés</td><td>Espace intérieur, plaids, chauffage d'appoint si autorisé</td></tr>
<tr><td>Pluie hors saison</td><td>Réception compromise</td><td>Salle ou structure couverte de repli</td></tr>
<tr><td>Accès parfois étroits</td><td>Retards, parking difficile</td><td>Navettes, voiturier</td></tr>
</tbody>
</table>
<p>La question du plan de repli est centrale ; nous l'abordons aussi dans notre guide sur <a href="/articles/decor-mariage-nord-maroc-scenographie/">le décor de mariage dans le Nord du Maroc</a>.</p>

<h2 id="visite">Comment visiter un lieu en bord de mer</h2>
<ul>
<li>Venez à l'heure exacte de la réception pour voir la lumière, le coucher du soleil et sentir la température.</li>
<li>Si possible, visitez par une journée ventée : vous verrez comment le lieu se comporte.</li>
<li>Repérez l'endroit où se placeraient la scène, les tables et la piste de danse.</li>
<li>Demandez où se trouve l'espace couvert et quelle est sa capacité.</li>
</ul>

<h2 id="questions">Les questions à poser au propriétaire ou au gérant</h2>
<ul>
<li>Jusqu'à quelle heure la musique est-elle autorisée en extérieur ?</li>
<li>Le lieu dispose-t-il d'une solution couverte incluse dans la location ?</li>
<li>Quels sont les accès pour les prestataires (traiteur, décorateur, orchestre) ?</li>
<li>Combien de places de parking sont disponibles ?</li>
<li>Le lieu propose-t-il un hébergement pour la famille ?</li>
</ul>

<div class="callout"><strong>Conseil</strong><p>Pour profiter de la vue sans subir le vent, beaucoup de couples organisent l'accueil et le cocktail en extérieur au coucher du soleil, puis le dîner et la soirée dansante à l'intérieur ou sous une structure couverte.</p></div>

<h2 id="saison">La saison</h2>
<p>L'été est la période la plus demandée, avec des soirées plus douces mais une forte concurrence pour les lieux. Le printemps et le début de l'automne offrent souvent un bon compromis, avec davantage de disponibilités. En hiver, un lieu en bord de mer reste possible à condition de prévoir une réception principalement couverte. Pour l'ensemble du calendrier de préparation, consultez notre guide de <a href="/articles/organisation-mariage-tanger-wedding-planning/">l'organisation d'un mariage à Tanger</a>.</p>

<h2 id="faq">FAQ : mariage en bord de mer</h2>
<div class="faq">
<details><summary>Le vent est-il vraiment un problème à Tanger ?</summary><p>Il peut l'être, la région du détroit étant exposée aux vents. Il faut donc adapter le décor et prévoir un espace abrité, même en été.</p></details>
<details><summary>Faut-il un espace couvert même en été ?</summary><p>C'est fortement recommandé : il sert de repli en cas de vent fort ou d'averse, et de lieu plus chaud pour la fin de soirée.</p></details>
<details><summary>Quand réserver un lieu face à la mer ?</summary><p>Le plus tôt possible, surtout pour une date d'été : ces lieux sont parmi les plus demandés.</p></details>
</div>

<h2 id="pour-finir">Comment profiter de la mer sans en subir les caprices ?</h2>
<p>En choisissant un lieu qui combine vue et espace couvert, en adaptant le décor au vent et en organisant les moments forts en extérieur au bon moment de la journée. Pour comparer villa, jardin et salle de réception à Tanger, le guide de Luxury Events by Fouad sur le choix d'une <a href="https://luxuryeventsbyfouad.com/salle-mariage-tanger/">salle de mariage à Tanger</a> détaille les critères qui comptent et les facteurs qui font varier le budget.</p>
""",
related=["decor-mariage-nord-maroc-scenographie", "organisation-mariage-tanger-wedding-planning", "traiteur-tanger-mariage-reception"],
external=("Visit Morocco (Office national marocain du tourisme) : Tanger", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="catering-in-tangier-buffets-cocktails-modern-receptions",
title="Catering in Tangier: buffets, cocktails and modern receptions",
seo_title="Catering in Tangier: buffets, cocktails and receptions",
desc="How modern catering works in Tangier: buffet and cocktail formats, Moroccan flavours in bite-sized form, dessert tables, drinks and practical tips for weddings, private parties and corporate events.",
category="Culture", category_url="/culture/",
image="moroccan-ceramics-display",
published="2026-12-30", updated=None,
destinations=[],
intro="Tangier has a long tradition of generous celebrations, and its food culture blends Moroccan, Andalusian and Mediterranean influences. Alongside the classic seated dinner, a more contemporary style of catering has become popular: buffets designed as displays, canapés passed among guests, and dessert tables that double as decor. This guide explains how it works and how to plan it.",
key_answer="<p><strong>In short:</strong> modern catering in Tangier focuses on presentation and flow. Choose a format first (buffet, cocktail, dessert table or a mix), then build a menu that translates Moroccan flavours into easy-to-share pieces. Brief the caterer early with the date, venue, guest count and dietary needs, coordinate the presentation with the decorator, and confirm final numbers a few days before the event.</p>",
body="""
<h2 id="what-is">What "modern catering" means in Morocco</h2>
<p>In Morocco, caterers often distinguish between a traditional <em>service traiteur</em>, built around a full Moroccan meal served at the table, and <em>catering moderne</em>, which focuses on buffets, cocktails, canapés and sweet tables with a contemporary presentation. The two are often combined: a modern cocktail for the welcome, then a traditional dinner. For the traditional side of wedding catering, see our French-language guide to <a href="/articles/traiteur-tanger-mariage-reception/">wedding catering in Tangier</a>.</p>

<h2 id="formats">Formats compared</h2>
<table>
<thead><tr><th>Format</th><th>Atmosphere</th><th>Works best for</th><th>Plan for</th></tr></thead>
<tbody>
<tr><td>Buffet</td><td>Relaxed, varied</td><td>Private parties, corporate lunches</td><td>Enough stations to avoid queues</td></tr>
<tr><td>Cocktail</td><td>Standing, sociable</td><td>Launches, welcome receptions, engagements</td><td>Substantial quantities if no dinner follows</td></tr>
<tr><td>Dessert table</td><td>Visual highlight</td><td>Weddings, henna nights, birthdays</td><td>Shade, cooling, refills</td></tr>
<tr><td>Live station</td><td>Interactive</td><td>Brunches, cocktails, corporate events</td><td>Space, ventilation, power</td></tr>
</tbody>
</table>

<h2 id="menu">Moroccan flavours in small formats</h2>
<ul>
<li><strong>Savoury</strong>: mini pastillas, briouates with meat, cheese or seafood, spiced kefta skewers, msemen bites, zaalouk or taktouka in spoons, stuffed dates.</li>
<li><strong>Sweet</strong>: cornes de gazelle, ghriba, almond and honey briouates, fruit skewers, orange blossom verrines.</li>
<li><strong>Drinks</strong>: mint tea, fresh orange juice, seasonal fruit cocktails and flavoured waters. Many Moroccan celebrations are alcohol-free, so the drinks offer deserves real attention.</li>
</ul>
<p>Guests discovering Moroccan cuisine for the first time may enjoy our broader guide to <a href="/articles/moroccan-culture-traditions-food/">Moroccan culture, traditions and food</a>.</p>

<h2 id="presentation">Presentation and decor</h2>
<p>Modern catering treats the buffet as part of the setting. Share your colour palette with the caterer, choose serving pieces that match the style of the event (silver trays, wood, glass, brass), use different heights, and make sure the display is well lit in the evening. Coordinating with the decorator avoids clashes and duplicated elements; our guide to <a href="/articles/decor-mariage-nord-maroc-scenographie/">wedding decor in northern Morocco</a> (in French) covers the decor side.</p>

<div class="callout"><strong>Tip</strong><p>Nuts are common in Moroccan sweets and some savoury dishes such as pastilla. Label buffet items clearly and tell the caterer about allergies in advance.</p></div>

<h2 id="planning">Planning checklist</h2>
<ul>
<li>Date, venue and approximate guest count.</li>
<li>Format: buffet, cocktail, dessert table, stations or a combination.</li>
<li>Venue facilities: kitchen or prep space, power, tables, linen.</li>
<li>Dietary requirements and allergens.</li>
<li>Staffing: who serves, refills and clears.</li>
<li>Timing: when each part opens and closes.</li>
<li>Weather plan for outdoor receptions: wind and heat affect food and displays.</li>
</ul>

<h2 id="faq">FAQ: catering in Tangier</h2>
<div class="faq">
<details><summary>Can a cocktail replace a full dinner?</summary><p>Yes, if quantities and variety are planned for it. Tell the caterer clearly whether the cocktail is the main meal or a prelude to a dinner.</p></details>
<details><summary>Can modern and traditional catering be combined?</summary><p>Yes. A modern buffet or cocktail for the welcome followed by a traditional Moroccan dinner is a popular combination.</p></details>
<details><summary>How early should I book a caterer?</summary><p>As soon as the date and venue are confirmed, especially for summer events, which are the busiest period.</p></details>
</div>

<h2 id="final-thoughts">Where to start?</h2>
<p>Decide on the format and the guest count, then contact caterers with a short written brief. For buffets, canapés, drinks and dessert tables styled to match the decor of weddings, private parties and corporate events, Luxury Events by Fouad offers <a href="https://luxuryeventsbyfouad.com/catering-moderne-a-tanger/">buffet catering in Tangier</a> and across northern Morocco.</p>
""",
related=["traiteur-tanger-mariage-reception", "moroccan-culture-traditions-food", "decor-mariage-nord-maroc-scenographie"],
external=("Visit Morocco (Moroccan National Tourist Office): Tangier", "https://visitmorocco.com/tangier"),
),
# ---------------------------------------------------------------------------
dict(
slug="barrio-judio-essaouira-mellah-bayt-dakira",
lang="es",
title="El barrio judío de Essaouira: qué queda del mellah y cómo visitarlo",
seo_title="Barrio judío de Essaouira: mellah, sinagogas y Bayt Dakira",
desc="Guía del antiguo barrio judío de Essaouira: por qué fue importante, qué es Bayt Dakira, qué sinagogas se conservan y cómo recorrer el mellah con respeto en una visita corta.",
category="Culture", category_url="/culture/",
image="moroccan-ceramics-display",
published="2026-12-31", updated=None,
destinations=["essaouira"],
intro="La mayoría de visitas a Essaouira se concentran entre el puerto, la plaza y las murallas. En el norte de la medina hay un barrio más silencioso que explica buena parte de la historia de la ciudad: el mellah. Esta guía cuenta qué fue, qué se conserva y cómo incluirlo en una visita de un día.",
key_answer="<p><strong>En resumen:</strong> el mellah es el antiguo barrio judío de Essaouira, situado en la parte norte de la medina. La visita principal es Bayt Dakira, la «Casa de la Memoria», un espacio cultural que integra la sinagoga Simon Attias, construida en el siglo XIX. En la misma zona están las sinagogas Slat Lkahal y Haim Pinto. Con una hora suele bastar, y conviene confirmar los horarios antes de ir.</p>",
body="""
<h2 id="por-que">Por qué hubo una comunidad judía importante</h2>
<p>Essaouira, conocida durante mucho tiempo como Mogador, se desarrolló en el siglo XVIII como puerto comercial abierto a Europa. El sultán Mohammed ben Abdallah atrajo a comerciantes para que lo pusieran en marcha, y entre ellos había familias judías que actuaban como intermediarias con las casas comerciales extranjeras. Con el tiempo, la comunidad creció y participó en casi todos los oficios de la ciudad, del comercio a la orfebrería.</p>
<p>A lo largo del siglo XX la mayor parte de las familias emigró. Quedaron las casas, las sinagogas, los cementerios y una memoria que la ciudad ha empezado a recuperar en los últimos años.</p>

<h2 id="que-ver">Qué se puede visitar</h2>
<div class="table-wrap"><table>
<caption>Lugares principales del patrimonio judío de Essaouira</caption>
<thead><tr><th scope="col">Lugar</th><th scope="col">Qué es</th><th scope="col">Antes de ir</th></tr></thead>
<tbody>
<tr><td>Bayt Dakira</td><td>Museo y centro cultural con la sinagoga Simon Attias y un centro de investigación</td><td>Confirma días y horario</td></tr>
<tr><td>Sinagoga Slat Lkahal</td><td>Antigua sinagoga comunitaria, restaurada</td><td>El acceso puede depender de la persona encargada</td></tr>
<tr><td>Sinagoga Haim Pinto</td><td>Vinculada al rabino del mismo nombre, muy venerado</td><td>Lugar de culto y peregrinación: viste con discreción</td></tr>
<tr><td>Calles del mellah</td><td>Casas antiguas y detalles en las fachadas</td><td>Mejor con luz del día</td></tr>
</tbody></table></div>

<h2 id="bayt-dakira">Bayt Dakira, la Casa de la Memoria</h2>
<p>Es la mejor puerta de entrada al tema. El edificio reúne la sinagoga Simon Attias, que data de 1882, una exposición sobre la vida judía en la ciudad y el centro de investigación Haim y Célia Zafrani, dedicado a las relaciones entre el judaísmo y el islam. Objetos, fotografías y textos muestran una convivencia cotidiana, con sus costumbres compartidas y sus diferencias.</p>

<h2 id="detalles">Detalles que pasan desapercibidos</h2>
<p>Al caminar por el barrio, levanta la vista hacia los dinteles. En algunas puertas de piedra se distinguen estrellas de David talladas. También llama la atención el contraste entre edificios rehabilitados y otros muy deteriorados: la humedad y la sal castigan los muros más próximos al mar.</p>

<div class="callout"><strong>Conviene saber</strong><p>El mellah es un barrio habitado, no un decorado. Evita fotografiar a los vecinos sin permiso, no entres en edificios en mal estado y deja la visita para las horas de luz.</p></div>

<h2 id="incluirlo">Cómo incluirlo en una visita de un día</h2>
<ol>
<li>Empieza por el puerto y la plaza Moulay Hassan.</li>
<li>Continúa por la muralla hasta la Skala de la Ville.</li>
<li>Sigue hacia el norte hasta el mellah y visita Bayt Dakira.</li>
<li>Vuelve hacia el sur por la calle comercial principal.</li>
</ol>
<p>Para el contexto general de la ciudad, consulta nuestra página sobre <a href="/destinations/essaouira/">Essaouira</a> (en inglés). Si te interesa cómo se mezclan las influencias en la vida diaria del país, lee también la guía de <a href="/articles/moroccan-culture-traditions-food/">cultura y tradiciones de Marruecos</a> (en inglés).</p>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Qué significa mellah?</summary><p>Es el nombre que reciben en Marruecos los antiguos barrios judíos de las ciudades. Se suele relacionar con la palabra árabe para «sal».</p></details>
<details><summary>¿Cuánto tiempo hace falta?</summary><p>Alrededor de una hora para Bayt Dakira y un paseo corto. Algo más si quieres visitar las otras sinagogas.</p></details>
<details><summary>¿Se puede visitar por libre?</summary><p>Sí. Un guía local ayuda a encontrar los detalles y a saber qué sinagogas están abiertas ese día.</p></details>
</div>

<h2 id="para-terminar">¿Merece la pena si solo tienes unas horas?</h2>
<p>Sí, siempre que ya hayas reservado tiempo para lo esencial. Si llegas desde Marrakech, organiza primero el puerto, la medina y las murallas, y deja el mellah como última parada antes de volver. La guía de Viajeros a Marrakech sobre <a href="https://viajerosamarrakech.com/que-ver-en-essaouira/">qué ver en Essaouira en un día</a> ordena las visitas por prioridades según las horas disponibles.</p>
""",
related=["marrakech-travel-guide", "moroccan-culture-traditions-food", "best-places-to-visit-in-morocco"],
external=("Wikipedia: Bayt Dakira", "https://en.wikipedia.org/wiki/Bayt_Dakira"),
),
# ---------------------------------------------------------------------------
dict(
slug="ciudades-marruecos-poco-turisticas",
lang="es",
title="Cinco ciudades de Marruecos con menos turismo y cómo añadirlas a tu ruta",
seo_title="5 ciudades de Marruecos poco turísticas que caben en tu ruta",
desc="Taroudant, Salé, Azemmour, Sefrou y Moulay Idriss: qué tiene cada una, desde qué ciudad grande se visita y para qué tipo de viajero merece la pena el desvío.",
category="Itineraries", category_url="/travel-guides/",
image="atlas-mountains-winding-road",
published="2026-12-31", updated=None,
destinations=[],
intro="Las ciudades famosas de Marruecos lo son con motivo, y casi cualquier primer viaje pasa por ellas. Pero muy cerca de varias hay otras más pequeñas, con murallas, zocos y vida diaria, donde el turismo es solo una parte del paisaje. Esta guía propone cinco que se pueden sumar sin rehacer el itinerario.",
key_answer="<p><strong>En resumen:</strong> si vas a Agadir, añade Taroudant; desde Rabat, cruza a Salé; desde Casablanca o El Jadida, para en Azemmour; desde Fez, acércate a Sefrou; y desde Meknes, combina Moulay Idriss con las ruinas de Volubilis. Casi todas se visitan en medio día y ninguna exige cambiar de alojamiento.</p>",
body="""
<h2 id="comparacion">Las cinco, de un vistazo</h2>
<div class="table-wrap"><table>
<caption>Ciudades pequeñas y la ciudad grande desde la que se visitan (tiempos orientativos)</caption>
<thead><tr><th scope="col">Ciudad</th><th scope="col">Base</th><th scope="col">Lo mejor</th><th scope="col">Tiempo</th></tr></thead>
<tbody>
<tr><td>Taroudant</td><td>Agadir</td><td>Murallas y zocos cotidianos</td><td>Medio día o una noche</td></tr>
<tr><td>Salé</td><td>Rabat</td><td>Madraza meriní y medina local</td><td>Dos o tres horas</td></tr>
<tr><td>Azemmour</td><td>Casablanca o El Jadida</td><td>Medina blanca sobre el río</td><td>Dos o tres horas</td></tr>
<tr><td>Sefrou</td><td>Fez</td><td>Artesanía textil y mercado</td><td>Medio día</td></tr>
<tr><td>Moulay Idriss</td><td>Meknes</td><td>Vistas y cercanía a Volubilis</td><td>Medio día</td></tr>
</tbody></table></div>

<h2 id="taroudant">Taroudant: murallas color ocre en el valle del Sus</h2>
<p>A menudo la llaman «la pequeña Marrakech», una comparación que se queda en las murallas. Dentro, los zocos venden sobre todo a la gente de la comarca: especias, aceite de argán, cuero, joyería de plata. El recorrido alrededor de los muros, a pie, en bicicleta o en calesa, es lo más agradecido, sobre todo al final de la tarde. Funciona bien como descanso entre Agadir y las montañas del Anti Atlas.</p>

<h2 id="sale">Salé: al otro lado del río</h2>
<p>Está frente a Rabat, separada por el Bu Regreg, y el tranvía une ambas orillas. Durante el siglo XVII fue conocida por sus corsarios. Hoy es una ciudad residencial con una medina muy viva y una pequeña joya: la madraza meriní del siglo XIV, situada junto a la Gran Mezquita, con yeserías y madera tallada. Desde su azotea, cuando está abierta, se ve toda la desembocadura.</p>

<h2 id="azemmour">Azemmour: una medina asomada al Oum Er-Rbia</h2>
<p>Los portugueses fortificaron este lugar a comienzos del siglo XVI y parte de sus murallas sigue en pie sobre el río. En las calles blancas hay murales y algunos talleres de artistas. Es una parada tranquila y sin grandes monumentos, ideal para quien disfruta paseando con una cámara. Se combina en el día con El Jadida y su cisterna portuguesa.</p>

<h2 id="sefrou">Sefrou: la vecina discreta de Fez</h2>
<p>A unos 30 kilómetros al sur de Fez, con un río que atraviesa la medina y un antiguo barrio judío de casas altas. Es conocida por los botones de seda que se cosen a mano para las chilabas y por la fiesta de las cerezas, que suele celebrarse en junio y figura en la lista del patrimonio inmaterial de la UNESCO. El pueblo de Bhalil, muy cerca, conserva viviendas excavadas en la roca. Antes de ir, lee nuestra <a href="/articles/fes-medina-guide/">guía de la medina de Fez</a> (en inglés).</p>

<h2 id="moulay-idriss">Moulay Idriss: la ciudad santa junto a Volubilis</h2>
<p>Se extiende por dos colinas y guarda el mausoleo de Idris I, fundador de la primera dinastía islámica del país. El recinto religioso está reservado a los musulmanes, pero las calles, el mercado y los miradores están abiertos a todos. Las ruinas romanas de Volubilis quedan a pocos kilómetros, de modo que la visita conjunta es natural.</p>

<div class="callout"><strong>Conviene saber</strong><p>Al haber menos turismo, también hay menos servicios: pocos cajeros, menos restaurantes abiertos entre horas y horarios de monumentos variables. Lleva efectivo, viste con discreción y pide permiso antes de fotografiar a nadie.</p></div>

<h2 id="faq">Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Se pueden visitar sin guía?</summary><p>Sí. Son ciudades pequeñas y fáciles de recorrer. Un guía local aporta contexto en Moulay Idriss y en Volubilis.</p></details>
<details><summary>¿Son una buena idea para un primer viaje?</summary><p>Como añadido, sí. Como sustitución de Marrakech o Fez, solo si ya sabes que prefieres lugares tranquilos.</p></details>
<details><summary>¿Hay transporte público?</summary><p>A Salé se llega en tranvía desde Rabat. En las demás se usan taxis colectivos, autobuses o coche.</p></details>
</div>

<h2 id="para-terminar">¿Cuál elegir?</h2>
<p>La que quede más cerca de tu ruta. Ese es el truco: primero se deciden las paradas principales y después se añade una pequeña. Para la primera parte puedes consultar la guía de Viajeros a Marrakech con las <a href="https://viajerosamarrakech.com/ciudades-de-marruecos-para-visitar/">principales ciudades de Marruecos para visitar</a>, sus días y sus distancias, y nuestra selección de <a href="/articles/best-places-to-visit-in-morocco/">lugares que ver en Marruecos</a> (en inglés).</p>
""",
related=["fes-medina-guide", "best-places-to-visit-in-morocco", "barrio-judio-essaouira-mellah-bayt-dakira"],
external=("Visit Morocco (Oficina Nacional Marroquí de Turismo)", "https://www.visitmorocco.com/es"),
),
]
