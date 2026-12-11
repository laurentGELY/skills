// ui_probe.js — run inside a rendered page (browser JavaScript tool / DevTools).
// Paste the whole file; the last expression returns a JSON report of
// measurable UI tells: text contrast failures (WCAG AA), font families and
// sizes in use, spacing values off the 4/8 px grid, border radii, gradients,
// glows, backdrop blur, animated elements, emoji in visible text.
// Read-only: it changes nothing on the page.
(() => {
  const els = [...document.querySelectorAll('body *')].filter(e => {
    const r = e.getBoundingClientRect();
    const cs = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  });
  const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
  const bgOf = e => { for (let n = e; n; n = n.parentElement) { const cs = getComputedStyle(n); if (cs.backgroundImage && cs.backgroundImage !== 'none') return null; const c = parse(cs.backgroundColor); if (c && c.a > 0.95) return c; } return { r: 255, g: 255, b: 255, a: 1 }; };
  const count = (obj, k) => { obj[k] = (obj[k] || 0) + 1; };
  const fonts = {}, sizes = {}, radii = {}, spacing = {}, textColors = {};
  const contrastFails = [];
  let gradients = 0, gradientText = 0, glows = 0, blur = 0, animated = 0, emoji = 0;
  const emojiRe = /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u;
  for (const e of els) {
    const cs = getComputedStyle(e);
    const ownText = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim();
    if (ownText) {
      count(fonts, cs.fontFamily.split(',')[0].replace(/["']/g, '').trim());
      count(sizes, cs.fontSize);
      count(textColors, cs.color);
      if (emojiRe.test(ownText)) emoji++;
      const fg = parse(cs.color), bg = bgOf(e);
      if (fg && bg) {
        const px = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight, 10) >= 700;
        const large = px >= 24 || (bold && px >= 18.66);
        const r = ratio(fg, bg), min = large ? 3 : 4.5;
        if (r < min && contrastFails.length < 25) contrastFails.push({ text: ownText.slice(0, 50), ratio: +r.toFixed(2), min, fontSize: cs.fontSize, color: cs.color });
      }
    }
    if (cs.borderRadius !== '0px') count(radii, cs.borderRadius);
    for (const p of ['marginTop', 'marginBottom', 'paddingTop', 'paddingBottom', 'paddingLeft', 'paddingRight', 'rowGap', 'columnGap']) {
      const v = parseFloat(cs[p]); if (v > 2) count(spacing, Math.round(v));
    }
    if (cs.backgroundImage.includes('gradient')) { gradients++; if (cs.webkitBackgroundClip === 'text' || cs.backgroundClip === 'text') gradientText++; }
    if (/rgba?\((?!0, 0, 0)[^)]*\) 0px 0px \d+px/.test(cs.boxShadow)) glows++;
    if (cs.backdropFilter && cs.backdropFilter !== 'none') blur++;
    if (cs.animationName && cs.animationName !== 'none') animated++;
  }
  const top = (o, n = 10) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n);
  const spTotal = Object.values(spacing).reduce((a, b) => a + b, 0) || 1;
  const offGrid = Object.entries(spacing).filter(([v]) => v % 4 !== 0).reduce((a, [, n]) => a + n, 0);
  return {
    url: location.href, viewport: `${innerWidth}x${innerHeight}`, elements: els.length,
    fonts: top(fonts, 6), distinctFontSizes: Object.keys(sizes).length, fontSizes: top(sizes, 12),
    distinctTextColors: Object.keys(textColors).length,
    contrastFailures: contrastFails,
    spacingOffGrid: `${Math.round(100 * offGrid / spTotal)}%`, spacingTop: top(spacing, 12),
    radii: top(radii, 6), gradients, gradientText, glows, backdropBlur: blur, animatedElements: animated, emojiInText: emoji,
  };
})()
