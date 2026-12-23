const { chromium } = require("playwright"),
  fs = require("fs");
async function launch() {
  const prefs = process.env.REEL_BROWSER
    ? [process.env.REEL_BROWSER]
    : ["chrome", "chromium"];
  let errors = [];
  for (const channel of prefs) {
    try {
      return await chromium.launch({
        ...(channel === "chromium" ? {} : { channel }),
        args: ["--disable-background-networking"],
      });
    } catch (err) {
      errors.push(err.message.split("\n")[0]);
    }
  }
  throw new Error(
    "No compatible browser. Run setup or install Playwright Chromium. " +
      errors.join(" / "),
  );
}
module.exports = launch;
if (require.main === module)
  launch()
    .then(async (b) => {
      console.log("Browser", b.version());
      await b.close();
    })
    .catch((e) => {
      console.error(e.message);
      process.exitCode = 1;
    });
