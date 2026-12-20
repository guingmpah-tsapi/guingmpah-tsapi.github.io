#!/usr/bin/env python3
"""Aperçu en un seul fichier (FR + EN) : python3 build_preview.py -> preview/portfolio-apercu.html"""
import re, base64, os, mimetypes
import build as B

DATA = {}
PH = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
def inline_imgs(s):
    def rep(m):
        path = m.group(2); mt = mimetypes.guess_type(path)[0] or "image/webp"
        if path not in DATA:
            DATA[path] = "data:%s;base64,%s" % (mt, base64.b64encode(open(path, "rb").read()).decode())
        return 'src="%s" data-k="%s"' % (PH, path)
    return re.sub(r'src="((?:\.\./)*)(img/[^"]+)"', rep, s)

def to_full(s):
    s = re.sub(r' data-full="[^"]*"', '', s)
    return s.replace('img/t/', 'img/')

def fix_links(s):
    s = re.sub(r'href="[^"]*"((?:(?!>)[^>])*?) data-pv="([^"]+)"', r'href="#\2"\1 data-pv="\2"', s)
    return re.sub(r'href="(?:\.\./)*(?:en/)?#', 'href="#', s)

langs = ""
for lang in ("fr", "en"):
    site, projects, gallery = B.load(lang)
    root = "../" if lang == "en" else ""
    croot = "../../../" if lang == "en" else "../../"
    pre = "en-" if lang == "en" else ""
    views = {pre + "home": to_full(B.home_main(lang, site, projects, gallery, root))}
    for i, p in enumerate(projects):
        views[pre + p["slug"]] = B.case_main(lang, projects, i, croot)
    body = ""
    for k, v in views.items():
        cls = "view" if k.endswith("home") else "view case"
        hid = "" if k == "home" else " hidden"
        body += '<div class="%s" id="v-%s"%s>%s</div>\n' % (cls, k, hid, fix_links(inline_imgs(v)))
    hdr = fix_links(inline_imgs(B.header(lang, root, "home")))
    ftr = B.footer(lang, root, site, script=False)
    skip = '<a class="skip" href="#main-%s">%s</a>' % (lang, B.UI[lang]["skip"])
    hid = "" if lang == "fr" else " hidden"
    langs += '<div class="lang" id="L-%s" lang="%s"%s>%s%s<main id="main-%s">\n%s</main>\n%s</div>\n' % (lang, lang, hid, skip, hdr, lang, body, ftr)

css = open("assets/css/style.css", encoding="utf-8").read()
css = re.sub(r"url\(\.\./fonts/([^)]+)\)", lambda m: "url(data:font/woff2;base64,%s)" % base64.b64encode(open("assets/fonts/" + m.group(1), "rb").read()).decode(), css)
css += """
:root{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px);color-scheme:dark}
html{scroll-padding-top:calc(5rem + env(safe-area-inset-top,0px))}
header.top{top:env(safe-area-inset-top,0px)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:60}
.view[hidden],.lang[hidden]{display:none}
"""
import json as _j
js = "var IMGS=" + _j.dumps(DATA) + ";document.querySelectorAll('img[data-k]').forEach(function(i){i.src=IMGS[i.getAttribute('data-k')];});\n" + open("assets/js/main.js", encoding="utf-8").read()
route = """
(function(){
  function show(view){
    var lang=view.closest('.lang');
    document.querySelectorAll('.lang').forEach(function(l){l.hidden=(l!==lang);});
    lang.querySelectorAll('.view').forEach(function(v){v.hidden=(v!==view);});
    document.documentElement.lang=lang.getAttribute('lang');
  }
  function go(){
    var h=location.hash.slice(1);
    if(h.indexOf('main')===0)return;
    var v=document.getElementById('v-'+h);
    if(v){show(v);window.scrollTo(0,0);return;}
    var el=h&&document.getElementById(h);
    if(el){var view=el.closest('.view');if(view){show(view);}el.scrollIntoView();return;}
    show(document.getElementById('v-home'));
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a.lang-switch');if(!a)return;
    var cur=document.querySelector('.lang:not([hidden]) .view:not([hidden])');if(!cur)return;
    var id=cur.id.slice(2);e.preventDefault();
    location.hash=(id.indexOf('en-')===0)?id.slice(3):'en-'+id;
  });
  window.addEventListener('hashchange',go);go();
})();
"""
meta = ("Portfolio d’Adrien Julien, graphiste à Yaoundé, en français et en anglais : identités visuelles, logos, flyers, campagnes digitales et supports print. "
        "Page sombre aux accents verts et orange, avec études de cas, galerie filtrable et contact.")
out = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>Adrien Julien, Graphic &amp; Visual Designer (aperçu FR/EN)</title>
<meta name="claude:search" content="%s">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>%s</style></head><body>
%s<script>%s%s</script></body></html>""" % (meta, css, langs, js, route)
os.makedirs("preview", exist_ok=True)
open("preview/portfolio-apercu.html", "w", encoding="utf-8").write(out)
print("Aperçu :", round(len(out) / 1048576, 2), "Mo")
