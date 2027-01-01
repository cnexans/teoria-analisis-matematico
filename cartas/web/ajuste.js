async function adjust() {
  await document.fonts.ready;
  let results = [],
    css = "";
  for (let b of document.querySelectorAll(".face.back")) {
    const k = b.dataset.code,
      top = '.back[data-code="' + k + '"]';
    const formulas = b.querySelectorAll(".mathline");
    let f = 16;
    const widest = () => Math.max(...Array.from(formulas, (t) => t.getBoundingClientRect().width));
    while (widest() > 301 && f > 10) {
      f -= 0.25;
      b.querySelector(".math").style.fontSize = f + "px";
    }
    let cnt = 0;
    let size = 14.5,
      gap = 8;
    b.style.fontSize = size + "px";
    const bottom = () =>
      b.getBoundingClientRect().bottom - b.querySelector(".cross").getBoundingClientRect().bottom;
    while (bottom() < 18 && cnt++ < 18) {
      if (gap > 5) {
        gap -= 0.75;
        b.style.setProperty("--gap", gap + "px");
      } else {
        size -= 0.25;
        b.style.fontSize = size + "px";
      }
    }
    css +=
      top + "{font-size:" + size + "px;--gap:" + gap + "px}" + top + " .math{font-size:" + f + "px}";
    results.push({ k, size, gap, f, blank: Math.round(bottom()), max: Math.round(widest()) });
  }
  return [css, results];
}
