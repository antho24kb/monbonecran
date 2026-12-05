"""Données du comparateur (05/12/2026).

Lit data/catalogue.json (lui-même tiré des fiches techniques publiées) et écrit data/comparateur.json,
un fichier compact chargé par le comparateur au moment d'afficher le tableau.

Règles : aucune valeur ajoutée ni devinée. Une ligne absente de la fiche vaut null
(le comparateur affiche alors « Non communiqué »). Seule déduction autorisée : une dalle
de 60 Hz natifs ou moins ne peut pas afficher la 4K à 120 Hz (k120 = "dalle").

Lancer depuis la racine du dépôt, après build_catalogue.py :
    python3 tools/catalogue/build_comparateur.py
"""
import json
import re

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
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    print(len(out), "modèles écrits dans", OUT)


if __name__ == "__main__":
    main()
