#!/usr/bin/env python3
"""Génère le site bilingue (FR à la racine, EN dans /en/) : python3 build_v2.py
Contenus : data/site.json, projects.json, gallery.json (FR) et *.en.json (EN)."""
import json, html, os, copy

BASE = "https://guingmpah-tsapi.github.io"
E = html.escape
L = lambda f: json.load(open(f, encoding="utf-8"))
SITE_FR, SITE_EN = L("data/site.json"), L("data/site.en.json")
PROJ_FR, PROJ_EN = L("data/projects.json"), L("data/projects.en.json")
GAL_FR, GAL_EN = L("data/gallery.json"), L("data/gallery.en.json")

# ---------- chaînes d'interface ----------
UI = {
 "fr": dict(skip="Aller au contenu", home_title="Adrien Julien, Graphic & Visual Designer à Yaoundé",
  home_desc="Portfolio d’Adrien Julien, graphiste à Yaoundé : identités visuelles, logos, campagnes digitales et supports print. Disponible en freelance.",
  nav=[("projets", "Projets"), ("galerie", "Galerie"), ("apropos", "À propos"), ("expertises", "Expertises"), ("contact", "Contact")],
  eyebrow="Portfolio 2027 · Yaoundé, Cameroun", tagline="Des identités qui se distinguent. Des visuels qui communiquent.",
  lead="Identité de marque, campagnes digitales, print et événementiel.", badge="Disponible pour des missions freelance",
  b1="Voir les projets", b2="Me contacter", sel="Projets sélectionnés", sel_h="Des marques, de la création à leur déclinaison.",
  more="Voir l’étude de cas →", gal="Toutes les réalisations", gal_h="La galerie.", all="Tout", filt="Filtrer par catégorie",
  st_one="{n} réalisation affichée", st_many="{n} réalisations affichées", viewer="Visionneuse d’images", prev="Image précédente",
  nxt="Image suivante", close="Fermer", closeb="Fermer la visionneuse", enlarge="Agrandir : ", about="À propos",
  about_h="Un regard de graphiste, une approche de communicant.", exp="Expertises", exp_h="Ce que je fais, et où on le voit.",
  work="Réalisations :", tools="Logiciels", par="Parcours", par_h="Formation et expérience.", contact="Contact",
  contact_h="Créons quelque chose qui a du sens.", p1="Missions freelance et collaborations",
  p1t="Logo, charte graphique, flyers, visuels pour les réseaux sociaux : décrivez-moi votre besoin.", p2="Stages et opportunités",
  p2t="Je suis étudiant en Licence 2 et je reste ouvert aux stages et aux collaborations ponctuelles.", mail1="Projet%20graphique",
  mail2="Opportunit%C3%A9", wa="Bonjour%20Adrien%2C%20j%27ai%20vu%20votre%20portfolio.", foot="© 2026 Adrien Julien, Graphic &amp; Visual Designer, Yaoundé (Cameroun)",
  back="← Tous les projets", nextp="Projet suivant : ", case_t="{n}, étude de cas | Adrien Julien", palette="Palette", cases="Études de cas",
  aria_nav="Navigation principale", brand="Adrien Julien, accueil", ids=dict(projets="projets", galerie="galerie", apropos="apropos", expertises="expertises", parcours="parcours", contact="contact"),
  switch="EN", switch_lang="en", switch_label="Read in English", locale="fr_FR", home_dir="", case_dir="projets", sitemap="Aperçu de réalisations", cat=lambda c: c),
 "en": dict(skip="Skip to content", home_title="Adrien Julien, Graphic & Visual Designer in Yaoundé",
  home_desc="Portfolio of Adrien Julien, graphic designer in Yaoundé: brand identities, logos, digital campaigns and print. Available for freelance work.",
  nav=[("work", "Work"), ("gallery", "Gallery"), ("about", "About"), ("expertise", "Expertise"), ("get-in-touch", "Contact")],
  eyebrow="Portfolio 2027 · Yaoundé, Cameroon", tagline="Design for brands. Visuals with purpose.",
  lead="Brand identity, digital campaigns, print and events.", badge="Available for freelance work",
  b1="View work", b2="Get in touch", sel="Selected work", sel_h="Brands, from creation to rollout.",
  more="View case study →", gal="All work", gal_h="The gallery.", all="All", filt="Filter by category",
  st_one="{n} piece shown", st_many="{n} pieces shown", viewer="Image viewer", prev="Previous image",
  nxt="Next image", close="Close", closeb="Close the viewer", enlarge="Enlarge: ", about="About",
  about_h="A designer’s eye, a communicator’s approach.", exp="Expertise", exp_h="What I do, and where to see it.",
  work="Work:", tools="Software", par="Background", par_h="Education and experience.", contact="Contact",
  contact_h="Let’s create something meaningful.", p1="Freelance projects and collaborations",
  p1t="Logo, brand identity, flyers, social media visuals: tell me about your need.", p2="Internships and opportunities",
  p2t="I’m a second-year undergraduate student and I remain open to internships and one-off collaborations.", mail1="Design%20project",
  mail2="Opportunity", wa="Hello%20Adrien%2C%20I%20saw%20your%20portfolio.", foot="© 2026 Adrien Julien, Graphic &amp; Visual Designer, Yaoundé (Cameroon)",
  back="← All work", nextp="Next project: ", case_t="{n}, case study | Adrien Julien", palette="Palette", cases="Case studies",
  aria_nav="Main navigation", brand="Adrien Julien, home", ids=dict(projets="work", galerie="gallery", apropos="about", expertises="expertise", parcours="background", contact="get-in-touch"),
  switch="FR", switch_lang="fr", switch_label="Lire en français", locale="en_US", home_dir="en/", case_dir="en/projects", sitemap="Work preview", cat=None),
}
GCAT = GAL_EN["cats"]
UI["en"]["cat"] = lambda c: GCAT.get(c, c)


def thumb(path):
    """miniature légère (img/t/...) pour la galerie et les cartes ; l'image complète n'est chargée qu'à l'agrandissement"""
    return "img/t/" + os.path.basename(path)


def make_thumbs(width=560):
    try:
        from PIL import Image
    except ImportError:
        return
    os.makedirs("img/t", exist_ok=True)
    paths = [g["src"] for g in GAL_FR] + [p["cover"] for p in PROJ_FR]
    for p in paths:
        dst = thumb(p)
        if os.path.exists(dst) or not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(dst, "WEBP", quality=78, method=6)


def load(lang):
    if lang == "fr":
        gal = [g for g in GAL_FR if not g.get("hidden") and not g.get("removed")]
        return SITE_FR, copy.deepcopy(PROJ_FR), gal
    projects = copy.deepcopy(PROJ_FR)
    for p, e in zip(projects, PROJ_EN):
        assert p["slug"] == e["slug"]
        for k in ("discipline", "summary", "cover_alt", "meta", "intro"):
            p[k] = e[k]
        for s, es in zip(p["sections"], e["sections"]):
            s["title"], s["text"] = es["title"], es["text"]
            if "swatches" in es:
                s["swatches"] = es["swatches"]
            for f, ef in zip(s["figures"], es["figures"]):
                f["alt"], f["caption"] = ef["alt"], ef["caption"]
    site = copy.deepcopy(SITE_FR)
    site.update(about=SITE_EN["about"], expertises=SITE_EN["expertises"], timeline=SITE_EN["timeline"])
    gal = []
    for g in GAL_FR:
        if g.get("hidden") or g.get("removed"):
            continue
        g = dict(g)
        g["title"] = GAL_EN["titles"].get(g["id"], g["title"])
        g["alt"] = GAL_EN["alts"].get(g["id"], g["title"])
        if g.get("tag"):
            g["tag"] = GAL_EN["tags"].get(g["tag"], g["tag"])
        g["cat_label"] = GCAT.get(g["cat"], g["cat"])
        gal.append(g)
    return site, projects, gal


def paths(lang, root_kind, slug=None):
    """chemin relatif à la racine du site"""
    u = UI[lang]
    return u["home_dir"] if root_kind == "home" else f"{u['case_dir']}/{slug}/"


def alt_path(lang, kind, slug=None):
    return paths("en" if lang == "fr" else "fr", kind, slug)


def head(lang, title, desc, kind, slug, root, og="og.jpg", extra=""):
    u = UI[lang]
    path = paths(lang, kind, slug)
    fr, en = paths("fr", kind, slug), paths("en", kind, slug)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}/{path}">
<link rel="alternate" hreflang="fr" href="{BASE}/{fr}">
<link rel="alternate" hreflang="en" href="{BASE}/{en}">
<link rel="alternate" hreflang="x-default" href="{BASE}/{fr}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{u['locale']}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}/{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17191d">
<link rel="icon" type="image/png" sizes="32x32" href="{root}favicon-32.png">
<link rel="apple-touch-icon" href="{root}favicon.png">
<link rel="preload" href="{root}assets/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/syne-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/style.css">
{extra}
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
"""


def header(lang, root, kind="home", slug=None, current=""):
    u = UI[lang]
    home = root + u["home_dir"]
    items = "".join(f'<li><a href="{home}#{i}"{" aria-current=\"page\"" if (current == i) else ""}>{lbl}</a></li>\n' for i, lbl in u["nav"])
    sw_href = root + alt_path(lang, kind, slug)
    sw_pv = ("en-" if lang == "fr" else "") + ("home" if kind == "home" else slug)
    if lang == "en":
        sw_pv = "home" if kind == "home" else slug
    switch = f'<li><a class="lang-switch" href="{sw_href}" hreflang="{u["switch_lang"]}" lang="{u["switch_lang"]}" data-pv="{sw_pv}" aria-label="{u["switch_label"]}">{u["switch"]}</a></li>'
    pvhome = ("en-home" if lang == "en" else "home")
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="{home}" data-pv="{pvhome}" aria-label="{u['brand']}"><img src="{root}img/logo-aj-ivoire.png" alt="" width="223" height="171"></a>
<button class="menu-btn" aria-expanded="false">Menu</button>
<nav class="mainnav" aria-label="{u['aria_nav']}"><ul>
{items}{switch}
</ul></nav></div></header>
"""


def footer(lang, root, site, script=True):
    u = UI[lang]
    s = f"""<footer><div class="wrap">
<p>{u['foot']}</p>
<ul>
<li><a href="{site['linkedin']}" rel="noopener" target="_blank">LinkedIn</a></li>
<li><a href="{site['facebook']}" rel="noopener" target="_blank">Facebook</a></li>
<li><a href="{site['whatsapp_base']}" rel="noopener" target="_blank">WhatsApp</a></li>
</ul></div></footer>
"""
    return s + (f'<script src="{root}assets/js/main.js" defer></script>\n</body></html>\n' if script else "")


def home_main(lang, site, projects, gallery, root):
    u = UI[lang]
    ids = u["ids"]
    cards = ""
    for p in projects:
        pv = ("en-" if lang == "en" else "") + p["slug"]
        href = root + paths(lang, "case", p["slug"])
        cards += f"""<a class="card reveal" href="{href}" data-pv="{pv}">
<div class="media"><img src="{root}{thumb(p['cover'])}" alt="{E(p['cover_alt'])}" width="{p['cover_w']}" height="{p['cover_h']}" loading="lazy"></div>
<div class="body"><span class="chip">{E(p['discipline'])}</span>
<h3>{E(p['name'])}</h3><p class="muted">{E(p['summary'])}</p>
<span class="more">{u['more']}</span></div></a>
"""
    cats = []
    for g in gallery:
        if g["cat"] not in cats:
            cats.append(g["cat"])
    fbtn = f'<button type="button" data-cat="all" aria-pressed="true">{u["all"]}</button>' + "".join(
        f'<button type="button" data-cat="{E(c)}" aria-pressed="false">{E(u["cat"](c))}</button>' for c in cats)
    figs = ""
    for g in gallery:
        tag = f' <span class="chip">· {E(g["tag"])}</span>' if g.get("tag") else ""
        figs += f"""<figure data-cat="{E(g['cat'])}" data-title="{E(g['title'])}">
<button type="button" class="thumb" aria-label="{u['enlarge']}{E(g['title'])}"><img src="{root}{thumb(g['src'])}" data-full="{root}{g['src']}" alt="{E(g['alt'])}" width="{g['w']}" height="{g['h']}" loading="lazy"></button>
<figcaption><b>{E(g['title'])}</b>{tag}</figcaption></figure>
"""
    exp = "".join(f'<article class="reveal"><h3>{E(x["title"])}</h3><p>{E(x["text"])}</p><p><strong>{u["work"]}</strong> {E(", ".join(x["projects"]))}</p></article>\n' for x in site["expertises"])
    tools = "".join(f"<li>{E(t)}</li>" for t in site["tools"])
    tl = "".join(f'<li><time>{E(t["when"])}</time><div><h3>{E(t["title"])}</h3><p class="muted">{E(t["text"])}</p></div></li>' for t in site["timeline"])
    return f"""<section class="hero"><div class="wrap"><div>
<span class="eyebrow">{u['eyebrow']}</span>
<h1>Adrien <span>Julien</span></h1>
<p class="role">Graphic &amp; Visual Designer</p>
<p class="tagline">{u['tagline']}</p>
<p class="lead muted">{u['lead']}</p>
<span class="badge">{u['badge']}</span>
<div class="btn-row"><a class="btn primary" href="#{ids['projets']}">{u['b1']}</a><a class="btn" href="#{ids['contact']}">{u['b2']}</a></div>
</div>
<div class="hero-art" aria-hidden="true">
<img class="tall" src="{root}img/hero-malewa.webp" alt="" width="420" height="596" fetchpriority="high">
<img src="{root}img/hero-smartcamp.webp" alt="" width="420" height="420">
<img src="{root}img/hero-jnb.webp" alt="" width="420" height="280">
</div></div></section>

<section id="{ids['projets']}" aria-labelledby="t-{ids['projets']}" style="padding-top:var(--s4)"><div class="wrap">
<span class="eyebrow">{u['sel']}</span>
<h2 class="h2" id="t-{ids['projets']}">{u['sel_h']}</h2>
<div class="work">
{cards}</div></div></section>

<section id="{ids['galerie']}" aria-labelledby="t-{ids['galerie']}" data-gallery data-status-one="{E(u['st_one'])}" data-status-many="{E(u['st_many'])}"><div class="wrap">
<span class="eyebrow">{u['gal']}</span>
<h2 class="h2" id="t-{ids['galerie']}">{u['gal_h']}</h2>
<div class="filters" role="group" aria-label="{u['filt']}">{fbtn}</div>
<p class="filter-status muted" role="status" aria-live="polite"></p>
<div class="gallery">
{figs}</div>
<dialog class="lb" aria-label="{u['viewer']}"><div class="lb-in">
<img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="" width="1080" height="1080">
<div class="lb-bar"><button type="button" data-act="prev" aria-label="{u['prev']}">←</button>
<span class="lb-cap" aria-live="polite"></span>
<button type="button" data-act="next" aria-label="{u['nxt']}">→</button>
<button type="button" data-act="close" aria-label="{u['closeb']}">{u['close']}</button></div></div></dialog>
</div></section>

<section id="{ids['apropos']}" aria-labelledby="t-{ids['apropos']}"><div class="wrap two">
<div><span class="eyebrow">{u['about']}</span><h2 class="h2" id="t-{ids['apropos']}">{u['about_h']}</h2></div>
<div class="reveal">{''.join(f'<p>{E(p)}</p>' for p in site['about'])}</div>
</div></section>

<section id="{ids['expertises']}" aria-labelledby="t-{ids['expertises']}"><div class="wrap">
<span class="eyebrow">{u['exp']}</span>
<h2 class="h2" id="t-{ids['expertises']}">{u['exp_h']}</h2>
<div class="exp">
{exp}</div>
<ul class="tools" aria-label="{u['tools']}">{tools}</ul>
</div></section>

<section id="{ids['parcours']}" aria-labelledby="t-{ids['parcours']}"><div class="wrap">
<span class="eyebrow">{u['par']}</span>
<h2 class="h2" id="t-{ids['parcours']}">{u['par_h']}</h2>
<ul class="timeline">{tl}</ul></div></section>

<section id="{ids['contact']}" class="contact" aria-labelledby="t-{ids['contact']}"><div class="wrap">
<span class="eyebrow">{u['contact']}</span>
<h2 class="h2" id="t-{ids['contact']}">{u['contact_h']}</h2>
<div class="paths">
<div class="path"><h3>{u['p1']}</h3>
<p>{u['p1t']}</p>
<a class="btn primary" href="{site['whatsapp_base']}?text={u['wa']}" target="_blank" rel="noopener">WhatsApp {E(site['phone'])}</a>
<a class="btn" href="mailto:{site['email']}?subject={u['mail1']}">{E(site['email'])}</a></div>
<div class="path"><h3>{u['p2']}</h3>
<p>{u['p2t']}</p>
<a class="btn primary" href="{site['linkedin']}" target="_blank" rel="noopener">LinkedIn</a>
<a class="btn" href="mailto:{site['email']}?subject={u['mail2']}">E-mail</a></div>
</div></div></section>
"""


def case_main(lang, projects, i, root):
    u = UI[lang]
    p = projects[i]
    nxt = projects[(i + 1) % len(projects)]
    meta = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in p["meta"])
    intro = "".join(f"<p>{E(t)}</p>" for t in p["intro"])
    secs = ""
    for sec in p["sections"]:
        figs = "".join(f"""<figure class="plate"><img src="{root}{f['src']}" alt="{E(f['alt'])}" width="{f['w']}" height="{f['h']}" loading="lazy"><figcaption>{E(f['caption'])}</figcaption></figure>""" for f in sec["figures"])
        cls = "plates cols" if len(sec["figures"]) > 1 and sec.get("cols") else "plates"
        sw = ""
        if sec.get("swatches"):
            sw = f'<ul class="swatches" aria-label="{u["palette"]}">' + "".join(f'<li><i style="background:{c}"></i>{E(n)} {c}</li>' for n, c in sec["swatches"]) + "</ul>"
        txt = "".join(f"<p>{E(t)}</p>" for t in sec.get("text", []))
        secs += f"""<section><div class="wrap"><h2 class="h2">{E(sec['title'])}</h2>
<div class="case-body">{txt}</div>{sw}<div class="{cls}" style="margin-top:var(--s4)">{figs}</div></div></section>
"""
    home = root + u["home_dir"]
    pv_home = "en-home" if lang == "en" else "home"
    pv_next = ("en-" if lang == "en" else "") + nxt["slug"]
    nxt_href = root + paths(lang, "case", nxt["slug"])
    return f"""<div class="case-hero"><div class="wrap">
<a href="{home}#{u['ids']['projets']}" class="chip">{u['back']}</a>
<h1 style="margin-top:var(--s2)">{E(p['name'])}</h1>
<p class="lead muted">{E(p['summary'])}</p>
<dl class="meta">{meta}</dl>
<div class="case-body">{intro}</div></div></div>
{secs}
<div class="wrap"><nav class="next" aria-label="{u['nextp'].strip(' :')}"><a href="{home}#{u['ids']['projets']}">{u['back']}</a>
<a href="{nxt_href}" data-pv="{pv_next}">{u['nextp']}{E(nxt['name'])} →</a></nav></div>
"""


def jsonld(site):
    return '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Adrien Julien", "jobTitle": "Graphic & Visual Designer",
        "url": BASE + "/", "address": {"@type": "PostalAddress", "addressLocality": "Yaoundé", "addressCountry": "CM"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Institut Universitaire Siantou"},
        "sameAs": [site["linkedin"], site["facebook"]]}, ensure_ascii=False) + "</script>"


def write(path, content):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)


def main():
    make_thumbs()
    urls = []
    for lang in ("fr", "en"):
        site, projects, gallery = load(lang)
        u = UI[lang]
        depth_home = "../" if lang == "en" else ""
        h = head(lang, u["home_title"], u["home_desc"], "home", None, depth_home, extra=jsonld(site))
        write(paths(lang, "home") + "index.html" if lang == "en" else "index.html",
              h + header(lang, depth_home, "home") + '<main id="main">\n' + home_main(lang, site, projects, gallery, depth_home) + "</main>\n" + footer(lang, depth_home, site))
        urls.append(paths(lang, "home"))
        for i, p in enumerate(projects):
            root = "../../../" if lang == "en" else "../../"
            h = head(lang, u["case_t"].format(n=p["name"]), p["summary"], "case", p["slug"], root, og=p["cover"])
            write(paths(lang, "case", p["slug"]) + "index.html",
                  h + header(lang, root, "case", p["slug"], current=u["ids"]["projets"]) + '<main id="main" class="case">\n' + case_main(lang, projects, i, root) + "</main>\n" + footer(lang, root, site))
            urls.append(paths(lang, "case", p["slug"]))
    # 404 (FR) et fichiers techniques
    site = SITE_FR
    write("404.html", head("fr", "Page introuvable | Adrien Julien", "Cette page n’existe pas.", "home", None, "/") + header("fr", "/") +
          '<main id="main"><section><div class="wrap"><span class="eyebrow">Erreur 404</span><h1 class="h2">Cette page est introuvable.</h1>'
          '<p class="lead muted">Le lien est peut-être ancien. Reprenez depuis l’accueil.</p><div class="btn-row"><a class="btn primary" href="/">Retour à l’accueil</a> '
          '<a class="btn" href="/en/">Back to the English site</a></div></div></section></main>\n' + footer("fr", "/", site))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u_ in urls:
        xml += f"<url><loc>{BASE}/{u_}</loc></url>\n"
    write("sitemap.xml", xml + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write(".nojekyll", "")
    print("OK :", len(urls), "pages (FR + EN)")


if __name__ == "__main__":
    main()
