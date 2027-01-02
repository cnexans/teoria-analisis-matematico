function ajustarGuia() {
  for (const enlace of document.querySelectorAll("a.ref")) {
    if (!enlace.hash.startsWith("#T")) enlace.href = "#g3";
  }
  for (const formula of document.querySelectorAll("p [role=math]")) {
    if (formula.offsetWidth < (formula.closest(".claim") ? 610 : 495)) {
      formula.style.whiteSpace = "nowrap";
    }
  }
  const errores = [];
  for (const pagina of document.querySelectorAll(".page")) {
    let tamano = 17.5;
    const margen = () =>
      pagina.getBoundingClientRect().bottom -
      pagina.querySelector(".foot").getBoundingClientRect().bottom;
    if (margen() < 38 && pagina.classList.contains("proof")) {
      pagina.classList.add("lean");
    }
    while (margen() < 38 && tamano > 13) {
      tamano -= 0.25;
      pagina.style.fontSize = tamano + "px";
    }
    if (margen() < 37 || pagina.scrollWidth > 795) errores.push(pagina.id);
  }
  return errores;
}
