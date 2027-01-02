// Writes widths.json: how wide each letter of Inter is at reading size, for kit.py. PLAYWRIGHT=<folder with node_modules and pw>, INTER=<inter-latin.woff2>
process.env.PLAYWRIGHT_BROWSERS_PATH = process.env.PLAYWRIGHT + "/pw";
const { chromium } = require(process.env.PLAYWRIGHT + "/node_modules/playwright-core"), fs = require("fs");
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.setContent(`<style>@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(process.env.INTER).toString("base64")})}</style><p style="font-family:Inter">x`);
  const w = await p.evaluate(async () => {
    const c = document.createElement("canvas").getContext("2d"), out = {};
    for (const k of [400, 600, 700]) { await document.fonts.load(`${k} 100px Inter`); c.font = `${k} 28px Inter`; c.textRendering = "geometricPrecision"; out[k] = {}; for (const x of [...Array(95).keys()].map(i => String.fromCharCode(i + 32)).concat([..."\u201c\u201d\u2019\u00d7"])) out[k][x] = Math.round(c.measureText(x.repeat(100)).width * 10 / 28); }
    return out; });
  fs.writeFileSync(__dirname + "/widths.json", JSON.stringify(w)); console.log(w[400].m, w[600].m, w[700].m); await b.close();
})();
