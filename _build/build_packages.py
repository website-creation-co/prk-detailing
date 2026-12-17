"""Builds the three package pages (maintenance.html, full-detail.html, interior-reset.html).

Edit the PACKS data below, then run:  python _build/build_packages.py
Every page is plain HTML (no JavaScript needed to see the content). The folder starts with "_" so GitHub Pages
does not publish it.

Only verified information goes here. Sources: PRK's business listing (maintenance package for cars in decent
shape, a fuller service for cars that aren't, priced by sedan vs SUV/truck, every price subject to the car's
condition, extras chosen individually, Maintenance from $100 / $120) and what customers say in PRK's Google
reviews. Only Maintenance has a confirmed price. Ask Parwiz before adding any other price, time or inclusion.
"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PHONE = "+16192537664"
PHONE_TXT = "(619) 253-7664"
REVIEWS = ("https://www.google.com/maps/place/PRK+auto+mobile+detailing/@33.0265196,-117.0808719,17z/data=!4m8!3m7"
           "!1s0x80dbf7da503fb979:0x9a0575e452c4d544!8m2!3d33.0265196!4d-117.0808719!9m1!1b1!16s%2Fg%2F11v61j9shh")

PACKS = {
    "maintenance": dict(
        name="Maintenance Detail", price={"sedan": 100, "suv": 120},
        tagline="For cars that are already kept in decent shape. A regular refresh, inside and out, right where your car is parked.",
        meta=["📍 We come to you", "🗓 Every day, 7 AM – 7 PM", "🚗 Sedan or SUV/truck pricing"],
        steps=[("Interior & exterior", "PRK details both the inside and the outside of your car."),
               ("At your home or work", "Fully mobile. You don't drive anywhere or wait in a lobby."),
               ("Priced by vehicle size", "From $100 for sedans and coupes, from $120 for SUVs and trucks."),
               ("Extras when you need them", "Pet hair removal, clay and wax and other extras are added individually.")],
        good=["Cars that are already in decent shape", "Keeping your car clean on a regular schedule", "Cars and motorcycles alike"],
        pairs=["Pet hair removal", "Clay bar & wax", "Headlight restoration"],
        quote="Every single time, they exceed my expectations.",
        faq=[("How much is it?", "From $100 for a sedan or coupe and from $120 for an SUV or truck. The final price depends on the condition of the vehicle."),
             ("Is this the right package for my car?", "It's meant for cars that are kept in decent shape. If it's been a while, ask about the Full Detail. Text a photo and Parwiz will tell you."),
             ("Where do you do it?", "At your home or work. PRK is mobile and comes to you, any day from 7 AM to 7 PM.")]),
    "full-detail": dict(
        name="Full Detail", badge="Most complete",
        tagline="The fuller service for cars that need more than a refresh. Inside and out, every nook and cranny, at your place.",
        meta=["⏱ About 3 hours", "📍 We come to you", "🗓 Every day, 7 AM – 7 PM"],
        steps=[("Inside and out, one visit", "Interior and exterior done together. Customers say their cars look like they came from the dealership."),
               ("Deep cleaning", "The every-nook-and-cranny clean customers mention again and again in their reviews."),
               ("Plastics conditioned", "Interior and exterior plastics conditioned, as one customer described after a full detail."),
               ("Done in about 3 hours", "One reviewer's full detail took about 3 hours, done at their place by a two-person team.")],
        good=["Cars that haven't been detailed in a long time", "Getting a car ready to sell", "Older cars you just bought"],
        pairs=["Pet hair removal", "Odor removal", "Headlight restoration"],
        quote="Every nook and cranny was meticulously cleaned.",
        faq=[("How much is a Full Detail?", "It's priced by quote, because every price depends on the size and condition of the vehicle. Text a couple of photos for an exact price."),
             ("How long does it take?", "About 3 hours, based on what customers report. It depends on the vehicle."),
             ("Do you come to me?", "Yes. PRK is mobile and comes to your home or work, any day from 7 AM to 7 PM.")]),
    "interior-reset": dict(
        name="Interior Reset",
        tagline="Kids, dogs, road trips, spills. A deep clean that takes the inside of your car back to fresh.",
        meta=["📍 We come to you", "🗓 Every day, 7 AM – 7 PM", "💬 Priced by quote"],
        steps=[("Pet hair removal", "Customers say PRK got out dog hair they'd been fighting for months."),
               ("Odor removal", "Lingering smells taken care of, one of the services customers mention in reviews."),
               ("Stain removal", "From coffee spills to white paint on a floor mat, as one customer described."),
               ("Carpet & seat deep clean", "A deep interior clean for family cars that have been through it all.")],
        good=["Family cars with kids and car seats", "Dog owners", "Cars with a smell that won't go away"],
        pairs=["Odor removal", "Stain removal", "Pet hair removal"],
        quote="He did an absolutely outstanding job. Our cars feel new!",
        faq=[("How much is an Interior Reset?", "It's priced by quote, since it depends on the size and condition of the car. Text a few photos of the inside for an exact price."),
             ("Can you really get dog hair out?", "Several of PRK's Google reviews are from dog owners who had tried for months to get it out themselves."),
             ("Do you come to me?", "Yes. PRK is mobile and comes to your home or work, any day from 7 AM to 7 PM.")]),
}
BENEFITS = [("📍", "We come to you", "Fully mobile, at your home or work. No drop-off, no waiting room."),
            ("⭐", "5.0 from 82 reviews", "Every Google review PRK has is five stars."),
            ("🗓", "Open every day", "7 AM to 7 PM, seven days a week, weekends included."),
            ("💬", "Straight pricing", "Prices depend on your car's condition, so you get a quote before any work starts.")]

STYLE = (ROOT / "_build" / "package-style.html").read_text(encoding="utf-8")
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
e = lambda s: escape(s, quote=True)


def sms(name, size="sedan"):
    from urllib.parse import quote
    veh = "SUV/truck" if size == "suv" else "car"
    return f"sms:{PHONE}?&body=" + quote(f"Hi Parwiz! I'd like to book a {name} for my {veh}.")


def page(key, P):
    em_name = re.sub(r" (\S+)$", r" <em>\1</em>", e(P["name"]))
    badge = f'<span class="badge">{e(P["badge"])}</span>' if P.get("badge") else ""
    if P.get("price"):
        pricebox = (f'<div class="price"><small>from</small>$<span id="price" data-sedan="{P["price"]["sedan"]}" data-suv="{P["price"]["suv"]}">{P["price"]["sedan"]}</span></div>'
                    '<div class="toggle" role="tablist" aria-label="Vehicle size"><button class="on" data-size="sedan" role="tab" aria-selected="true">Sedan / Coupe</button>'
                    '<button data-size="suv" role="tab" aria-selected="false">SUV / Truck</button></div>')
    else:
        pricebox = ('<div class="price quote"><small>price</small>By quote</div>'
                    '<p class="qnote">Depends on your car\'s size and condition. Text a couple of photos for an exact price.</p>')
    meta = "".join(f"<span>{e(m)}</span>" for m in P["meta"])
    gallery = "".join(
        f'<div class="frame zoom rv"><img src="images/pkg-{key}-{i}.svg" alt="{e(P["name"])} {t.lower()} photo (placeholder)" loading="lazy" style="border-radius:var(--r)"><span class="ph-tag">PLACEHOLDER</span></div>'
        for i, t in enumerate(["Before", "After", "Close-up"], 1))
    steps = "".join(f'<div class="stepc rv"><div class="n">{i:02d}</div><div><h4>{e(a)}</h4><p>{e(b)}</p></div></div>' for i, (a, b) in enumerate(P["steps"], 1))
    bens = "".join(f'<div class="ben rv"><div class="ic">{a}</div><h4>{e(b)}</h4><p>{e(c)}</p></div>' for a, b, c in BENEFITS)
    good = "".join(f"<li>{e(g)}</li>" for g in P["good"])
    pairs = "".join(f'<a class="pair" href="index.html#addons"><b>{e(p)}</b><span>Ask for price</span></a>' for p in P["pairs"])
    faq = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(P["faq"]))
    def other(k, o):
        if o.get("price"):
            s, u = o["price"]["sedan"], o["price"]["suv"]
            go = f'<div class="go" data-sedan="${s} →" data-suv="${u} →">${s} →</div>'
        else:
            go = '<div class="go">Quote →</div>'
        lead = e(o["tagline"].split(".")[0])
        return f'<a class="other" data-other href="{k}.html"><div><h4>{e(o["name"])}</h4><p>{lead}.</p></div>{go}</a>'
    others = "".join(other(k, o) for k, o in PACKS.items() if k != key)
    name = e(P["name"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} | PRK Auto Mobile Detailing</title>
<meta name="description" content="{e(P["tagline"])}">
<!-- PREVIEW: hidden from search engines until the owner approves it -->
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#07090d">
<!-- GENERATED by _build/build_packages.py: edit the data there, not this file -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{STYLE}
</head>
<body id="top">

<div class="ribbon">Preview built for PRK Auto Mobile Detailing · not live yet</div>

<nav>
  <div class="wrap">
    <a href="index.html" class="logo"><b>PRK</b> Auto <span>Mobile Detailing</span></a>
    <div class="links">
      <a href="index.html#reviews">Reviews</a>
      <a href="index.html#packages">Packages</a>
      <a href="index.html#gallery">Gallery</a>
      <a href="index.html#faq">FAQ</a>
      <a href="tel:{PHONE}" class="btn btn-main">Call now</a>
    </div>
  </div>
</nav>

<header class="top">
  <div class="wrap">
    <div>
      <a class="back rv" href="index.html#packages">← All packages</a>
      <h1 class="rv">{em_name}{badge}</h1>
      <p class="tagline rv">{e(P["tagline"])}</p>
      <div class="pricebox rv">{pricebox}</div>
      <div class="meta rv">{meta}</div>
      <div class="cta rv">
        <a class="btn btn-main" href="tel:{PHONE}">{PHONE_SVG} Call to book</a>
        <a class="btn btn-ghost" data-sms href="{e(sms(P["name"]))}">Text to book</a>
      </div>
    </div>
    <!-- PHOTO: swap images/pkg-{key}.svg for one of Parwiz's photos -->
    <div class="frame hero zoom rv" style="border-radius:var(--r)"><img src="images/pkg-{key}.svg" alt="{name} photo (placeholder)"><span class="ph-tag">PLACEHOLDER</span></div>
  </div>
</header>

<section style="padding-top:20px">
  <div class="wrap">
    <div class="eyebrow">The work</div>
    <h2 class="rv" style="margin-bottom:36px">See it for yourself.</h2>
    <!-- PHOTOS: swap images/pkg-{key}-1/2/3.svg for real before / after / close-up shots -->
    <div class="gallery">{gallery}</div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="eyebrow">What's included</div>
    <h2 class="rv" style="margin-bottom:36px">What you get.</h2>
    <div class="steps">{steps}</div>
    <p class="src rv">Based on PRK's business listing and what customers describe in their Google reviews. Ask Parwiz for the exact checklist for your car.</p>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="eyebrow">Why PRK</div>
    <h2 class="rv" style="margin-bottom:36px">The benefits.</h2>
    <div class="benefits">{bens}</div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap two">
    <div class="panel rv"><h3>Perfect for</h3><ul class="good">{good}</ul></div>
    <div class="panel rv"><h3>Add-ons</h3><div class="pairs">{pairs}</div></div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <a class="rev rv" href="{e(REVIEWS)}" target="_blank" rel="noopener">
      <div><span class="stars">★★★★★</span><q>{e(P["quote"])}</q><small>Google review · 5.0 from 82 reviews</small></div>
      <span class="btn btn-ghost">Read all reviews →</span>
    </a>
  </div>
</section>

<section style="padding-top:0" class="faq">
  <div class="wrap">
    <div class="eyebrow">Questions</div>
    <h2 class="rv" style="margin-bottom:20px">Good to know.</h2>
    <div>{faq}</div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="eyebrow">Other packages</div>
    <div class="others">{others}</div>
  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2 class="rv">Ready for a {name}?</h2>
    <p class="sub rv" style="margin:16px auto 0">We come to you, any day from 7 AM to 7 PM.</p>
    <div class="cta rv">
      <a class="btn btn-main" href="tel:{PHONE}">Call to book · {PHONE_TXT}</a>
      <a class="btn btn-ghost" data-sms href="{e(sms(P["name"]))}">Text to book</a>
      <a class="btn btn-ghost" href="index.html#packages">← Back to packages</a>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <a href="index.html" class="logo"><b>PRK</b> Auto <span>Mobile Detailing</span></a>
    <div>Mobile detailing · Rancho Bernardo &amp; North County San Diego · {PHONE_TXT}</div>
    <div>© <span id="yr">2026</span> PRK Auto Mobile Detailing</div>
  </div>
</footer>

<a class="fquote" href="index.html#quote">Get a free quote</a>
<div class="mbar">
  <a href="tel:{PHONE}">Call</a>
  <a href="index.html#quote">Free quote</a>
</div>

<script>
// Sedan / SUV switch (only on pages with a confirmed price) + booking text matches the size
const NAME = {name!r};
let size = new URLSearchParams(location.search).get("size") === "suv" ? "suv" : "sedan";
function setSize(s) {{
  size = s;
  document.querySelectorAll(".toggle button").forEach(b => {{ const on = b.dataset.size === s; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); }});
  const p = document.getElementById("price"); if (p) p.textContent = p.dataset[s];
  document.querySelectorAll("[data-other] [data-sedan]").forEach(g => g.textContent = g.dataset[s]);
  document.querySelectorAll("[data-other]").forEach(a => a.href = a.getAttribute("href").split("?")[0] + "?size=" + s);
  const body = encodeURIComponent(`Hi Parwiz! I'd like to book a ${{NAME}} for my ${{s === "suv" ? "SUV/truck" : "car"}}.`);
  document.querySelectorAll("[data-sms]").forEach(a => a.href = "sms:{PHONE}?&body=" + body);
}}
document.querySelectorAll(".toggle button").forEach(b => b.addEventListener("click", () => setSize(b.dataset.size)));
setSize(size);
document.getElementById("yr").textContent = new Date().getFullYear();
// Reveal on scroll
const io = new IntersectionObserver(es => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add("in"); io.unobserve(x.target); }} }}), {{ threshold: .12 }});
document.querySelectorAll(".rv").forEach(el => io.observe(el));
</script>
</body>
</html>
'''


for key, P in PACKS.items():
    (ROOT / f"{key}.html").write_text(page(key, P), encoding="utf-8")
    print("wrote", f"{key}.html")

# Old link format (package.html?p=...) forwards to the new pages
(ROOT / "package.html").write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="robots" content="noindex, nofollow"><title>PRK Auto Mobile Detailing</title>
<script>const p = new URLSearchParams(location.search); const k = {list(PACKS)!r}.includes(p.get("p")) ? p.get("p") : "full-detail";
location.replace(k + ".html" + (p.get("size") ? "?size=" + p.get("size") : ""));</script>
<meta http-equiv="refresh" content="0; url=full-detail.html"></head>
<body><a href="full-detail.html">Go to packages</a></body></html>
''', encoding="utf-8")
print("wrote package.html (redirect)")
