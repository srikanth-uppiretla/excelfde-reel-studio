(() => {
  const canvas = document.querySelector("#film"),
    g = canvas.getContext("2d", { alpha: false }),
    logo = document.getElementById("mark");
  const I = "#171b20",
    C = "#fbf7ee",
    L = "#c7ff2e",
    W = "#ffffff",
    S = "#e2dbcf",
    G = "#484f54",
    DARK = "#282f36",
    M = 511;
  const clip = (n) => Math.min(1, Math.max(0, n)),
    mix = (a, b, u) => a + (b - a) * u;
  let t, fg, bg, dim, night;
  const e = (at, d = 0.42) => D.ease[Math.round(60 * clip((t - at) / d))],
    pop = (at) => D.motion[Math.round(60 * Math.min(0.8, Math.max(0, t - at)))];
  function group(x, y, scale, angle, alpha, fn) {
    g.save();
    g.translate(x, y);
    g.scale(scale, scale);
    g.rotate(angle);
    g.globalAlpha *= clip(alpha);
    fn();
    g.restore();
  }
  function box(x, y, w, h, r, c, b, l = 3) {
    g.beginPath();
    g.roundRect(x, y, w, h, r);
    if (c) {
      g.fillStyle = c;
      g.fill();
    }
    if (b) {
      g.lineWidth = l;
      g.strokeStyle = b;
      g.stroke();
    }
  }
  function dot(x, y, r, c, b, l = 3) {
    g.beginPath();
    g.arc(x, y, r, 0, Math.PI * 2);
    g.fillStyle = c;
    g.fill();
    if (b) {
      g.strokeStyle = b;
      g.lineWidth = l;
      g.stroke();
    }
  }
  function path(d, c, b, l = 4) {
    let p = new Path2D(d);
    if (c) {
      g.fillStyle = c;
      g.fill(p);
    }
    if (b) {
      g.lineJoin = "round";
      g.lineCap = "round";
      g.lineWidth = l;
      g.strokeStyle = b;
      g.stroke(p);
    }
  }
  function line(x, y, a, b, c, l = 3) {
    path("M" + x + " " + y + " L" + a + " " + b, null, c, l);
  }
  function font(sz, bold, mono = false) {
    g.font = bold + " " + sz + "px " + (mono ? "Geist" : "Nunito");
    g.letterSpacing = (mono ? -0.025 : -0.036) * sz + "px";
    g.textAlign = "center";
    g.textBaseline = "middle";
  }
  function tx(
    s,
    x,
    y,
    size,
    color = fg,
    w = 800,
    mono = false,
    max = 784,
    align = "center",
  ) {
    font(size, w, mono);
    g.textAlign = align;
    g.fillStyle = color;
    g.fillText(s, x, y, max);
  }
  function mono(s, x, y, size = 32, color = dim, align = "center", max = 780) {
    tx(s, x, y, size, color, 550, true, max, align);
  }
  function hi(s, y, size, a = 1, x = M) {
    font(size, 860);
    let width = Math.min(760, g.measureText(s).width) + 28;
    box(x - width / 2, y - 0.49 * size, width * a, 1.04 * size, 2, L);
    tx(s, x, y, size, night && a < 0.45 ? fg : I, 860, false, width - 24);
  }
  function fly(at, fn, offset = 50) {
    let k = pop(at);
    if (k > 0) group(0, (1 - k) * offset, 1, 0, e(at, 0.18), fn);
  }
  function tag(s, x, y, w, c = L, f = I) {
    box(x - w / 2, y - 35, w, 70, 35, c);
    mono(s, x, y + 1, 32, f, "center", w - 26);
  }
  function back(isDark) {
    night = isDark;
    fg = isDark ? C : I;
    bg = isDark ? I : C;
    dim = isDark ? "#b9c0c6" : G;
    g.fillStyle = bg;
    g.fillRect(0, 0, 1080, 1920);
    g.fillStyle = night ? "#32383d" : "#e7e1d6";
    for (let y = 36; y < 1920; y += 50)
      for (let x = 14; x < 1080; x += 50)
        if (y < 200 || y > 1530 || x < 74 || x > 980) g.fillRect(x, y, 3, 3);
  }
  function tick(x, y, s = 1) {
    group(x, y, s, 0, 1, () => {
      dot(0, 0, 33, L, I, 3);
      path("M-15 0L-3 12L17 -13", null, I, 7);
    });
  }
  function logoAt(x, y, w) {
    g.drawImage(logo, x - w / 2, y - (w * 96) / 687, w, (w * 192) / 687);
  }
  const arrow = document.getElementById("icon");
  function icon(x, y, size) {
    g.drawImage(arrow, x - size / 2, y - size / 2, size, size);
  }
  function captions(f) {
    const cue = D.cues.find((c) => c.start <= f && f < c.end);
    if (!cue) return;
    let index = 0;
    cue.lines.forEach((s, i) => {
      let size = 61;
      font(size, 760);
      while (g.measureText(s).width > 768) font(--size, 760);
      let x = M - g.measureText(s).width / 2,
        y = 1350 + (i - (cue.lines.length - 1) / 2) * 82;
      const parts = s.split(" ");
      for (let part of parts) {
        font(size, 760);
        let w = g.measureText(part).width,
          sp = g.measureText(" ").width;
        const [, at, focus] = cue.words[index++];
        let active = focus && f >= at;
        if (active) box(x - 5, y - size * 0.5, w + 10, size * 1.08, 5, L);
        tx(part, x + w / 2, y, size, active ? I : fg, 760);
        x += w + sp;
      }
    });
  }

  const road = document.getElementById("roadmap"),
    mint = "#bde9dc",
    teal = "#007c67",
    stone = "#dad4c9",
    skin = "#fddec1",
    dur = D.seconds;
  let a, u;
  function burst(x, y, s = 1) {
    group(x, y, s, 0, 1, () => {
      path("M0 -32Q3 -3 29 0Q3 3 0 32Q-3 3 -29 0Q-3 -3 0 -32Z", L, I, 4);
    });
  }
  function person(x, y, s, other = false) {
    group(x, y, s, 0, 1, () => {
      let dir = other ? -1 : 1;
      g.scale(dir, 1);
      let skin2 = other ? "#c9865e" : skin;
      let b = 2 * Math.sin(3 * t),
        blink = Math.cos(t * 2.9 + (other ? 2 : 0)) > 0.988;
      path(
        "M-159 124Q-156 2 -62 -7L42 -7Q156 3 158 124Z",
        other ? mint : L,
        I,
        6,
      );
      path("M-55 -41L-54 2Q-22 60 26 6L23 -48Z", skin2, I, 6);
      group(0, b, 1, 0.04 * Math.sin(t * 2), 1, () => {
        if (!other) {
          dot(-83, -222, 55, I);
          dot(-118, -130, 58, I);
          dot(-112, -66, 66, I);
          dot(-120, -60, 29, L);
          dot(-116, -54, 32, I);
        }
        dot(-16, -139, 112, I);
        path(
          "M-79 -146Q-62 -213 45 -214Q100 -211 96 -148L102 -97Q99 -23 35 -22Q-47 -19 -68 -77Q-112 -74 -112 -113Q-111 -143 -79 -126Z",
          skin2,
          I,
          6,
        );
        if (other) {
          for (let [x, y, r] of [
            [-81, -193, 43],
            [-45, -224, 45],
            [8, -232, 42],
            [45, -218, 51],
            [84, -207, 34],
          ])
            dot(x, y, r, I);
        } else
          path(
            "M-91 -165Q-22 -266 88 -209L109 -154Q40 -155 16 -195Q-4 -141 -78 -115Z",
            I,
          );
        path(
          "M-91 -108l13 11 M33 -119l9 23 -13 2 M6 -72Q32 -53 53 -75",
          null,
          I,
          5,
        );
        for (let ex of [-14, 69]) {
          path("M" + (ex - 13) + " -141q14 -7 25 0", null, I, 5);
          if (other) {
            dot(ex, -117, 30, nullSafe(), I, 5);
            if (ex < 0) line(16, -118, 39, -118, I, 5);
          }
          if (blink) line(ex - 7, -114, ex + 8, -114, I, 5);
          else box(ex - 4, -126, 11, 22, 6, I);
        }
        if (!other) dot(-86, -80, 10, L, I, 3);
      });
      path("M-106 124V71M102 124V71", null, I, 6);
      if (!other) {
        path("M-81 4L-23 51L42 2M-40 42V95M-8 43V86", null, I, 5);
      } else path("M-54 1L-30 47L-80 32M25 2L8 48L52 33", null, I, 5);
    });
  }
  function nullSafe() {
    return "#ffffff35";
  }
  function status(s, y = 1144, bright = true) {
    box(143, y - 59, 736, 118, 26, bright ? L : W, I, 5);
    if (bright) tick(213, y, 0.85);
    else {
      dot(213, y, 27, I);
      tx("!", 213, y + 1, 41, W, 900);
    }
    tx(s, 550, y, 54, I, 865, false, 592);
  }
  function speech(s, y, w = 708) {
    group(M, y, 1, 0, 1, () => {
      box(-w / 2, -65, w, 130, 33, I);
      path("M-212 58l-23 45 69 -45Z", I);
      tx(s, 0, 1, 57, C, 830, false, w - 58);
    });
  }
  function chip(s, x, y, scale, ang = 0) {
    group(x, y, scale, ang, 1, () => {
      box(-99, -43, 207, 96, 18, I);
      box(-103, -48, 207, 96, 18, W, I, 5);
      mono(s, 0, 1, 38, I, "center", 174);
    });
  }
  function desk(b, c, d) {
    person(407, 1022, 1.07);
    group(640, 1053, 1, 0, 1, () => {
      path(
        "M-180 88L-139 -102Q-138 -119 -121 -119H210Q230 -119 226 -98L180 88Z",
        mint,
        I,
        6,
      );
      box(-267, 87, 458, 22, 10, I);
      mono("</>", 34, -8, 56, I);
    });
    line(147, 1166, 882, 1166, I, 6);
    [b, c, d].forEach((s, i) => {
      let k = e(a + i * 0.26, 0.42);
      chip(
        s,
        218 + 214 * i + (i === 2 ? 120 : 0),
        [754, 664, 775][i] + 30 * (1 - k) + 6 * Math.sin(t * 3 + i),
        0.86 + 0.11 * k,
        (i - 1) * 0.12,
      );
    });
    burst(757, 887, 0.85 + 0.15 * Math.sin(t * 6));
  }
  function duo(s) {
    person(314, 1050, 0.99);
    person(699, 1050, 1, true);
    line(132, 1176, 887, 1176, I, 6);
    speech(s, 696);
    burst(511, 922, 0.74 + 0.1 * Math.sin(t * 6));
  }
  function bag(x, y, sc) {
    group(x, y, sc, 0, 1, () => {
      path("M-54 -57V-93A54 54 0 0 1 54 -93V-57", null, I, 15);
      path("M-98 -71L-126 103H124L98 -71Z", "#9cd1ed", I, 7);
      path("M-52 -40V-11A52 52 0 0 0 52 -11V-40", null, I, 7);
      dot(-52, -42, 7, I);
      dot(52, -42, 7, I);
    });
  }
  function stock(b, c) {
    bag(316, 829, 1.15);
    line(514, 690, 514, 966, stone, 5);
    mono("IN STOCK", 707, 727, 35, G);
    tx(b, 707, 864, 178, I, 920);
    line(144, 992, 878, 992, I, 5);
    fly(a + 0.34, () => status(c, 1124, false));
  }
  function parcel(b, c, d) {
    group(321, 836, 0.94, 0.04 * Math.sin(3 * t), 1, () => {
      path("M-160 -90L-14 -162L159 -90V92L13 173L-160 99Z", W, I, 7);
      path("M13 -14L159 -90V91L13 173Z", mint, I, 6);
      path("M-160 -90L13 -14V173", null, I, 6);
      path("M-115 -112L62 -39V35L103 14V-60L-73 -132Z", L, I, 5);
      group(-72, 38, 1, 0.39, 1, () => {
        mono("104", 0, 0, 54, I);
      });
    });
    mono(c, 713, 785, 40, G, "center", 332);
    tx(b, 714, 894, 72, I, 860, false, 332);
    fly(a + 0.35, () => status(d, 1132, b !== "4:00 PM"));
  }
  function code(b, c, d) {
    box(123, 684, 776, 470, 36, I);
    [L, mint, W].forEach((v, i) => dot(180 + i * 33, 743, 10, v));
    mono(b, 850, 748, 32, L, "right", 520);
    line(162, 798, 860, 798, "#465055", 3);
    for (let [i, l] of [c, d].entries()) {
      let x = 168,
        y = 896 + 117 * i,
        k = D.originalPace
          ? e(a + 0.34 + i * 0.31, 0.49)
          : e(a + 0.12 + i * 0.14, 0.38);
      if (i === 0) k = 1;
      g.save();
      g.beginPath();
      g.rect(145, y - 60, 732 * k, 120);
      g.clip();
      mono(l, x, y, 51, i ? L : C, "left", 682);
      g.restore();
    }
  }
  function db(x, y, s) {
    group(x, y, s, 0, 1, () => {
      for (let k of [25, -12, -49]) {
        path("M-72 " + k + "v37c0 34 144 34 144 0v-37Z", mint, I, 6);
        g.beginPath();
        g.ellipse(0, k, 72, 25, 0, 0, 7);
        g.fillStyle = W;
        g.fill();
        g.strokeStyle = I;
        g.lineWidth = 6;
        g.stroke();
        dot(47, k + 43, 6, I);
      }
    });
  }
  function robot(x, y, s) {
    group(x, y, s, 0, 1, () => {
      line(0, -54, 0, -94, I, 6);
      dot(0, -94, 13, L, I, 5);
      box(-111, -29, 222, 70, 25, mint, I, 6);
      box(-92, -63, 184, 147, 48, W, I, 7);
      box(-72, -36, 144, 75, 31, I);
      for (let i of [-32, 32]) box(i - 8, -14, 16, 32, 8, L);
      path("M-15 58Q0 68 15 58", null, I, 4);
    });
  }
  function file(x, y, s, fill = W) {
    group(x, y, s, 0, 1, () => {
      path("M-62 -81H26L65 -41V80H-62Z", fill, I, 6);
      path("M27 -80V-41H64M-35 -13H37M-35 15H35M-35 43H9", null, I, 6);
    });
  }
  function symbol(s, x, y, sc = 1) {
    group(x, y, sc, 0, 1, () => {
      if (["AI", "Chat", "Reply", "Answer"].includes(s)) robot(0, 0, 0.8);
      else if (["104", "Data", "Stock", "Count"].includes(s)) db(0, 0, 1);
      else if (["Guide", "Files", "Queue", "Order"].includes(s))
        file(0, 0, 1, mint);
      else if (s === "Bag") bag(0, 10, 0.64);
      else if (["Test", "Access", "Check"].includes(s)) tick(0, 0, 1.86);
      else if (["Deploy", "Cloud", "Trigger"].includes(s)) {
        path(
          "M-62 48A38 38 0 0 1 -54 -28A52 52 0 0 1 46 -32A42 42 0 0 1 58 48Z",
          mint,
          I,
          6,
        );
        path("M0 68V-25M-25 0L0 -25L25 0", null, I, 8);
      } else if (["App", "In transit"].includes(s)) {
        box(-57, -87, 114, 174, 16, I);
        box(-49, -74, 98, 136, 9, mint);
        dot(0, 74, 6, W);
        tick(0, -2, 0.92);
      } else {
        box(-89, -65, 178, 132, 21, I);
        mono(s === "API" ? "{}" : "</>", 0, 3, 61, L);
      }
    });
  }
  function flow(b, c, d, z) {
    let off = z === "off",
      k = e(a + 0.15, 1.1);
    [0, 1].forEach((i) => {
      let x = 241 + i * 269;
      line(x, 832, x + 269, 832, stone, 8);
      let j = clip(k * 2 - i);
      line(x, 832, x + j * 269, 832, off ? G : teal, 7);
      dot(x + j * 269, 832, 12, L, I, 4);
      if (off) {
        dot(x + 134, 832, 28, C, I, 4);
        for (let v of [-1, 1])
          line(x + 123, 832 + 11 * v, x + 145, 832 - 11 * v, I, 6);
      }
    });
    [b, c, d].forEach((s, i) => {
      let x = 241 + i * 269;
      dot(x, 832, 106, W, I, 5);
      symbol(s, x, 832, 0.76 + 0.12 * pop(a + i * 0.31));
      tx(s, x, 1012, 49, I, 860, false, 247);
    });
    fly(a + 0.95, () =>
      status(
        off
          ? "Disconnected"
          : b === "Stock"
            ? "Source connected"
            : d === "App"
              ? "App connected"
              : d === "Deploy"
                ? "Alert is live"
                : d === "Cloud"
                  ? "Deployed"
                  : d === "Queue"
                    ? "Order added"
                    : d === "Data"
                      ? "Database connected"
                      : d === "Stock"
                        ? "Stock connected"
                        : d === "Guide"
                          ? "Guide connected"
                          : d === "Answer"
                            ? "Source included"
                            : d === "Reply"
                              ? "Draft ready"
                              : "Status received",
        1156,
        !off,
      ),
    );
  }
  function chat(b, c, d) {
    group(218, 755, 0.82, -0.08, 1, () => robot(0, 0, 1));
    box(338, 671, 556, 158, 29, W, I, 5);
    let split = b.indexOf(" ", Math.round(b.length * 0.3));
    let lines = b.length > 19 ? [b.slice(0, split), b.slice(split + 1)] : [b];
    lines.forEach((s, i) =>
      tx(
        s,
        616,
        751 + (i - (lines.length - 1) / 2) * 57,
        47,
        I,
        820,
        false,
        518,
      ),
    );
    if (u < 0.49) {
      for (let i = 0; i < 3; i++)
        dot(464 + 47 * i, 986 + 11 * Math.sin(i + u * 12), 12, I);
    }
    fly(a + 0.45, () => {
      box(139, 902, 743, 253, 34, I);
      tx(c, M, 986, 72, L, 880, false, 691);
      mono(d, M, 1092, 39, C, "center", 680);
    });
  }
  function docs(b, c, d) {
    [b, c, d].forEach((s, i) => {
      let x = 259 + i * 250,
        y = 849 + 20 * Math.sin(i * 2);
      group(x, y, 1, 0.17 * (i - 1) * (1 - e(a, 0.6)), 1, () => {
        file(0, 0, 1.41, i === 0 && u > 0.6 ? L : W);
        tx(s, 0, 199, 50, I, 840);
      });
    });
    fly(a + 0.58, () => {
      let x = 267 + 22 * Math.sin(4 * t);
      dot(x, 852, 54, "#ffffff82", I, 9);
      line(x + 40, 892, x + 93, 945, I, 16);
    });
  }
  function doc(b, c, d) {
    box(164, 683, 707, 500, 18, I);
    box(149, 668, 707, 500, 18, W, I, 6);
    mono(b, M, 748, 39, teal);
    for (let i of [0, 1, 2])
      box(205, 818 + 40 * i, [501, 572, 343][i], 13, 6, S);
    box(188, 948, 625 * e(a + 0.2, 0.55), 79, 4, L);
    tx(c, 501, 991, 53, I, 855, false, 604);
    mono(d, 501, 1106, 37, I);
  }
  function tests(b, c, d) {
    mono(b, M, 724, 41, G);
    for (let [i, k] of [c, d].entries()) {
      let [inp, res] = k.split("|"),
        y = 882 + i * 184;
      box(133, y - 75, 755, 150, 26, i ? mint : W, I, 5);
      tx(inp, 312, y, 54, I, 825, false, 302);
      mono("→", M - 14, y, 48, I);
      fly(
        a + 0.16 + i * 0.54,
        () => {
          tx(res, 663, y, 52, I, 860, false, 224);
          tick(829, y, 0.85);
        },
        23,
      );
    }
  }
  function order(b, c, d) {
    let auto = b !== "Copy by hand" && b !== "Typed twice";
    for (let i = 0; i < 2; i++) {
      let x = 286 + i * 451;
      box(x - 150, 710, 300, 292, 22, W, I, 6);
      mono(i ? "QUEUE" : "ORDER", x, 779, 38, G);
      line(x - 121, 828, x + 121, 828, S, 5);
    }
    let k = e(a + 0.32, 0.78);
    line(446, 875, 568, 875, I, 7);
    path("M548 853L570 875L548 897", null, I, 7);
    chip(c, 286, 910, 1);
    if (auto) chip(d, 286 + 451 * k, 910 - 66 * Math.sin(k * Math.PI), 1);
    else if (k > 0.01) mono(d.slice(0, Math.ceil(k * 3)), 737, 910, 57, I);
    fly(a + 0.76, () => status(b, 1144, auto));
  }
  function seats(b, c, d) {
    let free = c === "Free";
    for (let i = 0; i < 4; i++) {
      let x = 315 + 392 * (i % 2),
        y = 747 + 192 * Math.floor(i / 2);
      group(x, y, 1, 0, 1, () => {
        box(-138, -74, 276, 127, 18, i === 3 && free ? L : W, I, 5);
        box(-69, 27, 138, 53, 24, i === 3 && free ? mint : I, I, 5);
        if (i === 3) tx(b === "R1" ? "04" : b, 0, -23, 50, I, 880);
        else mono(b === "R1" ? "0" + (i + 1) : "B" + (i + 1), 0, -23, 42, G);
        if (i === 3 && free) tick(118, -53, 0.96);
      });
    }
    fly(a + 0.22, () => status(d + "   •   " + c, 1142, free));
  }
  function tutorial(s) {
    box(165, 665, 694, 448, 27, I);
    box(188, 688, 647, 362, 13, mint);
    person(374, 926, 0.83, true);
    box(188, 1029, 647, 25, 0, mint);
    dot(678, 868, 73, L, I, 5);
    if (s === "Watch next") path("M659 830L715 868L659 906Z", I);
    else for (let i of [-1, 1]) box(678 + 16 * i - 9, 832, 18, 72, 4, I);
    box(206, 1070, 610, 10, 5, G);
    box(
      206,
      1070,
      610 * (s === "Watch next" ? 0.56 + 0.44 * e(a, 2) : 1),
      10,
      5,
      L,
    );
    mono(s, M, 1188, 43, I);
  }
  function map() {
    let names = [
      "Tools",
      "Code & data",
      "APIs",
      "AI apps",
      "Deployment",
      "Capstone",
    ];
    names.forEach((s, i) => {
      let x = 310 + (i % 2) * 402,
        y = 725 + Math.floor(i / 2) * 178;
      let active = u > 0.22 * i;
      box(
        x - 184,
        y - 71,
        368,
        142,
        24,
        active ? (i === 5 ? L : mint) : W,
        I,
        5,
      );
      mono("0" + (i + 1), x - 128, y, 36, I);
      tx(s, x + 37, y, 46, I, 825, false, 241);
    });
  }
  function roadmap() {
    box(118, 722, 786, 395, 29, I);
    mono("EXCELFDE  /  ROADMAP", M, 796, 35, C);
    g.drawImage(road, 50, 207, 725, 99, 127, 864, 768, 105);
    mono("WEEK 12    •    CAPSTONE", M, 1055, 38, L);
  }
  function closing(s) {
    icon(M, 517, 158);
    let words = D.end.split("|");
    words.forEach((v, i) => {
      let y = 780 + (i - (words.length - 1) / 2) * 89;
      if (i === words.length - 1) hi(v, y, 76, e(a + 0.09, 0.44));
      else tx(v, M, y, 73, I, 900, false, 791);
    });
    mono(s, M, 967, 36, G);
    tx(D.brand, M, 1042, 60, I, 900);
    box(145, 1102, 732, 127, 70, I);
    tx("excelfde.com", M, 1166, 84, L, 920);
  }
  // Generic scene types for new scripts. Keep the safe zones and visual grammar.
  function calendar(month, year, note, state) {
    const good = state === "ok";
    group(M, 826, 1, 0, 1, () => {
      box(-274, -164, 560, 347, 34, I);
      box(-281, -173, 560, 347, 34, W, I, 6);
      box(-279, -172, 556, 105, [31, 31, 0, 0], good ? L : mint, I, 5);
      for (let x of [-187, -98, 98, 187])
        box(x - 10, -205, 20, 64, 10, C, I, 5);
      tx(month, 0, -109, 53, I, 870, false, 506);
      group(0, 51, 1, -0.03 * (1 - pop(a)), 1, () => {
        tx(year, 0, 7 + 18 * (1 - pop(a)), 160, I, 920, true, 490);
      });
      if (good) tick(243, 138, 1.34);
    });
    fly(a + 0.33, () => status(note, 1142, good));
  }
  function compare(leftLabel, leftValue, rightLabel, rightValue, verdict) {
    const k = e(a + 0.31, 0.7);
    for (let i = 0; i < 2; i++) {
      const x = 296 + i * 432;
      box(x - 162, 697, 324, 298, 23, i ? mint : W, I, 5);
      mono(i ? rightLabel : leftLabel, x, 766, 36, G, "center", 289);
      line(x - 132, 821, x + 132, 821, stone, 4);
      if (i)
        fly(a + 0.58, () => tx(rightValue, x, 906, 72, I, 860, false, 281));
      else tx(leftValue, x, 906, 72, I, 860, false, 281);
    }
    line(469, 851, 469 + k * 79, 851, I, 7);
    if (k > 0.9) path("M531 834L549 851L531 868", null, I, 7);
    fly(a + 0.99, () => status(verdict, 1141, true));
  }
  function route(left, mid, right, result, state) {
    const off = state === "off";
    for (let i = 0; i < 2; i++) {
      let x = 241 + i * 269,
        y = 827,
        k = e(a + 0.2 + i * 0.45, 0.45);
      line(x, y, x + 269, y, stone, 7);
      line(x, y, x + 269 * k, y, off ? G : teal, 7);
      dot(x + 269 * k, y, 12, L, I, 3);
      if (off) {
        dot(x + 134, y, 24, C, I, 4);
        for (let v of [-1, 1])
          line(x + 123, y + 11 * v, x + 145, y - 11 * v, I, 6);
      }
    }
    [left, mid, right].forEach((label, i) => {
      let x = 241 + i * 269;
      dot(x, 827, 106, W, I, 5);
      symbol(label, x, 827, 0.76 + 0.12 * pop(a + i * 0.33));
      tx(label, x, 998, 48, I, 860, false, 245);
    });
    fly(a + 0.87, () => status(result, 1150, !off));
  }

  const types = {
    calendar,
    compare,
    route,
    desk,
    duo,
    stock,
    parcel,
    code,
    flow,
    chat,
    docs,
    doc,
    tests,
    order,
    seats,
    tutorial,
    map,
    road: roadmap,
    end: closing,
  };
  function scene(row, poster = false) {
    let [at, title, kind, ...args] = row;
    a = at;
    u = t - a;
    if (!poster && kind !== "end") {
      let words = title.split("|");
      words.forEach((v, i) => {
        let y = words.length === 1 ? 513 : 468 + i * 91;
        if (i) hi(v, y, 81, e(a + 0.18, 0.41));
        else tx(v, M, y, words.length === 1 ? 84 : 83, I, 918, false, 786);
      });
    }
    let k = poster || a === 0 ? 1 : pop(a);
    group(0, 44 * (1 - k), 1, 0, 1, () => types[kind](...args));
  }
  function cover() {
    let row = D.scenes[D.cover];
    t = row[0] + 1.6;
    back(false);
    logoAt(540, 406, 513);
    let [v, w] = D.hook.split("|");
    tx(v, 540, 612, 106, I, 920, false, 953);
    font(100, 920);
    let wid = Math.min(955, g.measureText(w).width + 29);
    box(540 - wid / 2, 678, wid, 124, 3, L);
    tx(w, 540, 740, 100, I, 920, false, wid - 23);
    group(-43, 108, 1.14, 0, 1, () => scene(row, true));
  }
  function draw(f) {
    t = f / 60;
    g.setTransform(1, 0, 0, 1, 0, 0);
    back(false);
    let row = D.scenes.findLast((r) => r[0] <= t) || D.scenes[0];
    scene(row);
    logoAt(282, 284, 336);
    mono(
      row[2] === "end"
        ? D.chapter
        : D.roadmap && ["map", "road", "desk"].includes(row[2])
          ? "COURSE ROADMAP"
          : "Practice example",
      905,
      290,
      32,
      I,
      "right",
      357,
    );
    box(112, 370, 797, 8, 4, stone);
    box(112, 370, Math.max(14, (797 * t) / dur), 8, 4, I);
    captions(f);
  }
  const state = { f: 0 },
    tl = gsap.timeline({ paused: true });
  tl.to(state, {
    f: dur * 60,
    ease: "none",
    duration: dur,
    onUpdate: () => draw(Math.round(state.f)),
  });
  window.__timelines = { lesson: tl };
  window.atFrame = (f) => {
    tl.seek(f / 60, true);
    draw(f);
  };
  window.cover = cover;
  window.ready = Promise.all([
    document.fonts.load("810 80px Nunito"),
    document.fonts.load("550 32px Geist"),
    logo.decode(),
    arrow.decode(),
    road.decode(),
  ]).then(() => draw(0));
})();
