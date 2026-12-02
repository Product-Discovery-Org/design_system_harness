const scene = document.getElementById("scene");
const size = document.getElementById("size");
const preview = document.getElementById("live");
scene.addEventListener("change", () => {
  const target = "index.html?scene=" + encodeURIComponent(scene.value);
  preview.src = target;
  preview.scrollIntoView({block: "nearest"});
  document.getElementById("full").href = target;
});
size.addEventListener("change", () => preview.classList.toggle("mobile", size.value === "mobile"));

function describeType() {
  for (const row of document.querySelectorAll(".type-row")) {
    const style = getComputedStyle(row.querySelector(".type-sample"));
    row.querySelector("small").textContent = style.fontSize + " · 굵기 " + style.fontWeight
      + " · 행간 " + Math.round(parseFloat(style.lineHeight) * 10) / 10 + "px";
  }
}
describeType();
window.addEventListener("resize", describeType);
