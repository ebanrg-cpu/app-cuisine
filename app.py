# -*- coding: utf-8 -*-
"""
Entrées de la semaine : planning, dosages (1 / 10 / 90 couverts ou autre), courses par rayon.

Application Streamlit pour Hugging Face Spaces. Un seul fichier : recettes, calculs et interface.
Pour changer une recette ou un dosage : modifiez la section 1 (quantités PAR PERSONNE : q, unité g / ml / pc).
Projets : onglet « Mes projets » (jours, couverts exacts, liste de courses validée). Sauvegarde dans un fichier
JSON côté serveur, un par code personnel (dossier .entrees_data à côté de app.py), plus export / import manuel.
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

def shop_lines(kind, n, m=1.0, days=None):
    acc, order = {}, []
    for d in DAYS:
        if days is not None and d["id"] not in days: continue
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

import os, re, time, uuid, hashlib, tempfile

ss = st.session_state
DAYBY = {d["id"]: d for d in DAYS}
DAY_IDS = [d["id"] for d in DAYS]
ALL_KEYS = ({"main:" + it["k"] for d in DAYS for it in d["items_flat"]} |
            {"sugg:" + it["k"] for d in DAYS for it in d["sugg"]})
NS_PRESETS = ["1", "10", "90", "Autre"]
SCOPE_OPTS = ["Toute la semaine", "Un ou plusieurs jours"]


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


def esc(s):
    return re.sub(r"([\\`*_{}\[\]()#+!~|<>$])", r"\\\1", str(s))


def day_label(i):
    return "%s %s" % (DAYBY[i]["e"], DAYBY[i]["name"])


# =====================================================================
#  3. STOCKAGE (fichier JSON côté serveur, un par code personnel)
# =====================================================================
def _data_dir():
    cands = []
    if os.environ.get("ENTREES_DATA_DIR"):
        cands.append(os.environ["ENTREES_DATA_DIR"])
    else:
        try: cands.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".entrees_data"))
        except NameError: pass
        cands.append(os.path.join(tempfile.gettempdir(), "entrees_data"))
    for c in cands:
        try:
            os.makedirs(c, exist_ok=True)
            if os.access(c, os.W_OK): return c
        except OSError:
            continue
    return None


def _norm_code(c):
    return re.sub(r"\s+", "-", str(c or "").strip().lower())[:40]


def _path(code):
    d = _data_dir()
    if not d or not code: return None
    return os.path.join(d, hashlib.sha1(code.encode("utf-8")).hexdigest()[:20] + ".json")


def _clean_project(p):
    """Nettoie un projet venu du disque ou d'un import (jamais de confiance aveugle)."""
    if not isinstance(p, dict): return None
    try: cov = int(p.get("covers", 10))
    except (TypeError, ValueError): cov = 10
    cov = max(1, min(999, cov))
    raw_days = p.get("days") if isinstance(p.get("days"), list) else []
    days = [i for i in DAY_IDS if i in raw_days]
    scope = "jours" if p.get("scope") == "jours" and days else "semaine"
    if scope == "semaine": days = []

    def keys(v):
        return {k: True for k, x in v.items() if x is True and k in ALL_KEYS} if isinstance(v, dict) else {}

    def num(v, dflt):
        return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else dflt

    pid = str(p.get("id", ""))
    if not re.fullmatch(r"[a-z0-9]{4,16}", pid): pid = uuid.uuid4().hex[:10]
    now = time.time()
    return dict(
        id=pid, name=(str(p.get("name", "")).strip()[:60] or "Projet"),
        ts=num(p.get("ts"), now), created=num(p.get("created"), now),
        scope=scope, days=days, covers=cov, marge=p.get("marge") is True,
        status="validee" if p.get("status") == "validee" else "brouillon",
        selected=keys(p.get("selected")), bought=keys(p.get("bought")),
        rev=0, celebrated=p.get("celebrated") is True,
        validated_at=num(p.get("validated_at"), None) if p.get("validated_at") else None)


def _clean_all(data):
    raw = data.get("projects") if isinstance(data, dict) else None
    if isinstance(raw, dict): raw = list(raw.values())
    out = {}
    for x in (raw if isinstance(raw, list) else [])[:200]:
        p = _clean_project(x)
        if p: out[p["id"]] = p
    return out


def save():
    code = ss.get("code")
    if not code: return
    path = _path(code)
    if not path:
        ss["save_error"] = "Aucun dossier de sauvegarde accessible sur le serveur."
        return
    try:
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dict(version=1, projects=list(ss["projects"].values())), f, ensure_ascii=False)
        os.replace(tmp, path)
        ss["save_error"] = ""
    except (OSError, TypeError, ValueError) as e:
        ss["save_error"] = "Sauvegarde impossible : %s" % e


def _load(code):
    path = _path(code)
    if not path or not os.path.exists(path): return None
    try:
        with open(path, encoding="utf-8") as f:
            return _clean_all(json.load(f))
    except (OSError, ValueError):
        ss["load_error"] = "Le fichier de sauvegarde de ce code était illisible. Il a été mis de côté, un nouvel espace démarre."
        try: os.replace(path, path + ".corrompu")
        except OSError: pass
        return None


def _set_qp(code):
    try:
        if code: st.query_params["espace"] = code
        elif "espace" in st.query_params: del st.query_params["espace"]
    except Exception:
        pass


def use_code(code, from_url=False):
    loaded = _load(code)
    cur = ss["projects"]
    if loaded is not None:
        merged = dict(loaded)
        for pid, p in cur.items():
            merged.setdefault(pid, p)
        ss["projects"] = merged
        n = len(loaded)
        ss["notice"] = ("success", "Espace « %s » ouvert : %d projet%s retrouvé%s." % (code, n, "s" if n > 1 else "", "s" if n > 1 else ""))
    else:
        ss["notice"] = ("success", "Espace « %s » créé. Vos projets y seront enregistrés." % code)
    ss["code"] = code
    if not from_url: _set_qp(code)
    save()


if "init" not in ss:
    ss["init"] = True
    ss["projects"] = {}
    ss["current"] = None
    ss["code"] = ""
    ss["save_error"] = ""
    ss["load_error"] = ""
    ss["confirm_del"] = None
    ss["up_rev"] = 0
    try: c0 = _norm_code(st.query_params.get("espace", ""))
    except Exception: c0 = ""
    if len(c0) >= 3: use_code(c0, from_url=True)


# =====================================================================
#  4. LOGIQUE DES PROJETS
# =====================================================================
def mult(p): return 1.1 if p["marge"] else 1.0


def days_arg(p): return p["days"] if p["scope"] == "jours" else None


def summary(p):
    sc = "Toute la semaine" if p["scope"] == "semaine" else " · ".join(DAYBY[i]["ab"] for i in p["days"]) or "aucun jour"
    return "%d couvert%s · %s%s" % (p["covers"], "s" if p["covers"] > 1 else "", sc, " · marge +10 %" if p["marge"] else "")


def selected_lines(p):
    got = {}
    for kind in ("main", "sugg"):
        for rid, rname, lines in shop_lines(kind, p["covers"], mult(p), days_arg(p)):
            for l in lines:
                ck = kind + ":" + l["k"]
                if ck in p["selected"]:
                    got.setdefault(rid, []).append(dict(l, ck=ck, kind=kind))
    return [(rname, got[rid]) for rid, rname in RAYONS if rid in got]


def n_lines(sel): return sum(len(ls) for _, ls in sel)


def fmt_line(l):
    return "%s — %s%s%s" % (l["name"], l["qty"], " (%s)" % l["extra"] if l["extra"] else "",
                            "  [suggestion]" if l["kind"] == "sugg" else "")


def export_text(p):
    out = ["ENTRÉES — %s" % p["name"], summary(p)]
    if p.get("validated_at"):
        out.append("Liste validée le " + time.strftime("%d/%m/%Y", time.localtime(p["validated_at"])))
    for rname, ls in selected_lines(p):
        out += ["", "== %s ==" % rname.upper()]
        for l in ls:
            out.append("[%s] %s" % ("x" if l["ck"] in p["bought"] else " ", fmt_line(l)))
    return "\n".join(out) + "\n"


def proj(pid): return ss["projects"].get(pid)


def touch(p):
    p["ts"] = time.time()
    save()


# ---------- callbacks ----------
def cb_code():
    c = _norm_code(ss.get("code_in", ""))
    if len(c) < 3:
        ss["notice"] = ("warning", "Choisissez un code d’au moins 3 caractères.")
        return
    use_code(c)


def cb_leave():
    ss["code"] = ""
    _set_qp("")
    ss["notice"] = ("info", "Espace fermé. Les projets restent affichés mais ne sont plus enregistrés.")


def cb_new():
    name = (ss.get("n_name") or "").strip()[:60] or "Projet %d" % (len(ss["projects"]) + 1)
    jours = ss.get("n_scope") == SCOPE_OPTS[1]
    days = [i for i in DAY_IDS if i in (ss.get("n_days") or [])]
    if jours and not days:
        ss["notice"] = ("warning", "Choisissez au moins un jour.")
        return
    cov = int(ss.get("n_covn", 10)) if ss.get("n_cov") == "Autre" else int(ss.get("n_cov", "10"))
    now = time.time()
    p = dict(id=uuid.uuid4().hex[:10], name=name, ts=now, created=now,
             scope="jours" if jours else "semaine", days=days if jours else [],
             covers=max(1, min(999, cov)), marge=bool(ss.get("n_marge")), status="brouillon",
             selected={}, bought={}, rev=0, celebrated=False, validated_at=None)
    ss["projects"][p["id"]] = p
    ss["current"] = p["id"]
    ss["n_name"] = ""
    save()


def cb_open(pid): ss["current"] = pid; ss["confirm_del"] = None


def cb_back(): ss["current"] = None


def cb_dup(pid):
    p = proj(pid)
    if not p: return
    q = dict(p, id=uuid.uuid4().hex[:10], name=(p["name"] + " (copie)")[:60], status="brouillon",
             selected=dict(p["selected"]), bought={}, days=list(p["days"]), rev=0, celebrated=False,
             validated_at=None, created=time.time())
    ss["projects"][q["id"]] = q
    touch(q)


def cb_ask_del(pid): ss["confirm_del"] = pid


def cb_cancel_del(): ss["confirm_del"] = None


def cb_del(pid):
    ss["projects"].pop(pid, None)
    if ss.get("current") == pid: ss["current"] = None
    ss["confirm_del"] = None
    save()


def cb_name(pid, wk):
    p = proj(pid)
    if p: p["name"] = (ss[wk] or "").strip()[:60] or "Projet"; touch(p)


def cb_scope(pid, wk):
    p = proj(pid)
    if p: p["scope"] = "jours" if ss[wk] == SCOPE_OPTS[1] else "semaine"; touch(p)


def cb_days(pid, wk):
    p = proj(pid)
    if p: p["days"] = [i for i in DAY_IDS if i in ss[wk]]; touch(p)


def cb_cov(pid, rk):
    p = proj(pid)
    if p and ss[rk] != "Autre": p["covers"] = int(ss[rk]); touch(p)


def cb_covn(pid, nk):
    p = proj(pid)
    if p: p["covers"] = max(1, min(999, int(ss[nk]))); touch(p)


def cb_marge(pid, wk):
    p = proj(pid)
    if p: p["marge"] = bool(ss[wk]); touch(p)


def cb_sel(pid, ck, wk):
    p = proj(pid)
    if not p: return
    if ss[wk]: p["selected"][ck] = True
    else: p["selected"].pop(ck, None)
    touch(p)


def cb_all(pid, on):
    p = proj(pid)
    if not p: return
    if on:
        for rid, rname, lines in shop_lines("main", p["covers"], mult(p), days_arg(p)):
            for l in lines: p["selected"]["main:" + l["k"]] = True
    else:
        p["selected"] = {}
    p["rev"] += 1
    touch(p)


def cb_validate(pid):
    p = proj(pid)
    if not p: return
    sel = selected_lines(p)
    if not n_lines(sel):
        ss["notice"] = ("warning", "Sélectionnez au moins un article.")
        return
    p["selected"] = {l["ck"]: True for _, ls in sel for l in ls}
    p.update(status="validee", bought={}, celebrated=False, validated_at=time.time())
    p["rev"] += 1
    touch(p)


def cb_reopen(pid):
    p = proj(pid)
    if p: p.update(status="brouillon", bought={}, celebrated=False); p["rev"] += 1; touch(p)


def cb_bought(pid, ck, wk):
    p = proj(pid)
    if not p: return
    if ss[wk]: p["bought"][ck] = True
    else: p["bought"].pop(ck, None)
    touch(p)


def cb_unbuy(pid):
    p = proj(pid)
    if p: p["bought"] = {}; p["celebrated"] = False; p["rev"] += 1; touch(p)


def cb_import():
    f = ss.get("up_%d" % ss["up_rev"])
    ss["up_rev"] += 1
    if f is None: return
    try:
        incoming = _clean_all(json.loads(f.getvalue().decode("utf-8")))
    except Exception:
        ss["notice"] = ("warning", "Fichier illisible : ce n’est pas une sauvegarde de l’application.")
        return
    for p in incoming.values():
        if p["id"] in ss["projects"]: p["id"] = uuid.uuid4().hex[:10]
        ss["projects"][p["id"]] = p
    save()
    n = len(incoming)
    ss["notice"] = ("success", "%d projet%s importé%s." % (n, "s" if n > 1 else "", "s" if n > 1 else ""))


def reset():
    for k in list(ss.keys()):
        if str(k).startswith(("d_", "g_")): ss[k] = False
    ss["cele"] = {}


# =====================================================================
#  5. INTERFACE
# =====================================================================
st.title("🍽️ Entrées de la semaine")
st.caption("Créez un projet, choisissez les jours et les couverts, composez votre liste de courses et validez-la.")

if st.checkbox("Mode cuisine (texte plus grand)", key="big"):
    st.markdown("<style>.stCheckbox label p{font-size:1.3rem !important;line-height:1.5 !important}</style>",
                unsafe_allow_html=True)

note = ss.pop("notice", None)
if note: getattr(st, note[0], st.info)(note[1])
for _e in (ss.get("load_error"), ss.get("save_error")):
    if _e: st.warning(_e)

with st.expander("☁️ Mon espace : %s" % (("code « %s »" % ss["code"]) if ss["code"] else "non connecté"),
                 expanded=not ss["code"] and not ss["projects"]):
    if ss["code"]:
        st.success("Connecté avec le code « %s ». Vos projets sont enregistrés à chaque modification." % ss["code"])
        st.caption("Astuce iPhone : ouvrez l’application avec ce lien `?espace=%s` ajouté à l’adresse, "
                   "puis « Sur l’écran d’accueil ». Pour changer d’appareil, entrez le même code." % ss["code"])
        st.button("Fermer mon espace", on_click=cb_leave, key="leave")
    else:
        st.write("Entrez un code personnel (par exemple le nom de votre cuisine) pour retrouver vos projets "
                 "à chaque visite. Sans code, ils disparaissent quand vous fermez la page.")
        st.text_input("Code personnel", key="code_in", placeholder="ex. cuisine-marie-2026")
        st.button("Ouvrir mon espace", on_click=cb_code, key="open_code")
    st.caption("⚠️ Ce code n’est pas un mot de passe : toute personne qui le connaît peut voir vos projets. "
               "Évitez les codes faciles à deviner.")
    st.markdown("**Sauvegarde de secours**")
    st.caption("L’hébergement gratuit peut effacer les fichiers lors d’un redémarrage. Gardez une copie.")
    st.download_button("⬇️ Télécharger tous mes projets (.json)",
                       data=json.dumps(dict(version=1, projects=list(ss["projects"].values())), ensure_ascii=False),
                       file_name="entrees-projets.json", mime="application/json",
                       disabled=not ss["projects"], key="dl_all")
    st.file_uploader("Importer une sauvegarde", type=["json"], key="up_%d" % ss["up_rev"], on_change=cb_import)

tab_p, tab_r, tab_v = st.tabs(["📋 Mes projets", "👨‍🍳 Recettes", "À vérifier"])


# ---------- onglet : projets ----------
def form_new():
    st.text_input("Nom du projet", key="n_name", placeholder="ex. Banquet samedi, Service de midi…")
    st.radio("Pour quels jours ?", SCOPE_OPTS, key="n_scope", horizontal=True)
    if ss.get("n_scope") == SCOPE_OPTS[1]:
        st.multiselect("Jour(s)", DAY_IDS, key="n_days", format_func=day_label,
                       placeholder="Choisissez un ou plusieurs jours")
    st.radio("Couverts", NS_PRESETS, index=1, horizontal=True, key="n_cov")
    if ss.get("n_cov") == "Autre":
        st.number_input("Nombre exact de couverts", min_value=1, max_value=999, value=20, step=1, key="n_covn")
    st.checkbox("Marge +10 % (pertes, dégustation)", key="n_marge")
    st.button("➕ Créer le projet", type="primary", on_click=cb_new, key="mk")


def view_list():
    projs = sorted(ss["projects"].values(), key=lambda p: -p["ts"])
    with st.expander("➕ Nouveau projet", expanded=not projs):
        form_new()
    if not projs:
        st.info("Aucun projet pour l’instant. Créez-en un ci-dessus.")
    for p in projs:
        pid = p["id"]
        with st.container(border=True):
            sel = selected_lines(p)
            total = n_lines(sel)
            if p["status"] == "validee":
                got = sum(1 for _, ls in sel for l in ls if l["ck"] in p["bought"])
                state = "✅ Validée · %d / %d achetés" % (got, total)
            else:
                state = "📝 Brouillon · %d article%s choisi%s" % (total, "s" if total > 1 else "", "s" if total > 1 else "")
            st.markdown("**%s**  \n%s  \n%s" % (esc(p["name"]), summary(p), state))
            if ss.get("confirm_del") == pid:
                st.warning("Supprimer « %s » ? Cette action est définitive." % p["name"])
                c1, c2 = st.columns(2)
                c1.button("Oui, supprimer", key="yes_%s" % pid, on_click=cb_del, args=(pid,))
                c2.button("Annuler", key="no_%s" % pid, on_click=cb_cancel_del)
            else:
                c1, c2, c3 = st.columns(3)
                c1.button("Ouvrir", key="op_%s" % pid, on_click=cb_open, args=(pid,), type="primary")
                c2.button("Dupliquer", key="dup_%s" % pid, on_click=cb_dup, args=(pid,))
                c3.button("Supprimer", key="del_%s" % pid, on_click=cb_ask_del, args=(pid,))


def params(p):
    pid = p["id"]
    with st.expander("⚙️ Paramètres du projet"):
        k = "pr_name_%s" % pid
        st.text_input("Nom", value=p["name"], key=k, on_change=cb_name, args=(pid, k))
        k = "pr_scope_%s" % pid
        st.radio("Jours", SCOPE_OPTS, index=0 if p["scope"] == "semaine" else 1, key=k,
                 horizontal=True, on_change=cb_scope, args=(pid, k))
        if p["scope"] == "jours":
            k = "pr_days_%s" % pid
            st.multiselect("Jour(s)", DAY_IDS, default=p["days"], key=k, format_func=day_label,
                           on_change=cb_days, args=(pid, k))
        rk = "pr_cov_%s" % pid
        cur = str(p["covers"]) if str(p["covers"]) in NS_PRESETS[:3] else "Autre"
        st.radio("Couverts", NS_PRESETS, index=NS_PRESETS.index(cur), horizontal=True, key=rk,
                 on_change=cb_cov, args=(pid, rk))
        if ss.get(rk, cur) == "Autre":
            nk = "pr_covn_%s" % pid
            st.number_input("Nombre exact de couverts", min_value=1, max_value=999, value=p["covers"],
                            step=1, key=nk, on_change=cb_covn, args=(pid, nk))
        k = "pr_marge_%s" % pid
        st.checkbox("Marge +10 % (pertes, dégustation)", value=p["marge"], key=k, on_change=cb_marge, args=(pid, k))


def view_draft(p):
    pid = p["id"]
    st.markdown("### 📝 %s" % esc(p["name"]))
    st.caption(summary(p))
    params(p)
    if p["scope"] == "jours" and not p["days"]:
        st.warning("Choisissez au moins un jour dans les paramètres pour voir les courses.")
        return
    sel = selected_lines(p)
    total = n_lines(sel)
    st.markdown("**Cochez ce qui va dans votre liste** · %d article%s choisi%s" % (total, "s" if total > 1 else "", "s" if total > 1 else ""))
    c1, c2 = st.columns(2)
    c1.button("☑️ Tout sélectionner", key="all_%s" % pid, on_click=cb_all, args=(pid, True))
    c2.button("⬜ Tout désélectionner", key="none_%s" % pid, on_click=cb_all, args=(pid, False))
    rev = p["rev"]
    for rid, rname, lines in shop_lines("main", p["covers"], mult(p), days_arg(p)):
        st.subheader(rname)
        for l in lines:
            ck = "main:" + l["k"]
            wk = "p_sel_%s_%d_%s" % (pid, rev, ck)
            tg = "(optionnel)" if l["o"] else "(à récupérer)" if l["r"] else ""
            st.checkbox(label(l["name"], l["qty"], False, tg, l["extra"]), value=ck in p["selected"], key=wk,
                        on_change=cb_sel, args=(pid, ck, wk), help="Utilisé : " + l["days"])
    sugg = shop_lines("sugg", p["covers"], mult(p), days_arg(p))
    with st.expander("⚠️ Suggestions absentes de vos notes (%d)" % sum(len(L) for _, _, L in sugg)):
        st.caption("À ajouter à votre liste si vous les retenez.")
        for rid, rname, lines in sugg:
            st.markdown("**%s**" % rname)
            for l in lines:
                ck = "sugg:" + l["k"]
                wk = "p_sel_%s_%d_%s" % (pid, rev, ck)
                st.checkbox(label(l["name"], l["qty"], False, "(suggestion)", l["extra"]), value=ck in p["selected"],
                            key=wk, on_change=cb_sel, args=(pid, ck, wk), help="Utilisé : " + l["days"])
    st.markdown("---")
    st.markdown("#### 🧾 Ma liste · %d article%s" % (total, "s" if total > 1 else ""))
    if not total:
        st.caption("Rien de coché pour l’instant.")
    for rname, ls in sel:
        st.markdown("**%s**" % rname)
        for l in ls: st.markdown("- " + esc(l["name"]) + " — **" + l["qty"] + "**" + (" (%s)" % l["extra"] if l["extra"] else "")
                                 + (" *(suggestion)*" if l["kind"] == "sugg" else ""))
    st.button("✅ Valider la liste (%d)" % total, type="primary", disabled=total == 0, key="val_%s" % pid,
              on_click=cb_validate, args=(pid,))


def view_valid(p):
    pid = p["id"]
    st.markdown("### ✅ %s" % esc(p["name"]))
    st.caption(summary(p))
    sel = selected_lines(p)
    keys = [l["ck"] for _, ls in sel for l in ls]
    done = sum(1 for k in keys if k in p["bought"])
    st.progress(done / float(len(keys)) if keys else 0.0)
    st.caption("%d / %d articles pris" % (done, len(keys)))
    rev = p["rev"]
    for rname, ls in sel:
        st.subheader(rname)
        for l in ls:
            wk = "p_buy_%s_%d_%s" % (pid, rev, l["ck"])
            tg = "(suggestion)" if l["kind"] == "sugg" else "(optionnel)" if l["o"] else "(à récupérer)" if l["r"] else ""
            st.checkbox(label(l["name"], l["qty"], l["ck"] in p["bought"], tg, l["extra"]),
                        value=l["ck"] in p["bought"], key=wk, on_change=cb_bought, args=(pid, l["ck"], wk),
                        help="Utilisé : " + l["days"])
    if keys and done == len(keys):
        if not p["celebrated"]:
            p["celebrated"] = True
            save()
            st.balloons()
        st.success("🛒 Courses terminées !")
    elif p["celebrated"]:
        p["celebrated"] = False
    st.download_button("⬇️ Télécharger la liste (.txt)", data=export_text(p),
                       file_name=re.sub(r"[^a-z0-9]+", "-", p["name"].lower()).strip("-") + ".txt",
                       mime="text/plain", key="dltxt_%s" % pid)
    c1, c2 = st.columns(2)
    c1.button("↩️ Rouvrir pour modifier", key="reo_%s" % pid, on_click=cb_reopen, args=(pid,))
    c2.button("Tout décocher", key="unb_%s" % pid, on_click=cb_unbuy, args=(pid,))


with tab_p:
    cur = proj(ss.get("current"))
    if cur is None:
        ss["current"] = None
        view_list()
    else:
        st.button("← Mes projets", on_click=cb_back, key="back")
        (view_valid if cur["status"] == "validee" else view_draft)(cur)


# ---------- onglet : recettes (mise en place par jour) ----------
with tab_r:
    choice = st.radio("Couverts", NS_PRESETS, index=1, horizontal=True, key="rc_cov")
    if choice == "Autre":
        N = int(st.number_input("Nombre de couverts", min_value=1, max_value=999, value=20, step=1, key="rc_covn"))
    else:
        N = int(choice)
    M = 1.1 if st.checkbox("Marge +10 % (pertes, dégustation)", key="rc_marge") else 1.0
    st.markdown("**Pour %d couvert%s%s**" % (N, "s" if N > 1 else "", " · marge +10 %" if M > 1 else ""))

    total = sum(len(d["items_flat"]) for d in DAYS)
    done_n = sum(1 for d in DAYS for i in range(len(d["items_flat"]))
                 if ss.get("d_%s_%d" % (d["id"], i), False))
    p = int(round(100.0 * done_n / total)) if total else 0
    st.progress(p / 100.0)
    st.caption("%d / %d ingrédients prêts · %s" % (done_n, total, rank(p)))
    cele = ss.setdefault("cele", {})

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
                                  ss.get(k, False), tag_of(it)), key=k)
        with st.expander("⚠️ À valider : %d suggestions absentes de vos notes" % len(d["sugg"])):
            for j, it in enumerate(d["sugg"]):
                k = "g_%s_%d" % (d["id"], j)
                st.checkbox(label(it["name"], fmt_qty(it["q"], it["u"], N, M),
                                  ss.get(k, False), tag_of(it)), key=k)
                st.caption(it["why"])
        st.info("\n\n".join("💡 " + t for t in d["tips"]))
        finished = all(ss.get("d_%s_%d" % (d["id"], i), False) for i in range(len(d["items_flat"])))
        if finished:
            st.success("✅ Mise en place complète : %s" % d["name"])
            if not cele.get(d["id"]):
                cele[d["id"]] = True
                st.balloons()
        else:
            cele[d["id"]] = False
    st.markdown("---")
    st.button("Tout décocher", on_click=reset, key="rc_reset")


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
