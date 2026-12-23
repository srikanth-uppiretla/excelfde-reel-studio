const fs = require("node:fs"),
  path = require("node:path");
const dir = path.resolve(process.argv[2]),
  asset = (p) => fs.readFileSync(path.join(__dirname, p)),
  text = (p) => asset(p).toString();
const data = JSON.parse(fs.readFileSync(path.join(dir, "read.json"), "utf8"));
const write = (p, x) => fs.writeFileSync(path.join(dir, p), x);
const css = text("../assets/tokens.css").replace(
  /url\('([^']+)'\)/g,
  (_, p) =>
    "url(data:font/woff2;base64," +
    asset("../assets/" + p).toString("base64") +
    ")",
);
write("Script.txt", [data.openings[0], ...data.body].join("\n\n"));
write("Alternate opening.txt", data.openings[1]);
write(
  "Teleprompter.html",
  text("prompter.html")
    .replace("{{BRAND}}", css)
    .replace(
      "{{LOGO}}",
      "data:image/png;base64," + asset("../assets/site.png").toString("base64"),
    )
    .replace("{{READ}}", () => JSON.stringify(data).replaceAll("<", "\\u003c")),
);
