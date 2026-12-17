"""Non-régression de build_catalogue.py et build_comparateur.py. Ne modifie jamais le dépôt : tout se passe dans un dossier temporaire.

    python3 -B tools/catalogue/test_catalogue.py
"""
import json, os, shutil, subprocess, sys, tempfile, unittest

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", ".."))
ACHAT_AVEC_TAILLE = '<section class="card achat" data-seo="aff"><a data-shop="joybuy" data-l="Essai X1 55 pouces" href="#">Voir</a></section>'
ACHAT_SANS_OFFRE = '<section class="card achat" data-seo="aff"><p>Aucune offre vérifiée.</p></section>'


def fiche(nom="Essai X1", achat="", lignes=(("Référence", "X1-55"), ("HDMI", "4 entrées HDMI"))):
    rows = "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % x for x in lignes)
    return "<h1>Fiche technique %s 2026</h1>%s<table>%s</table>" % (nom, achat, rows)


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d)
        os.makedirs(self.d + "/tools/catalogue")
        os.makedirs(self.d + "/data")
        for n in ("build_catalogue.py", "build_comparateur.py"):
            shutil.copy(os.path.join(ICI, n), self.d + "/tools/catalogue/" + n)
        self.page("essai-x1", fiche())
        self.page("essai-x2", fiche("Essai X2"))
        self.ok(self.cat())
        self.ok(self.comp())

    def page(self, slug, contenu):
        os.makedirs(self.d + "/fiches/" + slug, exist_ok=True)
        with open(self.d + "/fiches/%s/index.html" % slug, "w", encoding="utf-8") as f:
            f.write(contenu)

    def lancer(self, nom, *a):
        return subprocess.run([sys.executable, "-B", "tools/catalogue/" + nom] + list(a), cwd=self.d, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)

    def cat(self, *a): return self.lancer("build_catalogue.py", *a)
    def comp(self, *a): return self.lancer("build_comparateur.py", *a)
    def ok(self, r): self.assertEqual(r.returncode, 0, r.stderr)

    def lire(self, nom):
        with open(self.d + "/data/" + nom, encoding="utf-8") as f:
            return f.read()

    def noms(self):
        return {m["id"]: m["nom"] for m in json.loads(self.lire("catalogue.json"))["modeles"]}

    def refuse(self, message):
        avant = self.lire("catalogue.json")
        r = self.cat()
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn(message, r.stderr)
        self.assertEqual(self.lire("catalogue.json"), avant, "le catalogue a été modifié malgré l'arrêt")


class Lecture(Base):
    def test_fiche_sans_bouton_achat_reste(self):
        self.page("essai-x1", fiche(achat=ACHAT_SANS_OFFRE))
        self.ok(self.cat())
        self.assertEqual(self.noms()["essai-x1"], "Essai X1")

    def test_le_nom_ne_vient_pas_du_bouton_achat(self):
        self.page("essai-x1", fiche(achat=ACHAT_AVEC_TAILLE))
        self.ok(self.cat())
        self.assertEqual(self.noms()["essai-x1"], "Essai X1")

    def test_page_sans_tableau_ignoree(self):
        self.page("hub", "<h1>Fiche technique Sans Tableau 2026</h1>")
        self.ok(self.cat())
        self.assertNotIn("hub", self.noms())

    def test_fiche_sans_tableau_avec_section_achat_reste(self):
        self.page("essai-x3", "<h1>Fiche technique Essai X3 2026</h1>" + ACHAT_SANS_OFFRE)
        self.ok(self.cat())
        self.assertEqual(self.noms()["essai-x3"], "Essai X3")

    def test_nouvelle_tv_acceptee(self):
        self.page("essai-x3", fiche("Essai X3"))
        self.ok(self.cat())
        self.assertIn("essai-x3", self.noms())


class Arret(Base):
    def test_tv_disparue(self):
        shutil.rmtree(self.d + "/fiches/essai-x2")
        self.refuse("disparaîtrait du catalogue")

    def test_tableau_devenu_illisible(self):
        self.page("essai-x2", "<h1>Fiche technique Essai X2 2026</h1><div>refonte</div>")
        self.refuse("disparaîtrait du catalogue")

    def test_titre_reorganise(self):
        self.page("essai-x2", fiche("Essai X2").replace("Fiche technique Essai X2 2026", "Essai X2 : tout savoir"))
        self.refuse("son titre h1")

    def test_tv_renommee(self):
        self.page("essai-x1", fiche("Essai X1 55 pouces"))
        self.refuse("nom changerait")

    def test_reference_changee(self):
        self.page("essai-x1", fiche(lignes=(("Référence", "AUTRE"), ("HDMI", "4 entrées HDMI"))))
        self.refuse("Référence changerait")

    def test_ligne_perdue(self):
        self.page("essai-x1", fiche(lignes=(("Référence", "X1-55"),)))
        self.refuse("la ligne « HDMI » ne serait plus lue")

    def test_tv_de_la_selection_absente(self):
        with open(self.d + "/data/selection-achat.js", "w", encoding="utf-8") as f:
            f.write('  var entries = [\n    ["essai-x9", ["Essai", "X9"], 0],\n  ];\n')
        self.refuse("sélection d'achat")

    def test_deux_tv_meme_nom(self):
        self.page("essai-x3", fiche("Essai X2"))
        self.refuse("porteraient le même nom")

    def test_retrait_voulu(self):
        shutil.rmtree(self.d + "/fiches/essai-x2")
        self.ok(self.cat("--accepter", "essai-x2"))
        self.assertNotIn("essai-x2", self.noms())
        self.ok(self.comp("--accepter", "essai-x2"))

    def test_comparateur_refuse_de_perdre_une_tv(self):
        avant = self.lire("comparateur.json")
        shutil.rmtree(self.d + "/fiches/essai-x2")
        self.ok(self.cat("--accepter", "essai-x2"))
        r = self.comp()
        self.assertEqual(r.returncode, 2)
        self.assertIn("disparaîtrait du comparateur", r.stderr)
        self.assertEqual(self.lire("comparateur.json"), avant)


class SiteReel(unittest.TestCase):
    """Sur les fiches du dépôt, en lecture seule."""

    def test_aucune_tv_perdue_ni_renommee(self):
        sys.path.insert(0, ICI)
        import build_catalogue as B
        with open(os.path.join(RACINE, "data", "catalogue.json"), encoding="utf-8") as f:
            avant = json.load(f)["modeles"]
        apres = B.build()["modeles"]
        self.assertEqual(B.anomalies(avant, apres), [])
        self.assertEqual({m["id"] for m in avant} - {m["id"] for m in apres}, set())

    def test_les_six_fiches_de_l_accueil(self):
        sys.path.insert(0, ICI)
        import build_catalogue as B
        noms = {m["id"]: m["nom"] for m in B.build()["modeles"]}
        attendus = {"lg-oled-evo-c6": "LG OLED evo C6", "tcl-p7l": "TCL P7L", "tcl-c8l": "TCL C8L",
                    "philips-oled811": "Philips OLED811", "samsung-qn80h": "Samsung QN80H", "sony-bravia-6": "Sony BRAVIA 6"}
        self.assertEqual({k: noms.get(k) for k in attendus}, attendus)


@unittest.skipUnless(shutil.which("node"), "node absent")
class PagesGelees(unittest.TestCase):
    """fix_achat.js ne réécrit aucune page du pilote tant que le gel court. Sur une copie temporaire."""

    def test_fix_achat_respecte_le_gel(self):
        with open(os.path.join(RACINE, "tools", "fiches", "pages-gelees.json"), encoding="utf-8") as f:
            gel = json.load(f)
        self.assertEqual(len(gel["pages"]), 40)
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d)
        for x in ("fiches", "reglages", "tools", "data"):
            shutil.copytree(os.path.join(RACINE, x), os.path.join(d, x))
        for x in os.listdir(RACINE):
            if os.path.isfile(os.path.join(RACINE, x)):
                shutil.copy(os.path.join(RACINE, x), d)
        u = gel["pages"][0].strip("/") + "/index.html"
        with open(os.path.join(d, u), encoding="utf-8") as f:
            page = f.read().replace("<!-- achatfin:debut -->", "<!-- achatfin:debut --><i>témoin</i>")
        self.assertIn("témoin", page)
        with open(os.path.join(d, u), "w", encoding="utf-8") as f:
            f.write(page)
        def lancer(jour):
            r = subprocess.run(["node", "tools/fiches/fix_achat.js"], cwd=d, env=dict(os.environ, MBE_JOUR=jour), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(r.returncode, 0, r.stderr.decode())
            with open(os.path.join(d, u), encoding="utf-8") as f:
                return f.read()
        self.assertEqual(lancer(gel["jusqu_au"]), page, "une page gelée a été réécrite")
        self.assertNotEqual(lancer("2999-01-01"), page, "après la fin du gel, la page doit redevenir modifiable")


if __name__ == "__main__":
    unittest.main(verbosity=2)
