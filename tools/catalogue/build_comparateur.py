"""Données du comparateur (05/12/2026).

Lit data/catalogue.json (lui-même tiré des fiches techniques publiées) et écrit data/comparateur.json,
un fichier compact chargé par le comparateur au moment d'afficher le tableau.

Règles : aucune valeur ajoutée ni devinée. Une ligne absente de la fiche vaut null
(le comparateur affiche alors « Non communiqué »). Seule déduction autorisée : une dalle
de 60 Hz natifs ou moins ne peut pas afficher la 4K à 120 Hz (k120 = "dalle").

Garde-fou : si une TV présente dans data/comparateur.json en disparaissait, le script n'écrit rien et sort en code 2.

Lancer depuis la racine du dépôt, après build_catalogue.py :
    python3 tools/catalogue/build_comparateur.py [--accepter id1,id2]
"""
import json
import os
import re
import sys

CAT = "data/catalogue.json"
OUT = "data/comparateur.json"


def first(raw, *keys):
    for k in keys:
        if raw.get(k):
            return raw[k]
    return None


def flag(f):
    """True / False (absente de la fiche) / None (non communiqué ou à vérifier)."""
    if f["etat"] == "sourcee":
        return bool(f["v"])
    if f["etat"] == "absente_de_la_fiche":
        return False
    return None


def vrr_txt(f, hdmi):
    st = flag(f)
    if st is not True:
        return st
    m = re.search(r"VRR(?: jusqu.à)? (\d+) Hz", hdmi or "")
    return "Oui, jusqu'à " + m.group(1) + " Hz" if m else True


def main():
    cat = json.load(open(CAT, encoding="utf-8"))
    out = {}
    for m in cat["modeles"]:
        raw = m["caracteristiques_brutes"]
        fo = m["fonctionnalites"]
        tech = raw.get("Technologie")
        extra = first(raw, "Rétroéclairage", "Dalle")
        if tech and extra and extra not in tech:
            tech += " · " + extra
        hz = fo["hz_natif"]
        k120 = flag(fo["hdmi_4k_120hz"])
        if k120 is not True and hz["etat"] == "sourcee" and hz["v"] and hz["v"] <= 60:
            k120 = "dalle"
        son = raw.get("Son")
        aud = raw.get("Audio")
        if aud and aud != son:
            son = (son + " · " if son else "") + aud
        tailles = m["info_hors_note"]["tailles"]
        out[m["nom"] + "|" + str(m["annee"])] = {
            "f": m["source"]["page"],
            "d": m["source"]["date"],
            "tech": tech,
            "zones": raw.get("Zones de gradation"),
            "lum": first(raw, "Luminosité HDR", "Luminosité"),
            "hdr": raw.get("HDR"),
            "h10": None if not raw.get("HDR") else ("HDR10" in raw["HDR"]),
            "h10p": flag(fo["hdr10_plus"]),
            "dv": flag(fo["dolby_vision"]),
            "hz": raw.get("Fréquence"),
            "hdmi": raw.get("HDMI"),
            "k120": k120,
            "vrr": vrr_txt(fo["vrr"], raw.get("HDMI")),
            "allm": flag(fo["allm"]),
            "son": son,
            "atmos": flag(fo["dolby_atmos"]),
            "os": raw.get("Plateforme"),
            "ambi": raw.get("Ambilight"),
            "tailles": tailles["v"] if tailles.get("etat") == "sourcee" else None,
        }
    args = sys.argv[1:]
    acceptes = set(args[1].split(",")) if len(args) == 2 and args[0] == "--accepter" else set()
    if args and not acceptes:
        sys.exit("usage : build_comparateur.py [--accepter id1,id2]")
    avant = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    perdus = [k for k, v in avant.items() if k not in out and v["f"].strip("/").split("/")[-1] not in acceptes]
    if perdus:
        sys.stderr.write("ARRÊT : anomalie dans le comparateur, rien n'a été écrit.\n" + "".join("  - « %s » disparaîtrait du comparateur\n" % k.split("|")[0] for k in perdus) +
                         "Veille : ne rien commiter, ne rien publier, prévenir Antho avec ces lignes.\n")
        sys.exit(2)
    with open(OUT + ".tmp", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    os.replace(OUT + ".tmp", OUT)
    print(len(out), "modèles écrits dans", OUT)


if __name__ == "__main__":
    main()
