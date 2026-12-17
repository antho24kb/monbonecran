// Pages à ne pas réécrire jusqu'à la date de pages-gelees.json (incluse). À appeler avant toute écriture de page.
const path = require("path");
const g = require("./pages-gelees.json"), root = path.resolve(__dirname, "..", "..");
const jour = process.env.MBE_JOUR || new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
const gelees = new Set(g.pages.map(u => path.join(root, u, "index.html")));
module.exports = f => jour <= g.jusqu_au && gelees.has(path.resolve(f));
