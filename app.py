# -*- coding: utf-8 -*-
"""
Entrées de la semaine : planning, dosages (1 / 10 / 90 couverts ou autre), courses par rayon.

Application Streamlit pour Hugging Face Spaces. Un seul fichier : recettes, calculs et interface.
Pour changer une recette ou un dosage : modifiez la section 1 (quantités PAR PERSONNE : q, unité g / ml / pc).
Test en local (facultatif) : pip install streamlit  puis  streamlit run app.py

Icône d'écran d'accueil : dessinée par make_icon() (section 2). Pour la changer, modifiez cette fonction.
Sur iPhone : supprimez l'ancien raccourci, ouvrez le lien, attendez que la page soit chargée,
puis Partager > « Sur l'écran d'accueil ».
"""

# =====================================================================
#  1. RECETTES ET CALCULS
# =====================================================================
import math, json

def I(k, name, q, u, fl="", why=""):
    return dict(k=k, name=name, q=q, u=u, o="o" in fl, v="v" in fl, r="r" in fl, why=why)

DAYS = [
 dict(id="lun", ab="Lun", name="Lundi", e="🧀", color="#c4572a",
  dish="Aumônière de Savoie aux fromages de Savoie",
  sections=[("", [
    I("fromage_savoie","Fromage(s) de Savoie",40,"g"),
    I("pdt","Pommes de terre",60,"g"),
    I("brick","Feuille de brick",1,"pc"),
    I("oeuf_jaune","Jaune d’œuf",0.2,"pc"),
    I("roquette","Roquette / mesclun",20,"g"),
    I("tom_sech","Tomates séchées",10,"g"),
    I("huile_olive","Huile d’olive",6,"ml"),
    I("huile_noix","Huile de noix",3,"ml","o")])],
  sugg=[
    I("beurre","Beurre fondu (pour badigeonner les feuilles)",4,"g","","Les recettes d’aumônières et de bricks huilent ou beurrent les feuilles pour qu’elles dorent."),
    I("ciboulette","Ciboulette (ou ficelle alimentaire pour fermer)",1,"g","","Plusieurs aumônières se ferment avec de la ficelle alimentaire ou un brin de ciboulette."),
    I("selpoivre","Sel, poivre, noix de muscade",None,"","","La purée de pommes de terre est assaisonnée dans toutes les recettes consultées.")],
  tips=["Le jaune d’œuf sert à souder et à dorer les aumônières.",
        "Les feuilles de brick sèchent vite : les garder sous un linge humide pendant le montage."]),
 dict(id="mar", ab="Mar", name="Mardi", e="🎃", color="#d98a1f",
  dish="Potage butternut",
  sections=[("", [
    I("butternut","Courge butternut",250,"g"),
    I("oignons","Oignons",40,"g"),
    I("creme_liq","Crème liquide / épaisse",20,"ml"),
    I("cumin","Cumin",0.5,"g"),
    I("bouillon","Bouillon de légumes",200,"ml"),
    I("graines_courge","Graines de courge (à récupérer sur la butternut)",3,"g","r")])],
  sugg=[
    I("huile_olive","Huile d’olive ou beurre (pour suer les oignons)",4,"ml","","Toutes les recettes de veloutés commencent par faire revenir l’oignon dans un corps gras."),
    I("ail","Ail",2,"g","","Présent dans la plupart des recettes de potage de courge consultées."),
    I("selpoivre","Sel, poivre",None,"","","Assaisonnement de base.")],
  tips=["Zéro déchet : rincer, sécher et torréfier les graines de la butternut. En garder pour jeudi.",
        "À grande échelle, les graines récupérées ne suffiront peut-être pas : prévoir un complément du commerce."]),
 dict(id="mer", ab="Mer", name="Mercredi", e="🐟", color="#2f7f9a",
  dish="Tartare de thon & ajo blanco",
  sections=[
   ("Tartare de thon", [
    I("thon","Longe de thon albacore",80,"g"),
    I("coriandre","Coriandre",3,"g"),
    I("citron_jus","Jus de citron",6,"ml"),
    I("sesame","Graines de sésame noir et blanc",3,"g"),
    I("gingembre","Gingembre frais ou en poudre",3,"g"),
    I("huile_citron","Huile d’olive citronnée",6,"ml")]),
   ("Ajo blanco", [
    I("lait_amande","Lait d’amande",100,"ml"),
    I("amande","Amandes effilées",30,"g"),
    I("mie","Mie de pain",25,"g"),
    I("miel","Miel",3,"g"),
    I("ail","Ail blanchi",2,"g"),
    I("xeres","Vinaigre de xérès",5,"ml"),
    I("huile_olive","Huile d’olive",12,"ml")])],
  sugg=[
    I("soja","Sauce soja",5,"ml","","Presque tous les tartares de thon consultés l’associent au citron et à l’huile de sésame."),
    I("echalote","Échalote ou oignon nouveau",6,"g","","Ajouté au tartare dans les recettes de référence."),
    I("selpoivre","Sel / fleur de sel, poivre",None,"","","Pour le tartare comme pour l’ajo blanco (toutes les recettes salent)."),
    I("raisin","Grains de raisin blanc (garniture classique)",10,"g","o","Garniture habituelle de l’ajo blanco dans les recettes consultées.")],
  tips=["Thon qualité sashimi, au frais jusqu’au service ; le tailler au dernier moment.",
        "Ail à blanchir en avance. L’ajo blanco se prépare la veille et se sert très frais.",
        "Dosages de l’ajo blanco calés sur environ la moitié des recettes de référence (servi en sauce, pas en soupe)."]),
 dict(id="jeu", ab="Jeu", name="Jeudi", e="🌰", color="#b5541c",
  dish="Potage potimarron",
  sections=[("", [
    I("potimarron","Potimarron",200,"g"),
    I("curry","Curry",0.6,"g"),
    I("coco","Coco effilée",2,"g","o"),
    I("graines_courge","Graines de courge",3,"g","r"),
    I("creme_18","Crème légère 18 %",25,"ml"),
    I("oignons","Oignons",40,"g"),
    I("bouillon","Bouillon de légumes",200,"ml"),
    I("coriandre","Coriandre",1.5,"g"),
    I("persil","Persil plat",1.5,"g")])],
  sugg=[
    I("huile_olive","Huile d’olive ou beurre (pour suer les oignons)",4,"ml","","Étape de départ de toutes les recettes de potimarron consultées."),
    I("ail","Ail",2,"g","","Présent dans la plupart des recettes de potimarron au curry."),
    I("selpoivre","Sel, poivre",None,"","","Assaisonnement de base.")],
  tips=["Le potimarron se cuit avec sa peau : inutile de l’éplucher, il suffit de retirer les graines.",
        "Les recettes de référence utilisent surtout du lait de coco ; crème légère et coco effilée donnent un résultat voisin.",
        "Coriandre déjà achetée pour mercredi : à réutiliser."]),
 dict(id="ven", ab="Ven", name="Vendredi", e="🍅", color="#b8323a",
  dish="Tartare de tomates, courgettes, crème de feta aux noix",
  sections=[("", [
    I("feta","Feta (bloc)",45,"g"),
    I("creme_ent","Crème entière",20,"ml"),
    I("citron_vert","Jus de citron vert",6,"ml"),
    I("tom_sech","Tomates séchées",10,"g"),
    I("pignons","Pignons de pin à l’huile",5,"g"),
    I("tomates","Tomates",120,"g"),
    I("courgettes","Courgettes",70,"g"),
    I("echalote","Échalotes",10,"g"),
    I("huile_olive","Huile d’olive",10,"ml"),
    I("copeaux","Copeaux de fromage",5,"g","v"),
    I("capres","Câpres",3,"g","v"),
    I("gros_sel","Gros sel (pour dégorger les tomates)",2,"g")])],
  sugg=[
    I("noix","Noix (cerneaux)",8,"g","","Le titre annonce une crème de feta « aux noix », mais aucune noix n’est listée (seulement des pignons)."),
    I("basilic","Basilic ou menthe",2,"g","","Les tartares de tomates et courgettes consultés finissent au basilic ou au pesto."),
    I("selpoivre","Poivre, sel (peu : la feta est salée)",None,"","","Assaisonnement de base.")],
  tips=["Courgettes : les faire revenir brièvement à la poêle, puis les mettre au frais.",
        "Tomates : au frais avec du gros sel pour limiter le jus."]),
 dict(id="sam", ab="Sam", name="Samedi", e="🥧", color="#4c8a4f",
  dish="Tarte poireaux & Beaufort",
  sections=[("", [
    I("poireaux","Poireaux",100,"g"),
    I("beaufort","Beaufort (équivalent)",30,"g"),
    I("fond_tarte","Fond de tarte (1 pour 8 parts)",0.125,"pc"),
    I("oignons","Oignons",20,"g"),
    I("creme_ent","Crème entière",35,"ml"),
    I("selpoivre","Sel, poivre",None,"")])],
  sugg=[
    I("oeuf","Œufs entiers (liant de l’appareil)",0.4,"pc","","Toutes les tartes poireaux ou Beaufort consultées utilisent 2 à 4 œufs ; ils ne sont pas dans votre liste."),
    I("beurre","Beurre (pour faire fondre les poireaux)",5,"g","","Les poireaux sont étuvés avant d’être versés sur le fond de tarte."),
    I("muscade","Noix de muscade",None,"","","Présente dans les recettes de tarte au Beaufort consultées.")],
  tips=["Le Beaufort est déjà salé : saler très peu l’appareil (une recette consultée dit de ne pas saler du tout).",
        "Précuire les poireaux pour qu’ils ne rendent pas d’eau dans la tarte."]),
 dict(id="dim", ab="Dim", name="Dimanche", e="🫘", color="#7b4b94",
  dish="Houmous maison",
  sections=[("", [
    I("pois_chiches","Pois chiches (cuits, égouttés)",60,"g"),
    I("tahini","Tahini",15,"g"),
    I("huile_olive","Huile d’olive (dans le houmous)",5,"ml"),
    I("citron_jus","Jus de citron",8,"ml"),
    I("glace","Glaçons (à incorporer au mixage)",6,"g"),
    I("sumac","Poudre de sumac (au dressage)",0.3,"g"),
    I("coriandre","Coriandre (au dressage)",1.5,"g"),
    I("huile_olive","Huile d’olive (dans la spirale, au dressage)",5,"ml"),
    I("grenade","Graines de grenade (au dressage)",10,"g")])],
  sugg=[
    I("ail","Ail",1.5,"g","","Présent dans toutes les recettes de houmous consultées (1 à 2 gousses pour 400 g de pois chiches)."),
    I("cumin","Cumin moulu",0.4,"g","","Ajouté dans plusieurs recettes de houmous consultées."),
    I("selpoivre","Sel",None,"","","Toutes les recettes salent le houmous."),
    I("eau_glacee","Eau glacée ou aquafaba (pour lisser)",8,"ml","","Les recettes allongent avec de l’eau ou le jus des pois chiches ; les glaçons seuls ne suffisent pas."),
    I("pita","Pain pita ou crackers (pour servir)",20,"g","o","Accompagnement habituel, à voir selon votre service.")],
  tips=["Pois chiches secs : prévoir environ 25 à 30 g par personne, à cuire très tendres.",
        "Repère des recettes : environ 10 g de glace pour 100 g de pois chiches.",
        "Monter d’abord tahini, citron et glace, puis ajouter les pois chiches."]),
]

RAYONS = [("legumes","Fruits, légumes & herbes"),("poisson","Poissonnerie"),
          ("cremerie","Crèmerie, œufs & pâtes"),("epicerie","Épicerie, huiles & graines"),
          ("boulangerie","Boulangerie"),("surplace","À prévoir ou à récupérer")]

def S(name, r, x=None): return dict(n=name, r=r, x=x)
SHOP = {
 "pdt":S("Pommes de terre","legumes"),"roquette":S("Roquette / mesclun","legumes"),
 "butternut":S("Courge butternut","legumes",["approx","butternuts",1200]),
 "potimarron":S("Potimarron","legumes",["approx","potimarrons",1200]),
 "oignons":S("Oignons","legumes",["approx","oignons",150]),
 "echalote":S("Échalotes","legumes"),"ail":S("Ail","legumes"),
 "tomates":S("Tomates","legumes"),
 "courgettes":S("Courgettes","legumes",["approx","courgettes",200]),
 "poireaux":S("Poireaux","legumes",["approx","poireaux",150]),
 "coriandre":S("Coriandre","legumes"),"persil":S("Persil plat","legumes"),
 "gingembre":S("Gingembre frais (ou en poudre)","legumes"),
 "citron_jus":S("Citron jaune (jus)","legumes",["approx","citrons jaunes",40]),
 "citron_vert":S("Citron vert (jus)","legumes",["approx","citrons verts",30]),
 "basilic":S("Basilic ou menthe","legumes"),"ciboulette":S("Ciboulette","legumes"),
 "raisin":S("Raisin blanc","legumes"),
 "grenade":S("Graines de grenade","legumes",["approx","grenades",100]),
 "thon":S("Longe de thon albacore","poisson"),
 "fromage_savoie":S("Fromage(s) de Savoie","cremerie"),"beaufort":S("Beaufort (équivalent)","cremerie"),
 "feta":S("Feta (bloc)","cremerie"),"copeaux":S("Copeaux de fromage","cremerie"),
 "oeuf_jaune":S("Œufs (pour les jaunes)","cremerie"),"oeuf":S("Œufs entiers","cremerie"),
 "creme_liq":S("Crème liquide / épaisse","cremerie"),"creme_18":S("Crème légère 18 %","cremerie"),
 "creme_ent":S("Crème entière","cremerie"),"beurre":S("Beurre","cremerie"),
 "fond_tarte":S("Fond de tarte (1 par tarte de 8 parts)","cremerie"),
 "brick":S("Feuilles de brick","cremerie",["pack","sachets de 10 feuilles",10]),
 "huile_olive":S("Huile d’olive","epicerie"),"huile_citron":S("Huile d’olive citronnée","epicerie"),
 "huile_noix":S("Huile de noix","epicerie"),"tom_sech":S("Tomates séchées","epicerie"),
 "bouillon":S("Bouillon de légumes (ou eau + cubes)","epicerie"),
 "cumin":S("Cumin","epicerie"),"curry":S("Curry","epicerie"),"selpoivre":S("Sel, poivre","epicerie"),
 "muscade":S("Noix de muscade","epicerie"),"gros_sel":S("Gros sel","epicerie"),
 "sesame":S("Graines de sésame noir et blanc","epicerie"),
 "amande":S("Amandes effilées","epicerie"),"lait_amande":S("Lait d’amande","epicerie"),
 "pignons":S("Pignons de pin","epicerie"),"noix":S("Noix (cerneaux)","epicerie"),
 "coco":S("Noix de coco effilée","epicerie"),"miel":S("Miel","epicerie"),
 "xeres":S("Vinaigre de xérès","epicerie"),"soja":S("Sauce soja","epicerie"),
 "capres":S("Câpres","epicerie"),"pois_chiches":S("Pois chiches cuits (ou secs : voir notes)","epicerie"),
 "tahini":S("Tahini","epicerie"),"sumac":S("Sumac en poudre","epicerie"),
 "mie":S("Pain pour la mie","boulangerie"),"pita":S("Pain pita ou crackers","boulangerie"),
 "graines_courge":S("Graines de courge (récupérées sur butternut et potimarron)","surplace"),
 "glace":S("Glaçons","surplace"),"eau_glacee":S("Eau glacée ou aquafaba","surplace"),
}

SOURCES = [
 ("Aumônière", [("Feuille de brick, aumônière (Consoglobe)","https://www.consoglobe.com/recette-feuille-de-brick-cg"),("Tartiflette de poche, pommes de terre et brick (Demotivateur)","https://www.demotivateur.fr/food/tartiflette-de-poche-12450")]),
 ("Potage butternut", [("Soupe de butternut au cumin, 200 g par portion (Croq’Kilos)","https://www.croq-kilos.com/nos-recettes/soupe-de-butternut-au-cumin"),("Soupe chaude au butternut et aux épices (Rituals)","https://www.rituals.com/fr-fr/mag/recipes/soupe-chaude-au-butternut-et-aux-epices-2w8nkhpJY9pOjRcsvSJTSE")]),
 ("Tartare de thon", [("Tartare de thon et ajo blanco (Assiettes gourmandes)","https://www.assiettesgourmandes.fr/wp-content/uploads/2019/08/Tartare-de-thon-et-ajo-blanco.docx"),("Tartare de thon sauce soja (Du bocal à l’assiette)","https://dubocalalassiette.fr/blog/tartare-de-thon-sauce-soja/")]),
 ("Ajo blanco", [("Ajoblanco (Spain.info)","https://www.spain.info/fr/recette/ajoblanco/"),("Ajo blanco (Slate)","https://www.slate.fr/boire-manger/spaghetti-wars/ajo-blanco-soupe-froide-gaspacho-tomates-amandes"),("Ajo blanco, gaspacho à l’ail (Ideoz)","https://voyages.ideoz.fr/gaspacho-ajo-blanco-recette-andalouse-cuisine-espagnole/")]),
 ("Potage potimarron", [("Velouté de potimarron, chantilly de curry (RTBF)","https://www.rtbf.be/article/veloute-de-potimarron-chantilly-de-curry-9750838"),("Soupe de potimarron au lait de coco (TDN)","https://www.letribunaldunet.fr/recettes/soupe-potimarron-lait-coco-25-minutes.html")]),
 ("Tartare tomates, courgettes, feta", [("Tartare de tomate (Demotivateur)","https://www.demotivateur.fr/food/tartare-de-tomate-40150"),("Tartare de tomate et courgette (Truffaut)","https://www.truffaut.com/recette-de-tartare-de-tomate.html")]),
 ("Tarte poireaux & Beaufort", [("Tarte au Beaufort (Qui veut du fromage)","https://www.quiveutdufromage.com/r-tarte-au-beaufort"),("Tarte au Beaufort (Jardiner malin)","https://www.jardiner-malin.fr/recettes/tarte-au-beaufort.html"),("Quiche aux poireaux (Jardiner malin)","https://www.jardiner-malin.fr/recettes/quiche-au-poireau-facile.html")]),
 ("Houmous", [("Comment réaliser facilement du houmous (Middle East Eye)","https://www.middleeasteye.net/fr/en-bref/comment-realiser-facilement-du-houmous"),("Houmous crémeux, le secret des glaçons (TDN)","https://www.letribunaldunet.fr/food/houmous-maison-cremeux-secret-chefs-libanais.html"),("3 recettes de houmous (Rituals)","https://www.rituals.com/fr-ch/mag/recipes/ideal-pour-le-dejeuner-ou-un-en-cas-3-recettes-de-houmous-7adSrQ29FinK0QASJ02In9")]),
]

QUESTIONS = [
 ("Vendredi : noix ou pignons ?","Le titre annonce une crème de feta « aux noix », mais votre liste ne contient que des pignons de pin. Les noix sont proposées en suggestion."),
 ("Samedi : des œufs pour la tarte","Aucune recette de tarte consultée ne se passe d’œufs pour lier l’appareil (2 à 4 par tarte). Ils sont proposés en suggestion."),
 ("Mercredi : sauce soja pour le tartare ?","Votre version (citron, gingembre, huile d’olive citronnée) fonctionne sans soja. Les recettes consultées en ajoutent presque toutes ; à vous de choisir."),
 ("Potages : matière grasse, ail, sel et poivre","Absents des listes de mardi et jeudi, mais présents dans toutes les recettes de veloutés consultées."),
 ("Copeaux de fromage et câpres","Gardés « à valider », comme dans vos notes."),
 ("Ajo blanco","Le vinaigre de xérès et l’huile d’olive ajoutés dans votre dernière version sont pris en compte. Reste le sel."),
]

NOTES90 = [
 "Les quantités sont calculées par personne pour une entrée, puis multipliées : épluchures et graines comprises pour les légumes bruts, sans marge de sécurité.",
 "Épices, sel et acidité ne montent pas toujours en proportion : démarrer vers 80 % de la dose calculée, puis goûter et ajuster.",
 "Dans la page interactive, l’option « marge +10 % » majore toutes les quantités (pertes, dégustation).",
 "À cette échelle, le thon se taille par lots au dernier moment et l’ajo blanco se prépare la veille, très froid.",
]

# ---------- calculs ----------
def r(x): return math.floor(x + 0.5)

def nd(x):
    if abs(x - round(x)) < 1e-9: return str(int(round(x)))
    return ("%.2f" % x).rstrip("0").rstrip(".").replace(".", ",")

def fmt_qty(q, u, n, m=1.0):
    if q is None: return "au goût"
    v = q * n * m
    if u == "pc": return str(int(math.ceil(v - 1e-9)))
    unit = u
    if v < 10: x = r(v * 10) / 10
    elif v < 100: x = r(v)
    elif v < 1000: x = 5 * r(v / 5)
    else: x = v
    if x >= 1000:
        x = r(x / 10) / 100
        unit = "kg" if u == "g" else "L"
    return nd(x) + " " + unit

def shop_lines(kind, n, m=1.0):
    acc, order = {}, []
    for d in DAYS:
        for it in (d["items_flat"] if kind == "main" else d["sugg"]):
            a = acc.get(it["k"])
            if a is None:
                a = acc[it["k"]] = dict(q=0.0, anyq=False, u=it["u"], days=[], o=True, r=True)
                order.append(it["k"])
            if it["q"] is not None:
                a["q"] += it["q"]; a["anyq"] = True
            if d["ab"] not in a["days"]: a["days"].append(d["ab"])
            if not it["o"]: a["o"] = False
            if not it["r"]: a["r"] = False
    out = []
    for rid, rname in RAYONS:
        lines = []
        for k in order:
            s = SHOP[k]
            if s["r"] != rid: continue
            a = acc[k]
            q = a["q"] if a["anyq"] else None
            extra = ""
            if q is not None and s["x"]:
                typ, label, size = s["x"]
                total = q * n * m
                c = int(math.ceil(total / size - 1e-9))
                if typ == "pack": extra = "%d %s" % (c, label)
                elif c >= 2: extra = "≈ %d %s" % (c, label)
            lines.append(dict(k=k, name=s["n"], qty=fmt_qty(q, a["u"], n, m), extra=extra,
                              days=" · ".join(a["days"]), o=a["o"], r=a["r"]))
        if lines: out.append((rid, rname, lines))
    return out

for d in DAYS:
    d["items_flat"] = [it for _, items in d["sections"] for it in items]

def export_json():
    days = []
    for d in DAYS:
        dd = {k: v for k, v in d.items() if k != "items_flat"}
        dd["sections"] = [dict(t=t, items=items) for t, items in d["sections"]]
        dd["items"] = d["items_flat"]
        days.append(dd)
    return dict(days=days, shop=SHOP, rayons=[dict(id=i, name=n) for i, n in RAYONS],
                sources=[dict(t=t, links=[dict(t=a, u=b) for a, b in L]) for t, L in SOURCES],
                questions=[dict(t=a, d=b) for a, b in QUESTIONS], notes=NOTES90)

# =====================================================================
#  2. APPLICATION STREAMLIT
# =====================================================================
import base64, math, struct, zlib
import streamlit as st
import streamlit.components.v1 as components

# ---------- icône d'écran d'accueil (iPhone / Android), dessinée ici, sans fichier ----------
def make_icon(size=180):
    """Icône d'écran d'accueil : assiette, tomate, feuille et couverts sur dégradé terracotta (PNG RGB, sans dépendance)."""
    CREAM, RIM, WELL = (252, 247, 238), (226, 212, 190), (246, 238, 224)
    DARK = (60, 18, 8)
    CUT = [(0.114, 0.285, 0.0085, 0.105, 0.0085), (0.145, 0.285, 0.0085, 0.105, 0.0085), (0.176, 0.285, 0.0085, 0.105, 0.0085),
           (0.145, 0.405, 0.048, 0.04, 0.03), (0.145, 0.62, 0.0165, 0.19, 0.0165),
           (0.855, 0.37, 0.028, 0.19, 0.027), (0.855, 0.67, 0.0165, 0.14, 0.0165)]
    px = 1.0 / size
    def cov(d, soft=1.0): return min(1.0, max(0.0, 0.5 - d / (px * soft)))
    def circle(u, v, cx, cy, r): return math.hypot(u - cx, v - cy) - r
    def rrect(u, v, cx, cy, hw, hh, r):
        qx, qy = abs(u - cx) - (hw - r), abs(v - cy) - (hh - r)
        return math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - r
    def ellipse(u, v, cx, cy, rx, ry, ang):
        c, s = math.cos(ang), math.sin(ang); x, y = u - cx, v - cy
        xr, yr = x * c + y * s, -x * s + y * c
        return (math.hypot(xr / rx, yr / ry) - 1.0) * min(rx, ry)
    def mix(a, b, t): return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))
    rows = bytearray()
    for j in range(size):
        rows.append(0)
        v = (j + 0.5) * px
        for i in range(size):
            u = (i + 0.5) * px
            col = mix((238, 126, 66), (146, 42, 26), min(1.0, max(0.0, (u * 0.45 + v * 0.55) * 1.05)))
            col = mix(col, (255, 255, 255), 0.16 * max(0.0, 1 - math.hypot(u - 0.22, v - 0.12) / 0.62))
            # ombre portée de l'assiette et des couverts
            col = mix(col, (60, 18, 8), 0.30 * cov(circle(u, v + 0.018, 0.5, 0.5, 0.275), 14))
            # assiette
            col = mix(col, CREAM, cov(circle(u, v, 0.5, 0.5, 0.275)))
            col = mix(col, WELL, cov(circle(u, v, 0.5, 0.5, 0.205)))
            col = mix(col, RIM, cov(abs(circle(u, v, 0.5, 0.5, 0.222)) - 0.0045))
            # tomate et feuille
            col = mix(col, (206, 62, 42), cov(circle(u, v, 0.495, 0.515, 0.088)))
            col = mix(col, (236, 120, 96), 0.55 * cov(circle(u, v, 0.466, 0.484, 0.026)))
            col = mix(col, (82, 138, 78), cov(ellipse(u, v, 0.548, 0.428, 0.058, 0.026, -0.62)))
            # couverts : toutes les ombres d'abord, puis les formes
            for (cx, cy, hw, hh, r) in CUT:
                col = mix(col, DARK, 0.30 * cov(rrect(u, v + 0.012, cx, cy, hw, hh, r), 6))
            for (cx, cy, hw, hh, r) in CUT:
                col = mix(col, CREAM, cov(rrect(u, v, cx, cy, hw, hh, r)))
            rows.extend(int(c + 0.5) for c in col)
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))

@st.cache_resource(show_spinner=False)
def home_icon():
    return make_icon(180)

ICON_PNG = home_icon()

try:   # favicon de l'onglet = la même icône
    st.set_page_config(page_title="Entrées de la semaine", page_icon=ICON_PNG,
                       layout="centered", initial_sidebar_state="collapsed")
except Exception:
    st.set_page_config(page_title="Entrées de la semaine", page_icon="🍽️",
                       layout="centered", initial_sidebar_state="collapsed")

def inject_home_screen_icon(title="Entrées"):
    """iOS lit la balise apple-touch-icon de la page quand on appuie sur « Sur l'écran d'accueil ».
    Streamlit n'en met pas (d'où son logo) : on remplace celle de la page et du cadre qui l'entoure."""
    uri = "data:image/png;base64," + base64.b64encode(ICON_PNG).decode("ascii")
    js = """<script>
(function () {
  var uri = __URI__, title = __TITLE__, docs = [];
  try { docs.push(window.parent.document); } catch (e) {}
  try { var t = window.top.document; if (docs.indexOf(t) < 0) docs.push(t); } catch (e) {}
  docs.forEach(function (d) {
    d.querySelectorAll('link[rel~="apple-touch-icon"], link[rel~="apple-touch-icon-precomposed"]').forEach(function (n) { n.remove(); });
    var l = d.createElement('link'); l.rel = 'apple-touch-icon'; l.sizes = '180x180'; l.href = uri; d.head.appendChild(l);
    var m = d.querySelector('meta[name="apple-mobile-web-app-title"]');
    if (!m) { m = d.createElement('meta'); m.name = 'apple-mobile-web-app-title'; d.head.appendChild(m); }
    m.content = title;
  });
})();
</script>""".replace("__URI__", json.dumps(uri)).replace("__TITLE__", json.dumps(title))
    try:
        components.html(js, height=0)
    except Exception:
        components.html(js, height=1)

inject_home_screen_icon()

NS_PRESETS = ["1", "10", "90", "Autre"]

def tag_of(it):
    return "(optionnel)" if it["o"] else "(à valider)" if it["v"] else "(à récupérer)" if it["r"] else ""

def label(name, qty, checked, tag="", extra=""):
    txt = "%s — **%s**" % (name, qty)
    if extra: txt += " (%s)" % extra
    if tag: txt += " *%s*" % tag
    return "~~%s~~" % txt if checked else txt

def rank(p):
    return ("Chef étoilé ⭐" if p >= 100 else "Chef de cuisine" if p >= 75 else
            "Sous-chef" if p >= 50 else "Chef de partie" if p >= 25 else "Commis")

def reset():
    for k in list(st.session_state.keys()):
        if str(k).startswith(("d_", "g_", "s_")): st.session_state[k] = False
    st.session_state["cele"] = {}

# ---------- en-tête et réglages ----------
st.title("🍽️ Entrées de la semaine")
st.caption("Du lundi au dimanche · les quantités se recalculent selon le nombre de couverts")

choice = st.radio("Couverts", NS_PRESETS, index=1, horizontal=True, key="cov")
if choice == "Autre":
    N = int(st.number_input("Nombre de couverts", min_value=1, max_value=999, value=20, step=1, key="cov_n"))
else:
    N = int(choice)
M = 1.1 if st.checkbox("Marge +10 % (pertes, dégustation)", key="marge") else 1.0
if st.checkbox("Mode cuisine (texte plus grand)", key="big"):
    st.markdown("<style>.stCheckbox label p{font-size:1.3rem !important;line-height:1.5 !important}</style>",
                unsafe_allow_html=True)
st.markdown("**Pour %d couvert%s%s**" % (N, "s" if N > 1 else "", " · marge +10 %" if M > 1 else ""))

tab_j, tab_c, tab_v = st.tabs(["Par jour", "Courses", "À vérifier"])

# ---------- onglet : par jour ----------
with tab_j:
    total = sum(len(d["items_flat"]) for d in DAYS)
    done_n = sum(1 for d in DAYS for i in range(len(d["items_flat"]))
                 if st.session_state.get("d_%s_%d" % (d["id"], i), False))
    p = int(round(100.0 * done_n / total)) if total else 0
    st.progress(p / 100.0)
    st.caption("%d / %d ingrédients prêts · %s" % (done_n, total, rank(p)))
    cele = st.session_state.setdefault("cele", {})

    for d in DAYS:
        st.markdown(
            '<div style="border-left:6px solid %s;padding-left:12px;margin-top:22px">'
            '<div style="font-size:.8rem;letter-spacing:.08em;font-weight:700;color:%s">%s</div>'
            '<div style="font-size:1.35rem;font-weight:700">%s %s</div></div>'
            % (d["color"], d["color"], d["name"].upper(), d["e"], d["dish"]), unsafe_allow_html=True)
        idx = 0
        for title, items in d["sections"]:
            if title: st.markdown("**%s**" % title)
            for it in items:
                k = "d_%s_%d" % (d["id"], idx); idx += 1
                st.checkbox(label(it["name"], fmt_qty(it["q"], it["u"], N, M),
                                  st.session_state.get(k, False), tag_of(it)), key=k)
        with st.expander("⚠️ À valider : %d suggestions absentes de vos notes" % len(d["sugg"])):
            for j, it in enumerate(d["sugg"]):
                k = "g_%s_%d" % (d["id"], j)
                st.checkbox(label(it["name"], fmt_qty(it["q"], it["u"], N, M),
                                  st.session_state.get(k, False), tag_of(it)), key=k)
                st.caption(it["why"])
        st.info("\n\n".join("💡 " + t for t in d["tips"]))
        finished = all(st.session_state.get("d_%s_%d" % (d["id"], i), False) for i in range(len(d["items_flat"])))
        if finished:
            st.success("✅ Mise en place complète : %s" % d["name"])
            if not cele.get(d["id"]):
                cele[d["id"]] = True
                st.balloons()
        else:
            cele[d["id"]] = False

# ---------- onglet : courses ----------
def shop_block(kind):
    for rid, rname, lines in shop_lines(kind, N, M):
        st.subheader(rname)
        for l in lines:
            k = "s_%s_%s" % (kind, l["k"])
            tg = "(optionnel)" if l["o"] else "(à récupérer)" if l["r"] else ""
            st.checkbox(label(l["name"], l["qty"], st.session_state.get(k, False), tg, l["extra"]), key=k,
                        help="Utilisé : " + l["days"])

with tab_c:
    main_keys = ["s_main_%s" % l["k"] for _, _, L in shop_lines("main", N, M) for l in L]
    got = sum(1 for k in main_keys if st.session_state.get(k, False))
    st.progress(got / float(len(main_keys)) if main_keys else 0.0)
    st.caption("%d / %d articles pris · total de la semaine, par rayon" % (got, len(main_keys)))
    shop_block("main")
    st.markdown("---")
    st.markdown("### ⚠️ Suggestions à valider")
    st.caption("Absents de vos notes. À ajouter aux courses si vous les retenez.")
    shop_block("sugg")

# ---------- onglet : à vérifier ----------
with tab_v:
    st.markdown("### Questions à trancher")
    for q, dsc in QUESTIONS:
        st.markdown("**%s**  \n%s" % (q, dsc))
    st.markdown("### À savoir pour de gros volumes")
    for t in NOTES90: st.markdown("- " + t)
    st.markdown("### Recettes de référence")
    st.caption("Les dosages par personne sont des estimations calées sur ces recettes (portion d’entrée).")
    for t, L in SOURCES:
        st.markdown("**%s**" % t)
        for a, b in L: st.markdown("- [%s](%s)" % (a, b))
    st.markdown("### Notes du chef")
    st.text_area("Notes du chef", key="notes", label_visibility="collapsed",
                 placeholder="Ajustements du jour, fournisseurs, horaires…")
    st.markdown("### Sur téléphone")
    st.markdown("Ouvrez le lien de l’application, puis : **Android (Chrome)** menu ⋮ > *Ajouter à l’écran d’accueil* ; "
                "**iPhone (Safari)** bouton Partager > *Sur l’écran d’accueil*.")

st.markdown("---")
st.button("Tout décocher", on_click=reset)
