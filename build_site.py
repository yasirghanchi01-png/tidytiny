#!/usr/bin/env python3
"""Build the TidyTiny static site. Run: python3 build_site.py. Regenerates all HTML."""
import os, re

BASE = "https://yasirghanchi01-png.github.io/tidytiny/"
SITE = os.path.dirname(os.path.abspath(__file__))

CSS = """*{box-sizing:border-box}
body{margin:0;font-family:Georgia,serif;background:#fdfcf7;color:#222;line-height:1.65}
a{color:#2a6b4f}
header{background:#2a6b4f;color:#fff;padding:22px 16px;text-align:center}
header a.brand{color:#fff;font-size:30px;font-weight:bold;text-decoration:none}
header p.tag{margin:6px 0 0;font-size:15px}
nav{background:#1e4f39;padding:10px 16px;text-align:center}
nav a{color:#fff;margin:0 12px;text-decoration:none;font-family:Arial,sans-serif;font-size:15px}
main{max-width:720px;margin:0 auto;padding:24px 16px 40px}
h1{font-size:28px;line-height:1.3}
h2{font-size:22px;margin-top:32px}
h3{font-size:18px}
.card{border:1px solid #ddd;background:#fff;padding:16px;margin:14px 0;border-radius:6px}
.card h3{margin:0 0 6px}
.card p{margin:6px 0}
.meta{color:#666;font-size:14px;font-family:Arial,sans-serif}
.disclosure{background:#fff8e1;border:1px solid #e6c200;padding:12px;border-radius:6px;font-size:14px;font-family:Arial,sans-serif}
.photo{background:#eef3ee;border:1px dashed #2a6b4f;padding:22px 14px;text-align:center;border-radius:6px;font-family:Arial,sans-serif;font-size:14px;color:#444;margin:18px 0}
footer{background:#f0ede4;padding:20px 16px;text-align:center;font-size:14px;font-family:Arial,sans-serif}
footer a{margin:0 8px}
ul,ol{padding-left:22px}
@media(max-width:600px){h1{font-size:24px}nav a{margin:0 7px;font-size:14px}}
"""

def page(title, desc, body, depth=0):
    pre = "../" if depth else ""
    return ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{title} - TidyTiny</title>\n<meta name=\"description\" content=\"{desc}\">\n"
        f"<link rel=\"stylesheet\" href=\"{pre}style.css\">\n</head>\n<body>\n"
        "<header><a class=\"brand\" href=\"" + pre + "index.html\">TidyTiny</a>"
        "<p class=\"tag\">Small-Space Home Organisation for renters</p></header>\n"
        "<nav><a href=\"" + pre + "index.html\">Home</a>"
        "<a href=\"" + pre + "index.html#articles\">Articles</a>"
        "<a href=\"" + pre + "printables.html\">Printables</a>"
        "<a href=\"" + pre + "about.html\">About</a>"
        "<a href=\"" + pre + "contact.html\">Contact</a></nav>\n"
        "<main>\n" + body + "\n</main>\n"
        "<footer><a href=\"" + pre + "about.html\">About</a>"
        "<a href=\"" + pre + "contact.html\">Contact</a>"
        "<a href=\"" + pre + "privacy.html\">Privacy</a>"
        "<a href=\"" + pre + "disclosure.html\">Disclosure</a>"
        "<p>TidyTiny is a small-space organisation blog. Not affiliated with any brand named on this site.</p></footer>\n"
        "</body>\n</html>\n")

DISC = ("<div class=\"disclosure\"><strong>Disclosure:</strong> This article mentions storage products sold on Amazon. "
    "TidyTiny may earn a small commission if you buy through a link on this site, at no extra cost to you. "
    "Check the price, size, and weight limit on Amazon before you buy, because listings change. "
    "We have not used every product named here. Pick the size that fits your own cupboard, shelf, or wall.</div>\n")

def article_page(slug, title, desc, keyword, date, photo_note, body):
    art = (f"<article>\n<h1>{title}</h1>\n"
        f"<p class=\"meta\">Published {date} - Small-space organisation - Keyword: {keyword}</p>\n"
        + DISC +
        f"<div class=\"photo\">Photo placeholder. Search Pixabay or Pexels for: {photo_note}. "
        "Use a real room photo. Do not use an AI-generated room image.</div>\n" + body + "\n</article>\n"
        "<p><a href=\"../index.html#articles\">Back to all articles</a></p>\n")
    return page(title, desc, art, depth=1)

ARTICLES = []

# ---- Article 1: Kitchen ----
A1 = """<p>A small kitchen is not a broken kitchen. It is a kitchen with no spare space, and that changes how you store things. When every cupboard is full and the counter holds the toaster, the kettle, and the chopping board at the same time, cooking feels slow and stressful. The fix is not a bigger kitchen. It is a system where each thing has one place, and the things you use every day sit where your hands already go. The fifteen ideas below work in a rented flat, a studio, or a one-bedroom home. None of them needs drilling, and none of them needs a renovation.</p>
<h2>Use the vertical space first</h2>
<p>Walls are free storage in a small kitchen. A shelf above the counter, a rail with hooks under the wall cupboard, and a magnetic strip for knives can clear a whole drawer. Put the items you reach for most at shoulder height. Put the items you use once a month higher up. Leave the counter for cooking, not for storage. If you rent, use freestanding shelves or adhesive hooks rated for the weight, and read the weight limit on the pack before you buy.</p>
<h2>Add pull-outs under the sink</h2>
<p>The cupboard under the sink is often the most wasted space in a small kitchen. Pipes take the middle, and everything else gets pushed to the back and forgotten. A pull-out drawer or a sliding basket brings the back to the front. A tension rod across the cupboard can hold spray bottles by their triggers, which frees the floor of the cupboard for bins and cloths. Measure the width, depth, and height inside the cupboard before you buy anything, because pipes and the sink trap change the usable space. Check the size on Amazon at reading time, and pick the size that fits your own cupboard.</p>
<h2>Use the pantry door</h2>
<p>The inside of a pantry door is a full shelf you already own. An over-door rack with tiered shelves can hold spices, small packets, and bottles without taking a single shelf inside the pantry. Hang it over the door, no screws needed, and check that the door still closes. Put the heaviest jars on the lowest tier so the rack stays steady. If the door is thin, check that the hooks fit the door thickness before you buy. This one change can free a whole shelf inside the pantry for larger items like cereal boxes and oil bottles.</p>
<h2>Keep only daily items on the counter</h2>
<p>The counter rule is simple: only the items you use every day stay out. For most people that is the kettle or coffee maker, one chopping board, and one knife block or strip. Everything else goes away after use. A toaster used twice a week can live in a cupboard. A food processor used once a month can live on a high shelf. When the counter is clear, cooking is faster, cleaning is faster, and the kitchen looks bigger. Try the rule for one week. If you reach for something twice in that week, it can stay out. If you do not, it goes away.</p>
<h2>Renter-friendly picks that hold up</h2>
<p>Renters need storage that leaves no damage. Tension rods fit inside cupboards and under sinks without screws. Adhesive hooks hold light items inside cupboard doors, such as measuring cups and cloths. A freestanding shelf unit can add two shelves to a bare wall without a single hole. A rolling cart can move between the kitchen and the living room, and it can hold fruit, tea, or cleaning supplies. Before you buy, check the weight limit and the surface the product is made for. Test one hook first, in a hidden spot, and check that it removes cleanly before you use it everywhere.</p>
<p>Start small. Pick the vertical shelf, the under-sink pull-out, or the pantry door rack, and do only that one this weekend. A small kitchen gets easier one clear surface at a time, and the best system is the one you can keep using without thinking about it.</p>"""
ARTICLES.append(("small-apartment-kitchen-organization", "Small Apartment Kitchen Organization: 15 Ideas That Actually Work",
    "Small apartment kitchen organization ideas for renters: vertical space, under-sink pull-outs, pantry door racks, and a clear counter rule.",
    "small apartment kitchen organization", "28 November 2026",
    "small kitchen organization, tiny kitchen storage, kitchen pantry organization", A1))

# ---- Article 2: Under-sink kitchen ----
A2 = """<p>The cupboard under the kitchen sink is where small kitchens lose the most space. Pipes run through the middle, the sink trap hangs low, and everything you put in there slides to the back and disappears. Cleaning bottles fall over, bin bags tear, and you end up buying a second bottle because you cannot find the first one. This guide fixes that cupboard without a renovation and without drilling. You need a tape measure, one free hour, and one or two storage pieces that fit your own cupboard. Measure first, buy second, and the result will last.</p>
<h2>Measure before you buy anything</h2>
<p>Open the cupboard and measure the width, depth, and height of the clear space, not the cupboard door. Note where the pipes run and how low the sink trap hangs. Write the three numbers down. Many under-sink organizers fail because they are bought for the door size, not the inside size. Check the product size on Amazon at reading time and compare it with your own numbers. Leave a small gap on each side so the drawer or basket can slide without catching the pipes. If the cupboard is very narrow, a single slim pull-out may fit better than a wide two-tier unit.</p>
<h2>Pull-out drawers versus a tension rod</h2>
<p>A pull-out drawer is best when you store many small bottles and boxes. It slides out, so you can see everything at once. A two-tier pull-out works when the cupboard is tall enough for two levels and the pipes leave room on one side. A tension rod is best when you have spray bottles. Fix the rod across the cupboard, hang the bottles by their triggers, and the floor of the cupboard stays free for a bin and cloths. You can use both: a rod on one side and a small pull-out on the other. Pick the option that matches what you actually store, not the option that looks best in a photo.</p>
<h2>What not to store under the sink</h2>
<p>Do not store food under the kitchen sink. The area is damp, warm, and close to cleaning products, which is a bad mix for food. Do not store anything that leaks without a tray under it. A small tray or a shallow bin catches drips and stops them spreading across the cupboard floor. Keep bin bags in a holder or a small box so they do not tear. Keep cloths in a small basket so they dry instead of staying damp in a pile. Check the cupboard once a month for leaks. A slow drip can damage the cupboard floor long before you notice it.</p>
<h2>Renter-friendly install with no screws</h2>
<p>Most under-sink organizers need no screws at all. A pull-out drawer usually sits on the cupboard floor and slides on its own rails. A tension rod holds itself in place between the two sides. A small shelf can stand on the floor without fixings. If a product does need screws, skip it and pick a freestanding one instead, because a rented cupboard should go back to the landlord as you found it. Do not drill into the cupboard, the pipes, or the wall behind the sink. If the organizer wobbles, check that the floor is level and that the feet are adjusted, not that it needs fixing to the wall.</p>
<p>Finish by putting every item back with a purpose. Spray bottles on the rod, daily cleaners in the pull-out, bin bags in their box, and cloths in their basket. Label nothing yet. Use the system for two weeks, move anything you keep reaching past, and only then call it done. A small cupboard that opens cleanly makes the whole kitchen feel bigger.</p>"""
ARTICLES.append(("under-sink-organization-small-kitchen", "Under-Sink Organization for a Small Kitchen (No Renovation)",
    "Under-sink organization for a small kitchen: measure first, pull-out drawers versus a tension rod, and what not to store under the sink.",
    "under sink organization small kitchen", "28 November 2026",
    "under sink organization, kitchen sink cabinet storage, cleaning supplies under sink", A2))

# ---- Article 3: Pantry ----
A3 = """<p>A small pantry fails slowly. One week it holds a few tins and packets. A month later it holds three half-open bags of rice, two bottles of the same sauce, and a tin you bought twice because you could not see the first one. The problem is not that you buy too much. The problem is that you cannot see what you own. A small pantry needs three things: a clear-out, a place for each group, and labels that tell you where things go back. This guide builds that system in one afternoon, using the door, the shelves, and a few low-cost pieces that fit a rented home.</p>
<h2>Clear out and group by use</h2>
<p>Take everything out of the pantry and put it on the kitchen table. Throw away anything out of date. Put open packets in sealed boxes or jars so they stay fresh. Then group what is left by use: breakfast, cooking, baking, snacks, and drinks. Put each group in its own spot on a shelf. The group you use every morning goes at eye level. The group you use once a week goes higher or lower. This one step fixes most pantry mess, because the mess was never about space. It was about things having no group and no place.</p>
<h2>Use the door rack</h2>
<p>An over-door rack adds a full set of shelves without taking space inside the pantry. It hangs over the door, so no screws are needed. Use it for spices, small packets, and bottles that get lost on deep shelves. Put heavy jars on the lowest tier so the rack stays steady and the door still closes. Check the door thickness and the rack size on Amazon at reading time before you buy, because a rack that is too deep will stop the door closing. If the door is very thin, check that the hooks grip it firmly before you load the rack.</p>
<h2>Risers and a lazy susan</h2>
<p>Deep shelves hide the back row. A shelf riser lifts the back row so you can see it over the front row. Put tins on the riser and packets in front. A lazy susan, which is a turntable, works well in a corner or on a deep shelf. Put oils and sauces on it, spin it, and the bottle you need comes to the front. Both pieces are low cost and need no fixing. Measure the shelf depth and height before you buy, because a riser that is too tall will stop the shelf above closing the gap. Keep the tallest bottles on a shelf with enough headroom.</p>
<h2>Labels and a system that sticks</h2>
<p>Labels are what keep the system working after the first week. Label each shelf by group, and label each box or jar with its contents. Use a simple printable label set, like the free pantry labels printable on the Printables page, and write the name in plain words. When you finish a packet, write it on the shopping list at once, not later. Check the pantry once a week, for two minutes, and put back anything that has drifted. A system that needs a big weekly clean will fail. A system that needs two minutes will last.</p>
<p>Start with the clear-out today and the door rack this weekend. Add risers only if the back row is still hidden. Add labels last, once the groups are settled. A small pantry that you can see into is a pantry you will actually use, and it will save you money because you will stop buying things you already own.</p>"""
ARTICLES.append(("small-pantry-organization", "Small Pantry Organization: Door Rack, Labels, and a System That Sticks",
    "Small pantry organization: clear out and group by use, add a door rack, risers and a lazy susan, and label everything so the system sticks.",
    "small pantry organization", "28 November 2026",
    "pantry organization labels, kitchen pantry shelves, pantry storage containers", A3))

# ---- Article 4: Closet ----
A4 = """<p>A small closet is not short of space. It is short of levels. Most closets have one rail, one shelf, and a floor, and everything hangs on that one rail in a single crowded row. Clothes crush each other, shoes pile on the floor, and the top shelf holds a few boxes you cannot reach. This guide adds levels to a small closet without drilling and without a renovation. The tools are slim hangers, a second rail, shelf dividers, and an over-door rack. Each one is low cost, and each one can be removed when you move out.</p>
<h2>Switch to slim hangers</h2>
<p>Thick hangers take space that your clothes need. Slim non-slip hangers are thinner, so the same rail can hold more clothes without crushing them. They also stop clothes sliding off, which matters when the rail is full. Replace the hangers in one section first and see the difference before you replace them all. Keep the same hanger type for the whole closet, because mixed hangers catch on each other and waste space. Check the weight the hangers are made for before you buy, and pick the size that fits your own rail and your own clothes.</p>
<h2>Add a second rail</h2>
<p>A double rail hangs a second rail below the first one, at a lower height, so you get two rows of hanging space. Hang shirts and jackets on the top rail and shorter items, such as folded trousers and skirts, on the lower rail. Long dresses and coats stay on the single long section of the closet. A hanging rail that hooks over the existing rail needs no screws. Measure the height from the floor to the first rail before you buy, because the second rail needs enough drop for the clothes to hang without touching the floor.</p>
<h2>Use shelf dividers and boxes</h2>
<p>Shelf dividers stand upright on a shelf and stop folded clothes from falling into each other. Use one divider per stack: jumpers in one stack, t-shirts in another, and so on. Small boxes on the top shelf can hold out-of-season clothes, scarves, and hats. Label each box so you can find it without opening three boxes first. Put the box you use least at the back and the box you use most at the front. A box that is too big for the shelf is worse than no box, so measure the shelf before you buy.</p>
<h2>Add an over-door shoe rack</h2>
<p>Shoes take the closet floor and leave no room for anything else. An over-door rack hangs on the inside of the closet door and holds shoes in rows, off the floor. It needs no screws and comes off when you move. Put the shoes you wear most at eye level and the shoes you wear least at the bottom. Keep one pair of everyday shoes by the front door instead of in the closet, so the closet does not fill up again. Check that the door still closes with the rack loaded, and check the rack size on Amazon at reading time before you buy.</p>
<h2>Store by season</h2>
<p>Put the current season at eye level and the next season on the top shelf. Put out-of-season clothes in a labelled box under the bed or on the top shelf. When the season changes, swap the two boxes. This keeps the closet from holding four seasons at once, which is why most small closets feel full. Do the swap twice a year, and the closet will stay usable all year.</p>
<p>Do the hangers and the second rail first. Those two changes alone can double the usable hanging space in a small closet. Add dividers and the shoe rack next, and finish with the season swap. A small closet that has levels is a closet you can find things in.</p>"""
ARTICLES.append(("small-closet-organization", "Small Closet Organization: Double Your Space Without Drilling",
    "Small closet organization for renters: slim hangers, a double rail, shelf dividers, an over-door shoe rack, and storing by season.",
    "small closet organization", "28 November 2026",
    "small closet organization, closet storage ideas, small wardrobe organization", A4))

# ---- Article 5: Under-bed ----
A5 = """<p>Under the bed is the largest hidden storage space in a small bedroom. It is also the space most people waste, because it fills with loose bags, old boxes, and things pushed in and forgotten. Used well, it can hold a full season of clothes, spare bedding, and shoes, without taking a single shelf from the room. Used badly, it collects dust and damp and makes the bedroom feel messy. This guide shows how to use it well, with rolling bins, bed risers, and a simple rule about what belongs under the bed and what does not.</p>
<h2>Bed risers: more height, more storage</h2>
<p>Bed risers lift the bed frame by a few inches and create room for storage bins underneath. They sit under the bed legs, need no tools, and come off when you move. Check that the risers fit your bed leg size and that they are rated for the weight of the bed plus the people sleeping in it. Check the size and weight limit on Amazon at reading time before you buy. Do not use stacked books or loose blocks as risers, because they can slip. If your bed already has high clearance, skip the risers and go straight to bins.</p>
<h2>Rolling bins versus vacuum bags</h2>
<p>Rolling bins are best for things you need every few weeks, such as spare bedding and out-of-season shoes. They slide out, so you can see what is inside without pulling the whole bin out. Vacuum bags are best for soft things you will not need for months, such as winter jumpers and heavy blankets. They shrink flat and save space, but they need a vacuum to seal and they wrinkle clothes. Do not use vacuum bags for items you need often, because resealing them each time is slow. Pick bins for access and bags for long storage, not the other way round.</p>
<h2>What belongs under the bed</h2>
<p>Under the bed is for seasonal and spare items, not daily items. Good choices: out-of-season clothes, spare bedding, spare towels, and shoes you wear rarely. Bad choices: daily clothes, books you read now, and anything that needs to stay dry and easy to reach. Put each group in its own labelled bin so you can find it without opening three bins. Keep a short list on the outside of each bin, written on a label, so you know what is inside without lifting the lid.</p>
<h2>Check for dust and damp first</h2>
<p>Before you store anything under the bed, clean the floor and check for damp. Renters should check the wall behind the bed and the floor for any damp marks. If the floor feels damp, do not store clothes or bedding there until the cause is fixed. Tell the landlord about damp, because it is a building problem, not a storage problem. Use bins with lids to keep dust out, and air the bins out twice a year. Put a small moisture absorber in the room if the air feels damp, and check it monthly.</p>
<p>Start with one bin for out-of-season clothes and one bin for spare bedding. Label both, slide them under the bed, and leave the rest of the space empty for now. A tidy under-bed space with two labelled bins beats a full under-bed space that you cannot use. Add a third bin only when the first two are working well.</p>"""
ARTICLES.append(("under-bed-storage-ideas", "Under-Bed Storage Ideas for Small Bedrooms",
    "Under-bed storage ideas: bed risers, rolling bins versus vacuum bags, what belongs under the bed, and how to check for dust and damp.",
    "under bed storage ideas", "28 November 2026",
    "under bed storage, small bedroom storage, bedroom organization ideas", A5))

# ---- Article 6: Bathroom ----
A6 = """<p>A small bathroom has three problems at once: it is damp, it has no spare shelf, and everyone in the home uses it every day. Toiletries pile on the sink, towels hang on the door, and the cupboard under the sink holds things you cannot find. This guide fixes a small bathroom with three pieces that fit a rented home: an over-toilet shelf, a slim rolling cart, and pull-outs under the sink. None of them needs drilling, and each one uses space that is already empty.</p>
<h2>Use the space over the toilet</h2>
<p>The wall above the toilet is free storage. A freestanding over-toilet shelf stands on the floor and leans against the wall, so it needs no screws. It can hold spare toilet paper, towels, and toiletries that you use every day. Put the heaviest items on the lowest shelf so the unit stays steady. Measure the width of the space and the height to the ceiling before you buy, because some units are too wide for a narrow bathroom or too tall for a low ceiling. Check the size on Amazon at reading time and pick the size that fits your own bathroom.</p>
<h2>Add a slim rolling cart</h2>
<p>A slim rolling cart is a narrow set of shelves on wheels that fits between the sink and the toilet, or between the toilet and the wall. It can hold toilet paper, cleaning supplies, and spare toiletries, and it rolls out when you need something from the back. Measure the gap before you buy, because a cart that is even a little too wide will not fit. Look for a cart with a top handle so you can pull it out with one hand. Wipe it down once a week, because a bathroom cart collects dust and spray faster than a cart in any other room.</p>
<h2>Add pull-outs under the sink</h2>
<p>The cupboard under the bathroom sink is small and often damp. A small pull-out drawer or a sliding basket makes it usable, because you can pull the contents out instead of reaching into the dark. Put daily items in the pull-out and spare items behind it. Use small boxes inside the drawer to keep items upright. Do not store medicines or anything that must stay dry in a damp cupboard without a sealed box. Check the cupboard for leaks once a month, and check that the pull-out size fits around the pipes before you buy.</p>
<h2>What to keep out of a damp bathroom</h2>
<p>Keep electronics, paper, and spare clothes out of the bathroom. Damp air damages them and makes them smell musty. Keep towels on a rail or a heated rail if you have one, not in a pile on the floor. Keep medicines in a dry room, not in the bathroom cupboard, unless the pack says it is safe to store them there. Open the window or run the fan after a shower, and leave the door open for a few minutes so the room dries. A dry bathroom stays organised for longer, because damp makes everything stick together and smell.</p>
<p>Start with the over-toilet shelf, because it adds the most storage for the least effort. Add the slim cart next if the gap allows it. Add the under-sink pull-out last. A small bathroom that has three clear storage spots is a bathroom that stays tidy, even when everyone uses it every day.</p>"""
ARTICLES.append(("small-bathroom-organization", "Small Bathroom Organization: Over-Toilet, Under-Sink, and a Slim Cart",
    "Small bathroom organization for renters: an over-toilet shelf, a slim rolling cart, under-sink pull-outs, and what to keep out of a damp bathroom.",
    "small bathroom organization", "28 November 2026",
    "small bathroom organization, small bathroom storage, over toilet storage", A6))

# ---- Article 7: Renter-friendly ----
A7 = """<p>Renting should not mean living in clutter. The rule for renters is simple: storage must leave no damage. No holes in the wall, no marks on the paint, and nothing the landlord can charge you for when you move out. That still leaves plenty of options. Hooks, rods, racks, and freestanding shelves can organise a whole flat without a single screw. This guide lists twelve no-drill ideas that hold up in a real rented home, with the weight limits and the removal tips that make them safe to use.</p>
<h2>Command hooks: read the weight limit first</h2>
<p>Adhesive hooks, such as command hooks, stick to the wall and come off without leaving a mark, if you use them correctly. Read the weight limit on the pack and do not go over it. A hook rated for a light picture frame will not hold a heavy coat. Clean the wall first with a dry cloth, press the hook on firmly, and wait the time the pack says before you hang anything. To remove it, pull the strip down slowly, in the direction the pack shows. Pulling it sideways can peel paint.</p>
<h2>Tension rods do more than hold curtains</h2>
<p>A tension rod holds itself between two walls or inside a cupboard by pressure, with no screws. Use one under the kitchen sink to hang spray bottles by their triggers. Use one inside a wardrobe to hang scarves and belts. Use one under a shelf to hang mugs by their handles. Measure the space before you buy, because a rod that is too short will fall and a rod that is too long will not fit. Twist it to the right length, test it with a light load first, and only then load it fully.</p>
<h2>Over-door racks for every room</h2>
<p>An over-door rack hangs over a door and adds shelves without any fixing. Use one on the pantry door for spices, one on the closet door for shoes, and one on the bathroom door for towels and toiletries. Check that the door still closes with the rack loaded, and check that the hooks fit your door thickness before you buy. When you move out, lift the rack off and the door is as you found it.</p>
<h2>Freestanding shelves and furniture that stores</h2>
<p>A freestanding shelf unit can add two or three shelves to a bare wall without a hole. A storage ottoman can hold blankets and look like a seat. A coffee table with drawers can hold remote controls, chargers, and books. A rolling cart can move between rooms and hold whatever the room needs that day. Check the size on Amazon at reading time and measure your own space before you buy. A shelf that is too wide for the wall is worse than no shelf, and a cart that does not fit through the door is useless.</p>
<h2>Adhesive hooks inside cupboard doors</h2>
<p>The inside of a cupboard door is free space. Small adhesive hooks there can hold measuring cups, pot holders, cleaning brushes, and keys. Put the hooks where the door closes without hitting the shelf inside. Keep the load light, because the door moves every time you open it. This trick works in the kitchen, the bathroom, and the entryway, and it costs very little.</p>
<h2>Test first, photograph, and keep it safe</h2>
<p>Before you fill a rented home with adhesive hooks and rods, do two things. First, test one hook in a hidden spot and remove it after a day to check the paint. Second, photograph the walls, doors, and cupboards before you add anything, so you have a record of how the home looked when you moved in. A renter-friendly home is not a home with no storage. It is a home where every storage piece can be removed and the home goes back as you found it.</p>
<p>Start with hooks, one rod, and one over-door rack. Those three cover the kitchen, the closet, and the bathroom. Add shelves and carts only after the first three are working.</p>"""
ARTICLES.append(("renter-friendly-organization-no-drill", "Renter-Friendly Organization: 12 No-Drill Ideas That Leave No Damage",
    "Renter-friendly organization: command hooks, tension rods, over-door racks, freestanding shelves, and how to test for damage before you commit.",
    "renter friendly organization", "28 November 2026",
    "small apartment storage, apartment organization no drill, command hooks wall", A7))

# ---- Article 8: Entryway ----
A8 = """<p>Many small apartments have no entryway at all. You open the front door and you are in the living room. Shoes pile by the door, coats hang on a chair, keys vanish, and post lands on the floor. A small entryway does not need a hall or a closet. It needs a few inches of wall and a clear rule: everything you take out of the home has one place by the door. This guide builds that place in a rented flat, with hooks, a shelf, a shoe tray, and a trick for homes with no entryway at all.</p>
<h2>Hooks and a small shelf</h2>
<p>Two or three hooks on the wall by the door can hold the coats you wear every day. A small shelf above the hooks can hold keys, sunglasses, and post. Use adhesive hooks or a freestanding coat stand if you cannot drill, and check the weight limit before you hang a heavy winter coat. Keep only the coats you wear this week on the hooks. The rest go in the closet. A hook that holds four coats is a hook that holds none well, because the coats crush each other and fall off.</p>
<h2>Shoe tray and an over-door rack</h2>
<p>A shoe tray by the door catches dirt and water from shoes and keeps the floor clean. Put one pair of shoes per person on the tray, not four pairs. The rest go in an over-door rack on the closet door or in a small shoe shelf. An over-door rack needs no screws and holds shoes off the floor. Check that the door still closes with the rack loaded. In wet weather, wipe the tray once a day so it does not smell. A tray that is never cleaned is worse than no tray.</p>
<h2>A drop spot for keys and post</h2>
<p>Keys and post need one drop spot, not three. A small bowl or a small tray on the shelf by the door is enough. Put your keys there every time you come in, without exception. Put post in the same tray and sort it once a day: keep, file, or bin. A key hook inside a cupboard door near the entrance works too, if you have no shelf. The rule matters more than the product. One spot, used every time, means you never search for keys again.</p>
<h2>No entryway? Make one with a curtain</h2>
<p>If your front door opens straight into the living room, you can still make an entryway. Hang a curtain from a tension rod a short distance from the door, and put your hooks and shoe tray behind it. The curtain hides the coats and shoes from the living room and gives you a small private space to take off your shoes. Use a freestanding shelf instead of wall hooks if the wall is not yours to use. Keep the space narrow, so it does not eat the living room. Even one metre of curtained space can change how a small flat feels when you come home.</p>
<p>Start with the hooks, the tray, and the drop spot. Those three cost little and fix the daily mess. Add the curtain only if the door opens into the living room and the coats are always in view. A small entryway is not a room. It is a habit, and the habit starts with one hook by the door.</p>"""
ARTICLES.append(("small-entryway-organization", "Small Entryway Organization for Apartments (No Hall Closet? No Problem)",
    "Small entryway organization: hooks and a shelf, a shoe tray, a drop spot for keys and post, and how to make an entryway with a curtain.",
    "small entryway organization", "28 November 2026",
    "small entryway organization, apartment entryway ideas, shoe storage apartment", A8))

# ---- Article 9: Living room ----
A9 = """<p>A small living room has to do three jobs at once: it is a place to sit, a place to store things, and a place to walk through. When it has no storage, every object stays out in the open. Remote controls live on the sofa, chargers trail across the floor, and books stack on the coffee table. The fix is furniture that hides clutter. This guide shows how to pick storage furniture for a small living room, where to put it, and how to keep cables and small items under control without drilling.</p>
<h2>A storage ottoman does two jobs</h2>
<p>A storage ottoman is a seat, a footrest, and a box in one piece. It can hold blankets, board games, and spare cushions, and it looks like normal furniture when the lid is shut. Pick an ottoman that fits the room, not the biggest one you can find. Measure the space before you buy, and check the size on Amazon at reading time. Put the items you use every week in the ottoman and the items you use rarely somewhere else. An ottoman that holds everything becomes a box you never open, so keep it light and use it often.</p>
<h2>A coffee table with drawers</h2>
<p>A coffee table with drawers or a lower shelf can hold remote controls, chargers, books, and magazines out of sight. Put a small tray on top for the cup and the remote you use now, and put the rest in the drawer. If the table has no drawers, add a small basket under it for the same job. Keep the top clear except for one or two items. A clear table makes the whole room look bigger, and it gives you space to put a cup down without moving a pile first.</p>
<h2>Floating shelves for the walls</h2>
<p>Floating shelves use the wall, not the floor, so they add storage without taking walking space. Use them for books, plants, and a few decorative items. Do not load them with heavy boxes, because a rented wall should not carry more than it has to. If you cannot drill, use a freestanding shelf unit instead, or use adhesive strips rated for the weight, and check the weight limit on the pack. Put the items you use least on the highest shelf and the items you use most at eye level.</p>
<h2>Baskets that match</h2>
<p>Baskets hide clutter and make a room look tidy even when the basket is full. Use baskets of the same colour and size so the room looks planned, not random. Put one basket for toys, one for blankets, and one for chargers and cables. Label the baskets if the household has more than one person, so everyone puts things back in the right place. Woven baskets suit a living room better than plastic boxes, but pick the material that fits your own home and your own budget.</p>
<h2>Hide the cables without drilling</h2>
<p>Cables are the fastest way to make a small living room look messy. Use a cable box to hide the power strip and the plugs behind the television. Use small adhesive clips to run a cable along the back of a table instead of across the floor. Do not run cables under a rug where people walk, because they can trip and the cable can wear through. Unplug chargers you are not using, and keep one charging spot for the whole household instead of a charger in every corner.</p>
<p>Start with the ottoman and the cable box. Those two hide the most clutter for the least money. Add the coffee table drawers and the baskets next. A small living room that hides its clutter is a room you can sit in and relax, not a room you have to tidy before you can use it.</p>"""
ARTICLES.append(("small-living-room-storage", "Small Living Room Storage: Furniture That Hides Clutter",
    "Small living room storage: a storage ottoman, a coffee table with drawers, floating shelves, matching baskets, and hiding cables without drilling.",
    "small living room storage", "28 November 2026",
    "small living room storage, small living room organization, studio living room storage", A9))

# ---- Article 10: Declutter checklist ----
A10 = """<p>A small apartment does not need a full weekend of decluttering. It needs thirty minutes, one room at a time, and a clear rule for what stays and what goes. This checklist is for renters in small flats, studios, and one-bedroom homes. It works room by room, so you can do one room today and the next room tomorrow. Print the free one-page checklist from the Printables page, set a timer for thirty minutes, and start with the room you use most.</p>
<h2>The keep, donate, and bin rule</h2>
<p>For each item, ask three questions. Have I used it in the last three months? Would I buy it again today? Does it have a place in this flat? If the answer is no to all three, it goes. Put it in one of three bags: keep, donate, or bin. Donate means it is clean and usable and someone else can use it. Bin means it is broken, worn out, or out of date. Do not make a fourth bag for things you might use one day. That bag is how clutter comes back. If you are unsure about an item, put it in a box, write the date on the box, and check it in three months. If you did not open the box, donate it.</p>
<h2>Room by room, thirty minutes each</h2>
<p>Start in the kitchen. Clear one shelf, check dates, and group what is left. Then move to the bathroom. Throw away old toiletries and keep only the ones you use now. Then the bedroom. Clear the top of the chest of drawers, then the closet, one section at a time. Then the living room. Clear the coffee table, the shelves, and the cables. Then the entryway. Keep one pair of shoes per person by the door and move the rest away. Do one room per day if a full flat in one day is too much. Thirty minutes a day for five days clears a small flat without exhausting you.</p>
<h2>What to do first in a studio</h2>
<p>In a studio, the rooms are one room, so start with the surface you see first when you walk in. That is usually the kitchen counter or the bed. Clear that surface first, because it sets how the whole flat feels. Then clear the floor, because a clear floor makes the flat look bigger at once. Then clear one shelf. A studio that has one clear surface and one clear floor is a studio you can live in, even if the cupboards are still full. Do the cupboards last, one at a time.</p>
<h2>Free printable and the full cleaning schedule</h2>
<p>The free one-page declutter checklist on the Printables page lists each room and each step in order, so you can tick it off as you go. The full cleaning schedule printable adds a weekly routine, so the flat stays clear after the declutter. Print the checklist, not the whole guide. Put it on the fridge and tick each room as you finish it. A checklist you can see is a checklist you will use. A checklist in a drawer is just paper.</p>
<h2>Keep it clear after the declutter</h2>
<p>After you declutter, stop new clutter at the door. For each new item that comes in, one old item goes out. Put new items away at once, in the place you made for them, not on the counter for later. Spend two minutes each evening putting things back. That small habit is what keeps a small flat clear. A big declutter once a year will not fix a flat that gains clutter every day. A small daily habit will.</p>
<p>Set the timer for thirty minutes and start in the kitchen today. When the timer rings, stop, even if the room is not finished. A small apartment gets clear one room at a time, and the checklist is there to keep you going.</p>"""
ARTICLES.append(("small-apartment-declutter-checklist", "Small Apartment Declutter Checklist (Free Printable)",
    "Small apartment declutter checklist: the keep, donate, and bin rule, room by room in thirty minutes, and how to keep it clear after.",
    "small apartment declutter checklist", "28 November 2026",
    "declutter checklist printable, small space declutter, cleaning checklist printable", A10))

# ---- Other pages ----
def simple_page(fname, title, desc, body):
    return page(title, desc, body, depth=0)

INDEX_BODY = """<h1>Small-Space Home Organisation for Renters</h1>
<p>TidyTiny helps people in small flats, studios, and one-bedroom homes store more without drilling, without a renovation, and without buying furniture that does not fit. Every guide on this site is for one room at a time, and every idea is renter-friendly.</p>
<div class="photo">Photo placeholder. Search Pixabay or Pexels for: small apartment living room, tidy small flat, small kitchen shelves. Use a real room photo. Do not use an AI-generated room image.</div>
<h2 id="articles">Articles</h2>
<p>Ten guides to launch with. Each one is for one room, and each one lists the size to check before you buy.</p>
"""

def build():
    os.makedirs(os.path.join(SITE, "articles"), exist_ok=True)
    with open(os.path.join(SITE, "style.css"), "w") as f:
        f.write(CSS)
    # articles
    for slug, title, desc, kw, date, photo, body in ARTICLES:
        html = article_page(slug, title, desc, kw, date, photo, body)
        with open(os.path.join(SITE, "articles", slug + ".html"), "w") as f:
            f.write(html)
    # index
    cards = ""
    for slug, title, desc, kw, date, photo, body in ARTICLES:
        cards += f"<div class=\"card\"><h3><a href=\"articles/{slug}.html\">{title}</a></h3><p>{desc}</p><p class=\"meta\">{date}</p></div>\n"
    index = INDEX_BODY + cards
    index += """<h2>Printables</h2>
<p>Free pantry labels and a free one-page declutter checklist, plus a full cleaning schedule printable. See the <a href="printables.html">Printables page</a>.</p>
<h2>How this site works</h2>
<p>TidyTiny is a free blog on a free subdomain. When traffic grows, it will move to its own domain, and this subdomain will redirect to the new domain. No content will be lost in the move. Product links may earn a small commission. See the <a href="disclosure.html">Disclosure page</a>.</p>
"""
    with open(os.path.join(SITE, "index.html"), "w") as f:
        f.write(page("Small-Space Home Organisation for Renters", "TidyTiny: small apartment organization for renters. One room at a time, no drilling, no renovation.", index, depth=0))
    # printables
    pb = """<h1>Printables</h1>
<p>Free printables for small flats. Print the free pages now. The full sets are coming soon.</p>
<div class="card"><h3>Free pantry labels printable</h3><p>Label each shelf by group and each box by contents. Use the labels from the Small Pantry Organization article. Free sample page. Full set coming soon.</p><p class="meta">Photo placeholder. Search Pixabay or Pexels for: pantry labels, kitchen pantry shelves.</p></div>
<div class="card"><h3>Free one-page declutter checklist</h3><p>The checklist from the Small Apartment Declutter Checklist article. Room by room, thirty minutes each. Free page. Tick each room as you finish it.</p><p class="meta">Photo placeholder. Search Pixabay or Pexels for: declutter checklist, tidy home checklist.</p></div>
<div class="card"><h3>Full cleaning schedule printable</h3><p>A weekly cleaning routine for small flats, so the flat stays clear after the declutter. Full set coming soon.</p></div>
<p>Printables are made for home use. Do not resell the free pages.</p>
"""
    with open(os.path.join(SITE, "printables.html"), "w") as f:
        f.write(simple_page("printables.html", "Printables", "Free pantry labels and declutter checklist printables for small flats.", pb))
    # about
    ab = """<h1>About TidyTiny</h1>
<p>TidyTiny is a small-space organisation blog for people who rent. It covers small apartments, studios, and one-bedroom homes. Every guide is for one room at a time, and every idea is renter-friendly, which means no drilling and no damage to the home.</p>
<p>This is a separate, faceless blog. It is not a personal blog and it does not show a face or a home. The guides are written from public research into storage products and small-space methods, and they always say to check the price, size, and weight limit on the shop before you buy. The site has not used every product it names, and it never claims to have done so.</p>
<p>TidyTiny started on a free subdomain so the idea could be tested before any money was spent. When traffic grows, it will move to its own domain, and the free subdomain will redirect to the new domain.</p>
"""
    with open(os.path.join(SITE, "about.html"), "w") as f:
        f.write(simple_page("about.html", "About", "About TidyTiny: a small-space organisation blog for renters.", ab))
    # contact
    ct = """<h1>Contact</h1>
<p>Questions about an article, a printable, or a correction? Email <a href="mailto:yasirghanchi01@gmail.com">yasirghanchi01@gmail.com</a>.</p>
<p>Please include the article title and the point you are asking about. Corrections are welcome. If a size, price, or product link is out of date, say so and it will be checked.</p>
"""
    with open(os.path.join(SITE, "contact.html"), "w") as f:
        f.write(simple_page("contact.html", "Contact", "Contact TidyTiny by email.", ct))
    # privacy
    pr = """<h1>Privacy Policy</h1>
<p>TidyTiny does not run its own accounts, logins, or comments. It does not ask for your name, address, or payment details.</p>
<p>If you email the site, your email address is used only to reply to you. It is not sold or shared.</p>
<p>This site may use affiliate links. When you click an affiliate link, the shop may set a cookie to track the visit. That cookie is set by the shop, not by TidyTiny. See the <a href="disclosure.html">Disclosure page</a>.</p>
<p>This site does not run its own analytics at launch. If analytics are added later, this page will be updated to say so.</p>
"""
    with open(os.path.join(SITE, "privacy.html"), "w") as f:
        f.write(simple_page("privacy.html", "Privacy Policy", "Privacy policy for TidyTiny.", pr))
    # disclosure
    dc = """<h1>Affiliate Disclosure</h1>
<p>TidyTiny may earn a small commission if you buy a product through a link on this site, at no extra cost to you. This helps pay for the site.</p>
<p>Product prices, sizes, and weight limits change. Always check the price, size, and weight limit on the shop before you buy. The site has not used every product it names, and it never claims to have done so.</p>
<p>Links to Amazon are affiliate links. Printables are the site's own products. No brand pays TidyTiny to recommend a product.</p>
"""
    with open(os.path.join(SITE, "disclosure.html"), "w") as f:
        f.write(simple_page("disclosure.html", "Affiliate Disclosure", "Affiliate disclosure for TidyTiny.", dc))
    # robots
    with open(os.path.join(SITE, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: " + BASE + "sitemap.xml\n")
    # sitemap
    urls = ["", "printables.html", "about.html", "contact.html", "privacy.html", "disclosure.html"]
    urls += ["articles/" + s + ".html" for s, *_ in ARTICLES]
    sm = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
    for u in urls:
        sm += f"  <url><loc>{BASE}{u}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n"
    sm += "</urlset>\n"
    with open(os.path.join(SITE, "sitemap.xml"), "w") as f:
        f.write(sm)
    # site README
    rd = """# TidyTiny site (free subdomain build)

Free URL: https://yasirghanchi01-png.github.io/tidytiny/
Status: files ready, NOT deployed live, NO GitHub repo created, NO domain bought, NO Pinterest account created, NO pins posted.

## What is here
- index.html, style.css, 10 article pages under articles/, printables.html, about.html, contact.html, privacy.html, disclosure.html, robots.txt, sitemap.xml
- 10 articles, each 550-700 words, from keywords-articles.md. No em dashes. No invented prices, sizes, or product claims. Affiliate disclosure on each article page.
- Light theme, English, mobile-friendly, no external fonts, no JavaScript, no tracking at launch.

## Images: NOT included yet
No AI-generated room photos were used. Each article page has a photo placeholder naming the Pixabay/Pexels search terms to use. Add real stock photos before launch, one per article, cropped for the page. Pin images are separate (1000x1500, made with scripts/make_pin.py at pin time).

## Future custom domain (do NOT buy yet)
When traffic grows, buy a short .com domain and:
1. Point the domain at the same GitHub Pages site.
2. Keep https://yasirghanchi01-png.github.io/tidytiny/ live as a redirect to the new domain, so old Pinterest pin links keep working.
3. Update sitemap.xml, robots.txt, and the Pinterest profile link to the new domain.
4. Re-claim the website in Pinterest.
Do not delete the subdomain. Old pins link to it.

## Still missing before launch
- Name approval: working name is TidyTiny (not final until Yasir confirms).
- Real stock photos, one per article.
- Deploy to GitHub Pages (needs Yasir's GitHub account, not done here).
- Pinterest business account + 10-day warmup (1 pin/day, no link on first pins).
- Amazon Associates signup (only when ready to add affiliate links; links are placeholders in text until then, no live affiliate IDs in these files).
"""
    with open(os.path.join(SITE, "README.md"), "w") as f:
        f.write(rd)
    print("built", len(ARTICLES), "articles")

if __name__ == "__main__":
    build()
