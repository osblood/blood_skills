// Pictures of the slides, to look at them: [SLIDES=<images folder of another book>] PLAYWRIGHT=<folder with node_modules and pw> bun look.cjs <out folder> [per sheet] [name ...]
process.env.PLAYWRIGHT_BROWSERS_PATH = process.env.PLAYWRIGHT + "/pw";
const { chromium } = require(process.env.PLAYWRIGHT + "/node_modules/playwright-core"), fs = require("fs"), path = require("path");
const [out, per = "4", ...only] = process.argv.slice(2), dir = process.env.SLIDES || path.join(__dirname, "../images");
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1620, height: 920 } });
  const font = fs.readFileSync(path.join(__dirname, "inter-latin.woff2")).toString("base64");
  const all = fs.readdirSync(dir).filter(f => /^\d+_.*svg$/.test(f) && (!only.length || only.some(o => f.startsWith(o)))).sort(), n = +per;
  fs.mkdirSync(out, { recursive: true });
  for (let i = 0; i < all.length; i += n) {
    await p.setContent(`<style>@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${font})}body{margin:0;display:grid;align-content:start;grid-template-columns:repeat(${n > 1 ? 2 : 1},1fr);gap:10px;background:#555}svg{width:100%;height:100%;display:block}</style>` + all.slice(i, i + n).map(f => `<div style="aspect-ratio:16/9">${fs.readFileSync(path.join(dir, f), "utf8")}</div>`).join(""));
    await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: `${out}/${String(i / n).padStart(2, "0")}.png`, fullPage: true });
  }
  await b.close(); console.log(all.length + " slides");
})();
