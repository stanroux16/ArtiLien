#!/usr/bin/env python3
"""Page d'accueil d'artilien.com (racine du dépôt privé) : présentation, démos, tarif, contact, mentions légales.
Usage : python3 build_home.py [dossier_sortie]  (défaut : ../dist-home). Prérequis : python3 ../build.py (démos dans ../dist/) + google-chrome pour les captures."""
import sys, pathlib, shutil, subprocess, json, html, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist-home"
E = html.escape
DEMOS = [("demo-bouche", "Commerces de bouche"), ("demo-beaute", "Beauté et bien-être"), ("demo-batiment", "Bâtiment et artisans"), ("demo-auto", "Automobile"), ("demo-boutique", "Boutique en ligne")]
FONTS = [("fraunces", 500, "normal"), ("fraunces", 700, "normal"), ("inter", 400, "normal"), ("inter", 500, "normal"), ("inter", 600, "normal")]
EMAIL = "artilien.contact@gmail.com"
TEL = "02 19 12 15 73"; TEL_URI = "+33219121573"
ACC = "#2f5bea"

def faces():
    out = []
    for fam, w, st in FONTS:
        name = "Fraunces" if fam == "fraunces" else "Inter"
        out.append(f"@font-face{{font-family:'{name}';font-weight:{w};font-style:{st};font-display:swap;src:url(/fonts/{fam}-latin-{w}-{st}.woff2) format('woff2')}}")
    return "".join(out)

svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='{ACC}'/>"
       "<text x='32' y='46' font-size='40' text-anchor='middle' fill='#fff' font-family='Georgia,serif' font-weight='700'>A</text></svg>")
FAV = "data:image/svg+xml," + urllib.parse.quote(svg, safe="/:=' ")

CSS = """
:root{color-scheme:light dark;--bg:#fbfaf7;--card:#ffffff;--soft:#f1efe9;--ink:#1b2433;--mut:#5a6272;--line:#dcd8cd;--acc:#2f5bea;--accink:#ffffff;--dark:#14213d}
@media(prefers-color-scheme:dark){:root{--bg:#10141b;--card:#1a212c;--soft:#161c26;--ink:#f1f3f7;--mut:#b4bccb;--line:#323b4b;--acc:#6f95ff;--accink:#0d1320;--dark:#0b0f16}}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif}
h1,h2,h3{font-family:Fraunces,Georgia,serif;line-height:1.15;margin:0}h1{font-size:clamp(2.1rem,5.2vw,3.6rem);font-weight:700;letter-spacing:-.01em}h2{font-size:clamp(1.7rem,3.4vw,2.4rem);font-weight:700}h3{font-size:1.25rem;font-weight:700}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}a{color:var(--acc)}
.top{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;gap:18px;padding:12px 22px;max-width:1120px;margin:0 auto}.brand{font-family:Fraunces,serif;font-weight:700;font-size:1.45rem;color:var(--ink);text-decoration:none;margin-right:auto}.brand i{font-style:normal;color:var(--acc)}
nav a.l{color:var(--ink);text-decoration:none;font-weight:500;font-size:.95rem;margin:0 8px}nav a.l:hover{color:var(--acc)}
.btn{display:inline-block;background:var(--acc);color:var(--accink);font-weight:600;padding:13px 24px;border-radius:10px;text-decoration:none;border:2px solid var(--acc)}.btn:hover{filter:brightness(1.08)}.btn.ghost{background:transparent;color:var(--ink);border-color:var(--ink)}.btn.sm{padding:9px 16px;font-size:.92rem}
.hero{padding:70px 0 54px}.kicker{display:inline-block;font-weight:600;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-bottom:14px}
.lead{font-size:1.2rem;color:var(--mut);max-width:640px;margin:18px 0 26px}.cta{display:flex;flex-wrap:wrap;gap:12px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px;padding:0;list-style:none}.chips li{background:var(--soft);border:1px solid var(--line);padding:7px 14px;border-radius:99px;font-size:.92rem}
section{padding:58px 0}.alt{background:var(--soft);border-block:1px solid var(--line)}.head{max-width:680px;margin-bottom:30px}.head p{color:var(--mut);margin:10px 0 0}
.demos{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:22px}
.demo{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}.demo img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;object-position:top;display:block;border-bottom:1px solid var(--line)}
.demo .in{padding:16px 18px 18px;display:flex;flex-direction:column;gap:6px;flex:1}.demo small{color:var(--mut)}.demo .row{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:12px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;counter-reset:s;padding:0;list-style:none}.steps li{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;counter-increment:s}.steps li:before{content:counter(s);display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:50%;background:var(--acc);color:var(--accink);font-weight:700;margin-bottom:12px}.steps p{margin:6px 0 0;color:var(--mut)}
.price{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}.pbox{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px}.pbox b.n{display:block;font-family:Fraunces,serif;font-size:2.6rem;line-height:1.1}.pbox p{margin:8px 0 0;color:var(--mut)}
.inc{columns:2 280px;margin:24px 0 0;padding-left:20px}.inc li{margin:6px 0;break-inside:avoid}
.contact{text-align:center}.contact .head{margin-inline:auto}
footer{background:var(--dark);color:#e8ebf2;padding:34px 0;font-size:.92rem}footer a{color:#e8ebf2}footer .wrap{display:flex;flex-wrap:wrap;gap:10px 26px;justify-content:space-between}
@media(max-width:720px){nav .l{display:none}.hero{padding:44px 0 34px}section{padding:42px 0}}
"""

def page(title, desc, body, index=True):
    robots = "" if index else '<meta name="robots" content="noindex">'
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{robots}<link rel="icon" href="{FAV}"><meta name="theme-color" content="{ACC}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">
<style>{faces()}{CSS}</style></head><body>
<header class="top"><div class="bar"><a class="brand" href="/">Arti<i>Lien</i></a><nav><a class="l" href="/#maquettes">Maquettes</a><a class="l" href="/#methode">Comment ça marche</a><a class="l" href="/#tarif">Tarif</a><a class="l" href="/#contact">Contact</a><a class="btn sm" href="/#maquettes">Voir les maquettes</a></nav></div></header>
{body}
<footer><div class="wrap"><div>ArtiLien · Stanislas Roux, entrepreneur individuel · SIREN 133060277</div><div><a href="/cgv.html">Conditions générales de vente</a> · <a href="/mentions-legales.html">Mentions légales</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{TEL_URI}">{TEL}</a></div></div></footer></body></html>"""

def card(slug, label, d):
    return (f'<article class="demo"><a href="/m/{slug}/"><img src="/img/{slug}.jpg" alt="Aperçu de la maquette {E(d["nom"])}" width="900" height="600" loading="lazy"></a>'
            f'<div class="in"><small>{E(label)}</small><h3>{E(d["nom"])}</h3><small>{E(d["metier"].capitalize())} à {E(d["ville"])} · exemple fictif</small>'
            f'<div class="row"><a class="btn sm" href="/m/{slug}/">Voir la maquette</a><a class="btn sm ghost" href="/m/{slug}/commande.html">Commander ce site</a></div></div></article>')

def build():
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True); (OUT / "fonts").mkdir()
    for fam, w, st in FONTS:
        fn = f"{fam}-latin-{w}-{st}.woff2"; shutil.copy(ROOT / "fonts" / fn, OUT / "fonts" / fn)
    cards = ""
    for slug, label in DEMOS:
        d = json.loads((ROOT / "clients" / f"{slug}.json").read_text(encoding="utf-8"))
        cards += card(slug, label, d)
    body = f"""
<section class="hero"><div class="wrap"><span class="kicker">Sites internet pour artisans et commerçants</span>
<h1>Votre site est prêt à visiter,<br>avant même que vous payiez.</h1>
<p class="lead">Nous créons des sites vitrines clairs et soignés pour les commerces et artisans qui n’ont pas encore de site. Vous découvrez votre maquette, vous choisissez vos couleurs et votre logo, puis vous réglez en ligne : votre site est mis en ligne.</p>
<div class="cta"><a class="btn" href="#maquettes">Voir les maquettes</a><a class="btn ghost" href="#contact">Nous contacter</a></div>
<ul class="chips"><li>Maquette gratuite</li><li>Sans engagement</li><li>190 € puis 29 €/mois, 1er mois offert</li></ul></div></section>

<section id="maquettes" class="alt"><div class="wrap"><div class="head"><span class="kicker">Nos maquettes</span><h2>Un exemple par métier</h2><p>Ces sites de démonstration sont fictifs. Ouvrez-en un, parcourez-le, puis commandez le même pour votre commerce : les couleurs, le logo et les textes s’adaptent à vous.</p></div>
<div class="demos">{cards}</div></div></section>

<section id="methode"><div class="wrap"><div class="head"><span class="kicker">Comment ça marche</span><h2>Trois étapes, sur une seule page</h2></div>
<ol class="steps"><li><h3>Vous choisissez</h3><p>Couleurs, polices, logo, ton des textes, sections en plus : des options claires, rien d’obligatoire.</p></li>
<li><h3>Vous validez votre adresse</h3><p>Nous vous proposons des noms de domaine disponibles. Vous en choisissez un.</p></li>
<li><h3>Vous payez en ligne</h3><p>Paiement par carte, sécurisé, sans quitter la page. Facture envoyée par e-mail, mise en ligne ensuite.</p></li></ol></div></section>

<section id="tarif" class="alt"><div class="wrap"><div class="head"><span class="kicker">Tarif</span><h2>Simple et sans surprise</h2></div>
<div class="price"><div class="pbox"><b class="n">190 €</b><strong>une seule fois</strong><p>Création et mise en ligne de votre site.</p></div>
<div class="pbox"><b class="n">29 €/mois</b><strong>à partir du 2<sup>e</sup> mois</strong><p>Le premier mois est offert. Sans engagement : résiliation par simple e-mail.</p></div></div>
<ul class="inc"><li>Accueil, présentation, services, contact avec formulaire</li><li>Mentions légales et politique de confidentialité</li><li>Hébergement, nom de domaine et certificat de sécurité (HTTPS)</li><li>Une modification par mois sur simple e-mail</li><li>Vous restez propriétaire de vos contenus</li></ul>
<p style="margin-top:18px;color:var(--mut);font-size:.92rem">TVA non applicable, art. 293 B du CGI. <a href="/cgv.html">Conditions générales de vente</a>.</p></div></section>

<section id="contact" class="contact"><div class="wrap"><div class="head"><span class="kicker">Contact</span><h2>Une question ?</h2><p>Appelez-nous, écrivez-nous, ou répondez directement au mail qui contenait votre maquette.</p></div>
<div class="cta" style="justify-content:center"><a class="btn" href="tel:{TEL_URI}">Appelez-nous : {TEL}</a><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div></div></section>"""
    (OUT / "index.html").write_text(page("ArtiLien – Sites internet pour artisans et commerçants", "Sites vitrines pour artisans et commerçants : maquette gratuite, choix en ligne, paiement sécurisé. 190 € puis 29 €/mois, sans engagement.", body), encoding="utf-8")
    ml = f"""<section class="hero"><div class="wrap" style="max-width:780px"><h1 style="font-size:2.4rem">Mentions légales</h1>
<h3 style="margin-top:26px">Éditeur du site</h3><p>ArtiLien, exploité par Stanislas Roux, entrepreneur individuel – SIREN 133060277 – SIRET 13306027700018. Directeur de la publication : Stanislas Roux. Contact : <a href="mailto:{EMAIL}">{EMAIL}</a>, <a href="tel:{TEL_URI}">{TEL}</a>. TVA non applicable, art. 293 B du CGI.</p>
<h3 style="margin-top:22px">Hébergeur</h3><p>Hostinger International Ltd, Larnaca, Chypre – hostinger.fr.</p>
<h3 style="margin-top:22px">Données personnelles</h3><p>Les informations saisies dans les formulaires de commande sont utilisées uniquement pour réaliser votre site et vous facturer ; elles ne sont pas cédées. Vous pouvez demander leur accès, rectification ou suppression à {EMAIL}. Le paiement est traité par Stripe : nous n’avons jamais accès à vos données de carte.</p>
<h3 style="margin-top:22px">Maquettes de démonstration</h3><p>Les commerces présentés dans les maquettes de démonstration sont fictifs.</p></div></section>"""
    (OUT / "mentions-legales.html").write_text(page("Mentions légales – ArtiLien", "Mentions légales d’ArtiLien.", ml), encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /m/\nDisallow: /api/\n", encoding="utf-8")
    # captures des démos
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    for slug, _ in DEMOS:
        src = ROOT / "dist" / slug / "index.html"
        png = OUT / "img" / f"{slug}.png"
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,800", f"--screenshot={png}", f"file://{src}"], capture_output=True, timeout=90)
        try:
            from PIL import Image
            im = Image.open(png).convert("RGB").resize((900, 600)); im.save(OUT / "img" / f"{slug}.jpg", quality=82, optimize=True); png.unlink()
        except Exception as e:
            print("capture:", slug, e)
    print("OK", OUT)

if __name__ == "__main__":
    build()
