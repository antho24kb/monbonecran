// Non-régression du catalogue et du comparateur (détails : tools/catalogue/test_catalogue.py).
require("child_process").execFileSync("python3", ["-B", require("path").join(__dirname, "..", "catalogue", "test_catalogue.py")], { stdio: "inherit" });
