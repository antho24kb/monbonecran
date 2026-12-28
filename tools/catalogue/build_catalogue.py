"""Construit data/catalogue.json à partir des fiches techniques publiées (étape 2a, 04/12/2026).

    python3 tools/catalogue/build_catalogue.py [--accepter id1,id2]

Une TV est reconnue à sa fiche (tableau technique ou section data-seo="aff") et nommée par le titre h1 « Fiche technique <nom> <année> ».
Jamais nommée ni filtrée d'après ses boutons d'achat, qui changent avec les offres.
Garde-fou : si une TV déjà au catalogue disparaît, change de nom, d'année ou de référence, ou perd des lignes de sa fiche,
le script n'écrit rien et sort en code 2. --accepter ne sert que pour les TV dont le changement est voulu.

Lecture seule du site : aucun fichier HTML n'est modifié. Chaque valeur porte un état :
  - "sourcee"           : lue sans ambiguïté dans la fiche (source = la fiche, date = dernier commit de la fiche)
  - "absente_de_la_fiche" : la ligne existe mais ne cite pas la fonction (ex. pas de Dolby Vision dans la liste HDR)
  - "non_communiquee"   : la fiche ne donne pas l'information
  - "a_verifier"        : texte trouvé mais trop ambigu pour être converti (le texte brut est conservé)
Aucune valeur n'est devinée. Les mesures (tests publiés) et les prix sont des sections vides, remplies plus tard
avec leur source et leur date. Les réglages documentés et le nombre de tailles sont stockés pour information
mais marqués hors note (méthode validée le 04/12/2026).
"""
import glob, html, json, os, re, subprocess, sys
from datetime import date

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(R, "data", "catalogue.json")


class Anomalie(Exception):
    pass


def txt(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).replace("’", "'").strip()


def git_date(rel):
    try:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=R, capture_output=True, text=True).stdout.strip()
        return d or None
    except Exception:
        return None


def val(v, etat, brut=None):
    o = {"v": v, "etat": etat}
    if brut is not None:
        o["brut"] = brut
    return o


NC = lambda: val(None, "non_communiquee")


def famille(t):
    if not t:
        return NC()
    if re.search(r"OLED", t):
        return val("OLED", "sourcee", t)
    if re.search(r"RGB|Micro", t):
        return val("RGB / Micro LED", "sourcee", t)
    if re.search(r"Mini[ -]?LED|ULED|Neo QLED", t, re.I):
        return val("Mini LED", "sourcee", t)
    if re.search(r"QNED", t):
        return val("QNED", "sourcee", t)
    if re.search(r"QLED|Quantum", t, re.I):
        return val("QLED", "sourcee", t)
    if re.search(r"\bD?LED\b|Crystal", t):
        return val("LED", "sourcee", t)
    return val(None, "a_verifier", t)


def hz(t):
    if not t:
        return NC(), NC()
    m = re.search(r"(\d{2,3})\s*Hz nati(?:f|ve)", t) or re.match(r"(\d{2,3})\s*Hz\s*(?:·|\(|;)", t)
    nat = val(int(m.group(1)), "sourcee", t) if m else (val(int(t.split()[0]), "sourcee", t) if re.fullmatch(r"\d{2,3} Hz", t) else val(None, "a_verifier", t))
    vm = re.findall(r"VRR[^·;()]*?(\d{2,3})\s*Hz", t) + re.findall(r"VRR\s+\d{2}\s*à\s*(\d{2,3})", t)
    vrr = val(max(map(int, vm)), "sourcee", t) if vm else NC()
    return nat, vrr


def hdmi(t):
    if not t:
        return NC(), NC()
    tot = None
    m = re.search(r"(\d)\s*(?:entrées|ports|prises)\s*HDMI", t)
    if m:
        tot = int(m.group(1))
    else:
        xs = re.findall(r"(\d)\s*×\s*HDMI", t)
        if xs:
            tot = sum(map(int, xs))
    total = val(tot, "sourcee", t) if tot is not None else val(None, "a_verifier", t)
    multi = re.search(r"\d{2}\s*[″\"]\s*:", t) or re.search(r"sur le \d{2}", t)  # valeurs différentes selon la taille
    m21 = re.search(r"(\d)\s*(?:entrées|ports|prises)\s*HDMI 2\.1", t) or re.search(r"(\d)\s*×\s*HDMI 2\.1", t)
    paire = re.search(r"HDMI (\d) et (\d) en HDMI 2\.1", t)
    if m21 and not multi:
        p21 = val(int(m21.group(1)), "sourcee", t)
    elif paire and not multi:
        p21 = val(2, "sourcee", t)
    elif not re.search(r"2\.1|120 Hz|144 Hz|165 Hz|VRR|ALLM", t) and re.search(r"HDMI (?:2\.0|1\.4)", t):
        p21 = val(0, "sourcee", t)
    else:
        p21 = val(None, "a_verifier", t)
    return total, p21


def hdmi_4k120(t):
    """Entrée HDMI acceptant la 4K à 120 Hz ou plus (ce qui compte pour une console), lue dans HDMI + Fréquence."""
    if not t:
        return NC()
    if re.search(r"Selon la taille", t) and not re.search(r"\d", t):
        return val(None, "a_verifier", t)
    if re.search(r"4K\s*(?:à\s*)?(1[2-9]\d|2\d\d)\s*Hz|(?:^|[^0-9])(?:4K )?HFR|8K 120 Hz|HDMI 2\.1 \(4K 1[2-9]\d", t):
        return val(True, "sourcee", t)
    if re.search(r"VRR[^·;]*?(1[2-9]\d|2\d\d)\s*Hz", t):
        return val(True, "sourcee", t)
    if re.search(r"HDMI 1\.4", t) and not re.search(r"2\.[01]", t):
        return val(False, "sourcee", t)
    if re.search(r"4K 60 Hz", t) and not re.search(r"1[2-9]\d Hz|2\d\d Hz", t):
        return val(False, "sourcee", t)
    return val(None, "a_verifier", t)


def present(rows, keys, pat):
    t = " · ".join(rows.get(k, "") for k in keys).strip(" ·")
    if not t:
        return NC()
    return val(True, "sourcee", t) if re.search(pat, t, re.I) else val(False, "absente_de_la_fiche", t)


def wifi(t):
    if not t:
        return NC()
    for pat, v in [(r"Wi-?Fi 7|802\.11be", "7"), (r"6E", "6E"), (r"Wi-?Fi 6|802\.11ax|/ax", "6"), (r"Wi-?Fi 5|802\.11ac|/ac", "5"), (r"802\.11n|/n\b|b/g/n|Wi-?Fi 4", "4")]:
        if re.search(pat, t):
            return val(v, "sourcee", t)
    return val(None, "a_verifier", t)


OS = [("Google TV", "Google TV"), ("Android", "Android TV"), ("Tizen", "Tizen"), ("webOS", "webOS"), ("VIDAA", "VIDAA"), ("Fire TV", "Fire TV"), ("Titan", "Titan OS"), ("Saphi", "Saphi"), ("TiVo", "TiVo OS")]


def plateforme(t):
    if not t:
        return NC(), NC()
    os_ = next((v for k, v in OS if k.lower() in t.lower()), None)
    m = re.search(r"(\d+)\s*ans", t)
    return (val(os_, "sourcee", t) if os_ else val(None, "a_verifier", t)), (val(int(m.group(1)), "sourcee", t) if m else NC())


def resolution(t):
    if not t:
        return NC()
    for k, v in [("8K", "8K"), ("4K", "4K"), ("3 840", "4K"), ("Full HD", "Full HD"), ("1 920", "Full HD"), ("HD", "HD")]:
        if k in t:
            return val(v, "sourcee", t)
    return val(None, "a_verifier", t)


def tailles(rows, slug):
    t = rows.get("Tailles annoncées") or rows.get("Tailles relevées") or rows.get("Taille relevée") or rows.get("Taille") or ""
    xs = sorted({int(x) for x in re.findall(r"\b(\d{2,3})\b", t) if 24 <= int(x) <= 120})
    sub = sorted(int(os.path.basename(os.path.dirname(p))) for p in glob.glob(os.path.join(R, "fiches", slug, "[0-9]*", "index.html")))
    return {"v": xs or sub, "etat": "sourcee" if (xs or sub) else "non_communiquee", "pages_taille": sub, "hors_note": True}


def build():
    regl = {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(R, "reglages", "*", "index.html"))}
    models = []
    for f in sorted(glob.glob(os.path.join(R, "fiches", "*", "index.html"))):
        with open(f, encoding="utf-8") as fh:
            s = fh.read()
        rel = os.path.relpath(f, R)
        slug = rel.split("/")[1]
        rows = {txt(a): txt(b) for a, b in re.findall(r'<th scope="row">(.*?)</th><td>(.*?)</td>', s)}
        if not rows and 'data-seo="aff"' not in s:
            continue  # hub, ancienne URL ou page sans tableau technique ni section d'achat
        t = re.search(r"<h1[^>]*>(.*?)</h1>", s)
        h1 = txt(t.group(1)) if t else ""
        t = re.fullmatch(r"Fiche technique (.+?)(?:\s+(20\d\d))?", h1)
        if not t:
            raise Anomalie("%s est une fiche mais son titre h1 n'est pas « Fiche technique <nom> <année> » : %r" % (rel, h1))
        name = t.group(1)
        crumb = re.search(r"<nav>.*?</nav>", s)
        brand = txt(re.findall(r"<a [^>]*>(.*?)</a>", crumb.group(0))[1]) if crumb and len(re.findall(r"<a ", crumb.group(0))) > 1 else name.split()[0]
        y = t.group(2)
        nat, vrrmax = hz(rows.get("Fréquence"))
        tot, p21 = hdmi(rows.get("HDMI"))
        os_, maj = plateforme(rows.get("Plateforme"))
        hdmi_t = (rows.get("HDMI", "") + " · " + rows.get("Fréquence", "") + " · " + rows.get("Fonctions", "")).strip(" ·")
        src = {"type": "fiche constructeur", "page": "/fiches/%s/" % slug, "date": git_date(rel)}
        models.append({
            "id": slug,
            "marque": brand,
            "nom": name,
            "modele": name[len(brand):].strip() if name.startswith(brand) else name,
            "annee": int(y) if y else None,
            "source": src,
            "fonctionnalites": {
                "famille": famille(rows.get("Technologie")),
                "resolution": resolution(rows.get("Résolution")),
                "hz_natif": nat,
                "vrr_hz_max": vrrmax,
                "vrr": present({"x": hdmi_t}, ["x"], r"VRR|FreeSync|G-?Sync") if hdmi_t else NC(),
                "allm": present({"x": hdmi_t}, ["x"], r"ALLM") if hdmi_t else NC(),
                "hdmi_total": tot,
                "hdmi_2_1": p21,
                "hdmi_4k_120hz": hdmi_4k120(rows.get("HDMI", "")),
                "dolby_vision": present(rows, ["HDR"], r"Dolby Vision"),
                "hdr10_plus": present(rows, ["HDR"], r"HDR10\+"),
                "dolby_atmos": present(rows, ["Son", "Audio"], r"Atmos"),
                "wifi": wifi(rows.get("Connectivité")),
                "systeme": os_,
                "mises_a_jour_ans": maj,
            },
            "mesures": {},  # tests publiés : {critere: {v, unite, source, url, date}}
            "prix": {},      # {taille: {v, marchand, url, date}} — sert de filtre de budget, jamais de note
            "info_hors_note": {
                "tailles": tailles(rows, slug),
                "reglages_documentes": os.path.isdir(os.path.join(R, "reglages", slug)) and slug in regl,
            },
            "caracteristiques_brutes": rows,
        })
    return {
        "version": 1,
        "genere_le": date.today().isoformat(),
        "methode": "voir tools/catalogue/README.md ; barèmes et poids : data/methode-2026.json (à venir)",
        "etats": ["sourcee", "absente_de_la_fiche", "non_communiquee", "a_verifier"],
        "modeles": models,
    }


def selection():
    """Les fiches de la sélection d'achat : elles doivent toutes rester au catalogue."""
    f = os.path.join(R, "data", "selection-achat.js")
    if not os.path.exists(f):
        return []
    return re.findall(r'^\s*\["([a-z0-9-]+)", \[', open(f, encoding="utf-8").read(), re.M)


def anomalies(avant, apres, acceptes=()):
    new = {m["id"]: m for m in apres}
    out = []
    for a in avant:
        i = a["id"]
        if i in acceptes:
            continue
        b = new.get(i)
        if not b:
            out.append("%s : « %s » disparaîtrait du catalogue" % (i, a["nom"]))
            continue
        for k in ("nom", "marque", "modele", "annee"):
            if a.get(k) != b.get(k):
                out.append("%s : %s changerait de « %s » à « %s »" % (i, k, a.get(k), b.get(k)))
        ra, rb = a.get("caracteristiques_brutes", {}), b["caracteristiques_brutes"]
        for k, v in ra.items():
            if k.startswith("Référence") and rb.get(k) != v:
                out.append("%s : %s changerait de « %s » à « %s »" % (i, k, v, rb.get(k)))
            elif k not in rb:
                out.append("%s : la ligne « %s » ne serait plus lue" % (i, k))
    for i in selection():
        if i not in new and i not in acceptes:
            out.append("%s : TV de la sélection d'achat absente du catalogue" % i)
    vus = {}
    for m in apres:
        k = (m["nom"], m["annee"])
        if k in vus:
            out.append("%s et %s porteraient le même nom « %s »" % (vus[k], m["id"], m["nom"]))
        vus[k] = m["id"]
    return out


def arret(lignes):
    sys.stderr.write("ARRÊT : anomalie dans le catalogue, rien n'a été écrit.\n" + "".join("  - %s\n" % x for x in lignes) +
                     "Veille : ne rien commiter, ne rien publier, prévenir Antho avec ces lignes.\n")
    sys.exit(2)


if __name__ == "__main__":
    args = sys.argv[1:]
    acceptes = set()
    if args:
        if len(args) != 2 or args[0] != "--accepter":
            sys.exit("usage : build_catalogue.py [--accepter id1,id2]")
        acceptes = set(args[1].split(","))
    try:
        cat = build()
    except Anomalie as e:
        arret([str(e)])
    avant = json.load(open(OUT, encoding="utf-8"))["modeles"] if os.path.exists(OUT) else []
    pb = anomalies(avant, cat["modeles"], acceptes)
    if pb:
        arret(pb)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(cat, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(OUT + ".tmp", OUT)
    # rapport de couverture
    from collections import Counter
    keys = list(cat["modeles"][0]["fonctionnalites"].keys())
    print("%d modèles -> %s" % (len(cat["modeles"]), os.path.relpath(OUT, R)))
    print("%-18s %8s %8s %8s %8s" % ("champ", "sourcee", "absente", "non_com", "a_verif"))
    for k in keys:
        c = Counter(m["fonctionnalites"][k]["etat"] for m in cat["modeles"])
        print("%-18s %8d %8d %8d %8d" % (k, c["sourcee"], c["absente_de_la_fiche"], c["non_communiquee"], c["a_verifier"]))
