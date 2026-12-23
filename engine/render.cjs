const fs = require("node:fs"),
  path = require("node:path"),
  { spawn, execFileSync } = require("node:child_process"),
  { pathToFileURL } = require("node:url"),
  { once } = require("node:events");
const launch = require("./browser.cjs");
const { spring, interpolate, Easing } = require("remotion");
const [mode, folder] = process.argv.slice(2);
const root = path.dirname(__dirname);
const hf = path.join(
  path.dirname(require.resolve("hyperframes/package.json")),
  "dist/hyperframe.runtime.iife.js",
);
process.chdir(path.resolve(folder));
const read = (p) => fs.readFileSync(p, "utf8");
const D = JSON.parse(read("episode.json")),
  N = Math.round(D.seconds * 60);
const output = D.exportName + ".mp4",
  stage = "composition/assets/";
fs.mkdirSync(stage, { recursive: true });
for (const f of [
  "GeistMono.woff2",
  "NunitoSans.woff2",
  "tokens.css",
  "site.png",
  "site-icon.png",
  "roadmap.png",
]) {
  const src =
    f === "roadmap.png" && fs.existsSync("roadmap.png")
      ? "roadmap.png"
      : path.join(root, "assets", f);
  fs.copyFileSync(src, stage + (f === "site.png" ? "logo.png" : f));
}
fs.copyFileSync(
  path.join(root, "node_modules/gsap/dist/gsap.min.js"),
  stage + "gsap.min.js",
);
fs.copyFileSync(path.join(__dirname, "scene.js"), stage + "scene.js");
D.motion = Array.from({ length: 49 }, (_, frame) =>
  spring({ frame, fps: 60, config: { damping: 24, stiffness: 180 } }),
);
D.ease = Array.from({ length: 61 }, (_, frame) =>
  interpolate(frame, [0, 60], [0, 1], { easing: Easing.inOut(Easing.cubic) }),
);
fs.writeFileSync(stage + "data.js", "const D=" + JSON.stringify(D) + ";");
let page = read(path.join(__dirname, "lesson.html")).replaceAll(
  "{{DURATION}}",
  D.seconds,
);
page = page.replace(
  /src="(assets\/[^"]+\.png)"/g,
  (_, p) =>
    'src="data:image/png;base64,' +
    fs.readFileSync("composition/" + p).toString("base64") +
    '"',
);
fs.writeFileSync("composition/index.html", page);
const errors = [];
async function open(b) {
  const p = await b.newPage({
    offline: true,
    viewport: { width: 1080, height: 1920 },
  });
  p.on("pageerror", (err) => errors.push(err.message));
  await p.goto(pathToFileURL(path.resolve("composition/index.html")).href);
  await p.evaluate(async () => {
    await window.ready;
    window.__HF_EXPORT_RENDER_SEEK_CONFIG = { fps: 60, fpsSource: "explicit" };
  });
  await p.addScriptTag({ path: hf });
  await p.waitForFunction(() => window.__playerReady);
  await p.evaluate(() => {
    window.__player.enableRenderMode();
    window.snap = async (i) => {
      await window.__player.renderSeek(i / 60);
      if (Math.round(window.__timelines.lesson.time() * 60) !== i)
        throw Error("Seek " + i);
      window.atFrame(i);
      return document
        .getElementById("film")
        .toDataURL("image/png")
        .split(",")[1];
    };
  });
  return p;
}
async function preview(b) {
  const p = await open(b);
  const still = await p.evaluate(async (n) => {
    let x = await snap(31);
    await snap(n - 1);
    if (x !== (await snap(31))) throw Error("Reverse seek mismatch");
    if (
      !document.fonts.check("810 80px Nunito") ||
      !document.fonts.check("550 32px Geist")
    )
      throw Error("Font load");
    window.cover();
    return document.getElementById("film").toDataURL().split(",")[1];
  }, N);
  fs.writeFileSync("thumbnail.png", Buffer.from(still, "base64"));
  if (mode !== "cover") {
    fs.mkdirSync("review", { recursive: true });
    for (const f of D.review) {
      let png = await p.evaluate((i) => window.snap(i), f);
      fs.writeFileSync("review/" + f + ".png", Buffer.from(png, "base64"));
    }
  }
  await p.goto(pathToFileURL(path.resolve("Teleprompter.html")).href);
  if ((await p.textContent("#read")) !== read("Script.txt"))
    throw Error("Prompter mismatch");
  await p.close();
}
const parts = [];
for (let a = 0; a < N; a += 360)
  parts.push({ a, b: Math.min(N, a + 360), file: "parts/" + a + ".mp4" });
const ff = process.env.STUDIO_FFMPEG,
  probe = process.env.STUDIO_FFPROBE;
async function render(browser, queue) {
  const p = await open(browser);
  for (let item; (item = queue.shift()); ) {
    const { a, b, file } = item;
    const frames = (f) =>
      Number(
        execFileSync(probe, [
          "-v",
          "error",
          "-select_streams",
          "v:0",
          "-show_entries",
          "stream=nb_frames",
          "-of",
          "csv=p=0",
          f,
        ]),
      );
    if (fs.existsSync(file) && frames(file) === b - a) continue;
    let tmp = file + ".partial.mp4";
    const enc = spawn(
      ff,
      [
        "-y",
        "-loglevel",
        "error",
        "-f",
        "image2pipe",
        "-framerate",
        "60",
        "-i",
        "pipe:0",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-threads",
        "3",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "15",
        "-g",
        "120",
        tmp,
      ],
      { stdio: ["pipe", "inherit", "inherit"], windowsHide: true },
    );
    const done = once(enc, "close");
    try {
      for (let f = a; f < b; f += 5) {
        const imgs = await p.evaluate(
          async ([f, b]) => {
            let arr = [];
            for (let i = f; i < Math.min(b, f + 5); i++)
              arr.push(await snap(i));
            return arr;
          },
          [f, b],
        );
        for (const im of imgs)
          if (!enc.stdin.write(Buffer.from(im, "base64")))
            await once(enc.stdin, "drain");
      }
    } finally {
      enc.stdin.end();
    }
    if ((await done)[0] || frames(tmp) !== b - a || errors.length)
      throw Error("Segment failed at " + a + " " + errors.join(" "));
    fs.renameSync(tmp, file);
    console.log("Frames", a, "to", b - 1);
  }
  await p.close();
}
(async () => {
  let browser = await launch();
  try {
    if (mode === "build") {
      if (fs.existsSync(output)) {
        console.log("Reusing completed movie for validation");
        return;
      }
      if (!fs.existsSync("Frames.jpg") || !fs.existsSync("Mix.wav"))
        throw Error("Generate preview and mix first");
      fs.mkdirSync("parts", { recursive: true });
      const queue = parts.slice();
      await Promise.all(
        Array.from(
          {
            length: Math.min(
              parts.length,
              Math.max(1, Math.min(3, Number(process.env.REEL_JOBS) || 2)),
            ),
          },
          () => render(browser, queue),
        ),
      );
      if (errors.length) throw Error(errors.join("\n"));
      fs.writeFileSync(
        "parts/list.txt",
        parts.map((i) => "file " + i.a + ".mp4").join("\n"),
      );
      execFileSync(ff, [
        "-v",
        "error",
        "-y",
        "-f",
        "concat",
        "-safe",
        "1",
        "-i",
        "parts/list.txt",
        "-i",
        "Mix.wav",
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-c:v",
        "copy",
        "-bsf:v",
        "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1",
        "-af",
        "alimiter=limit=0.635:attack=4:release=65:level=false:latency=true",
        "-c:a",
        "aac",
        "-b:a",
        "256k",
        "-ac",
        "2",
        "-ar",
        "48000",
        "-movflags",
        "+faststart",
        "master.partial.mp4",
      ]);
      fs.renameSync("master.partial.mp4", output);
    } else await preview(browser);
    if (errors.length) throw Error(errors.join("\n"));
  } finally {
    await browser.close();
  }
})();
