const $ = (id) => document.getElementById(id),
  keys = Object.keys(deck),
  clean = (s) =>
    s
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
let cur = "T7",
  mode = "work",
  rev = false,
  board = [],
  flips = new Set(),
  filtered = keys;
function list() {
  const q = clean($("filter").value.trim()),
    g = $("group").value;
  filtered = keys.filter(
    (k) =>
      (!g || (g == "T" ? k[0] == "T" : deck[k].group === g)) &&
      (!q || (/^[tldph]\d+$/.test(q) ? clean(k) === q : clean(deck[k].find).includes(q))),
  );
  let last = "",
    s = "";
  for (const k of filtered) {
    const c = deck[k];
    if (c.group != last) {
      s += "<h4>" + c.group + "</h4>";
      last = c.group;
    }
    s +=
      '<button style="' +
      c.style +
      '" class="' +
      (cur == k ? "on" : "") +
      '" data-open="' +
      k +
      '"><code>' +
      k +
      "</code>" +
      c.title +
      "</button>";
  }
  $("list").innerHTML = s || '<p class="empty">Sin resultados. Prueba otro nombre o tema.</p>';
  const active = filtered.includes(cur) ? filtered : keys;
  $("position").textContent = "Carta " + (active.indexOf(cur) + 1) + " de " + active.length;
  $("prev").disabled = $("next").disabled = active.length < 2;
}
function related(k) {
  return (
    '<button class="related" data-open="' +
    k +
    '" style="' +
    deck[k].style +
    '"><span class="sidecode">' +
    k +
    "</span>" +
    deck[k].title +
    "</button>"
  );
}
function panel() {
  let c = deck[cur],
    detail = $("detail");
  detail.style.cssText = c.style;
  if (c.steps) {
    detail.innerHTML =
      '<div class="tiny">' +
      cur +
      " · " +
      c.group +
      "</div><h2>Reconstruir la prueba</h2><details><summary>Enunciado</summary><p>" +
      c.statement +
      "</p></details><details><summary>Idea central</summary><p>" +
      c.idea +
      "</p></details>" +
      c.steps
        .map(
          ([a, k, b], i) =>
            '<details class="point"><summary><a class="sidecode ref" href="#' +
            k +
            '" title="' +
            deck[k].title +
            '">' +
            k +
            "</a>" +
            (i + 1) +
            ". " +
            a +
            "</summary><p>" +
            b +
            "</p></details>",
        )
        .join("") +
      "<details><summary>Pregunta de control</summary><p><b>" +
      c.question +
      "</b></p><details><summary>Ver respuesta</summary><p>" +
      c.answer +
      '</p></details></details><div class="lineup"><button class="slim" id="gather">Reunir cartas</button><button id="showall" class="textbtn">Abrir pasos</button></div><p class="hint">Pulsa un código para consultar la carta vinculada.</p><a class="source" href="' +
      c.source +
      '" rel="noopener" target="_blank">Ver demostración en GitHub ↗</a>';
    $("gather").onclick = () => {
      board = [...new Set([...board, ...c.mesa, cur])];
      flips.clear();
      change("table");
    };
    // Los eventos toggle pendientes pertenecen al panel que los originó.
    const showAll = $("showall");
    const sections = [...detail.querySelectorAll(":scope > details")];
    const updateLabel = () => {
      showAll.textContent = sections.every((section) => section.open) ? "Cerrar pasos" : "Abrir pasos";
    };
    showAll.onclick = () => {
      const open = sections.some((section) => !section.open);
      for (const section of sections) section.open = open;
      updateLabel();
    };
    for (const section of sections) section.ontoggle = updateLabel;
  } else {
    const uses = keys.filter((k) => deck[k].mesa?.includes(cur));
    detail.innerHTML =
      '<div class="tiny">' +
      cur +
      " · " +
      c.group +
      "</div><h2>Cartas conectadas</h2>" +
      c.links.map(related).join("") +
      (uses.length
        ? '<p class="hint">Pruebas donde puedes usar esta carta</p>' +
          uses
            .filter((k) => !c.links.includes(k))
            .map(related)
            .join("")
        : "");
    if (uses.every((k) => c.links.includes(k))) detail.querySelector(".hint")?.remove();
  }
}
function draw() {
  $("stage").innerHTML = rev ? deck[cur].back : deck[cur].front;
  $("flip").textContent = rev ? "Ver anverso" : "Ver reverso";
  $("pin").textContent = board.includes(cur) ? "Quitar de la mesa" : "+ Añadir a la mesa";
  $("num").textContent = board.length;
}
function change(v) {
  mode = v;
  for (let id of ["table", "work", "help"]) $(id).hidden = id != mode;
  document
    .querySelectorAll(".tabs button")
    .forEach((b) => b.classList.toggle("on", b.dataset.mode === v));
  $("side").classList.remove("open");
  $("num").textContent = board.length;
  if (v === "table") spread();
  else if (v === "work") draw();
  window.scrollTo(0, 0);
}
function choose(k, save = true) {
  if (!keys.includes(k)) return;
  cur = k;
  rev = false;
  if (save && location.hash !== "#" + k) {
    try {
      history.pushState({ id: k }, "", "#" + k);
    } catch {}
  }
  change("work");
  list();
  panel();
  let e = $("list").querySelector(".on");
  if (e && e.offsetHeight) {
    let l = $("list");
    if (e.offsetTop < l.scrollTop || e.offsetTop > l.scrollTop + l.clientHeight - 40)
      l.scrollTop = e.offsetTop - l.clientHeight / 2;
  }
}
function moveCard(turn) {
  const a = filtered.includes(cur) ? filtered : keys;
  choose(a[(a.indexOf(cur) + turn + a.length) % a.length]);
}
function flip() {
  rev = !rev;
  draw();
}
function spread() {
  $("num").textContent = board.length;
  $("clear").disabled = !board.length;
  $("spread").innerHTML =
    board
      .map(
        (k, i) =>
          '<section data-item="' +
          k +
          '">' +
          (flips.has(k) ? deck[k].back : deck[k].front) +
          '<div class="boardnav"><button data-move="-1" aria-label="Adelantar ' +
          k +
          '" ' +
          (i ? "" : "disabled") +
          '>←</button><button data-open="' +
          k +
          '">Abrir ' +
          k +
          '</button><button data-turn="' +
          k +
          '">Girar</button><button data-remove="' +
          k +
          '">Quitar</button><button data-move="1" aria-label="Retrasar ' +
          k +
          '" ' +
          (i == board.length - 1 ? "disabled" : "") +
          ">→</button></div></section>",
      )
      .join("") ||
    '<p class="empty">Elige un teorema y pulsa «Reunir cartas» para ver sus apoyos. También puedes añadir cartas individuales.</p>';
}
function toggle(k) {
  if (flips.has(k)) flips.delete(k);
  else flips.add(k);
  spread();
}
$("pin").onclick = () => {
  if (board.includes(cur)) {
    board = board.filter((k) => k !== cur);
    flips.delete(cur);
  } else board.push(cur);
  draw();
};
$("flip").onclick = flip;
$("prev").onclick = () => moveCard(-1);
$("next").onclick = () => moveCard(1);
$("clear").onclick = () => {
  board = [];
  flips.clear();
  spread();
};
$("filter").oninput = list;
$("group").onchange = list;
$("browse").onclick = () => $("side").classList.add("open");
$("close").onclick = () => $("side").classList.remove("open");
document.addEventListener("click", (e) => {
  const a = e.target.closest("a.ref");
  if (a) {
    e.preventDefault();
    choose(a.hash.slice(1));
    return;
  }
  const b = e.target.closest("button");
  if (b) {
    const d = b.dataset;
    if (d.mode) change(d.mode);
    if (d.open) choose(d.open);
    if (d.remove) {
      board = board.filter((k) => k != d.remove);
      flips.delete(d.remove);
      spread();
    }
    if (d.turn) toggle(d.turn);
    if (d.model != null) {
      board = exams[+d.model].map((n) => "T" + n);
      flips.clear();
      change("table");
    }
    if (d.move) {
      const i = board.indexOf(b.closest("[data-item]").dataset.item),
        j = i + Number(d.move);
      if (j >= 0 && j < board.length) {
        [board[i], board[j]] = [board[j], board[i]];
        spread();
      }
    }
    return;
  }
  const f = e.target.closest(".face");
  if (f && !window.getSelection().toString()) {
    if (mode === "work") flip();
    else toggle(f.dataset.code);
  }
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") $("side").classList.remove("open");
  if (mode !== "work" || ["INPUT", "SELECT"].includes(e.target.tagName)) return;
  if (e.key == "ArrowLeft") moveCard(-1);
  if (e.key == "ArrowRight") moveCard(1);
  if (e.key == " " && e.target === document.body) {
    e.preventDefault();
    flip();
  }
});
window.onpopstate = () =>
  choose(keys.includes(location.hash.slice(1)) ? location.hash.slice(1) : "T7", false);
choose(keys.includes(location.hash.slice(1)) ? location.hash.slice(1) : "T7", false);
