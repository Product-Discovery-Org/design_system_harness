const byId = (id) => document.getElementById(id);
const items = byId("items");
const search = byId("search");
const title = byId("title");

const editor = byId("editor");
const filters = Array.from(document.querySelectorAll(".filter"));
let activeCategory = null;

function selectFilter(button) {
  activeCategory = button.dataset.category ?? null;
  for (const filter of filters) filter.setAttribute("aria-pressed", String(button === filter));
  filterItems();
}
for (const filter of filters) filter.addEventListener("click", () => selectFilter(filter));
byId("open-form").addEventListener("click", () => {
  setInvalid(false);
  editor.showModal();
});
editor.querySelector(".close").addEventListener("click", () => editor.close());

function filterItems() {
  const query = search.value.trim().toLocaleLowerCase();
  let count = 0;
  for (const item of items.children) {
    const matchesCategory = activeCategory === null || item.querySelector(".category").textContent === activeCategory;
    item.hidden = !(matchesCategory && item.textContent.toLocaleLowerCase().includes(query));
    if (!item.hidden) count++;
  }
  byId("count").textContent = count + "건";
  byId("empty").hidden = count > 0;
}

function setInvalid(invalid) {
  byId("summary").hidden = !invalid;
  byId("error").hidden = !invalid;
  if (invalid) {
    title.setAttribute("aria-invalid", "true");
    title.setAttribute("aria-describedby", "error");
    byId("summary").focus();
  } else {
    title.removeAttribute("aria-invalid");
    title.removeAttribute("aria-describedby");
  }
}

title.addEventListener("input", () => {
  if (title.value.trim()) setInvalid(false);
});
search.addEventListener("input", filterItems);
byId("add").addEventListener("submit", (event) => {
  event.preventDefault();
  byId("status").textContent = "";
  const name = title.value.trim();
  setInvalid(!name);
  if (!name) return;
  const item = document.createElement("li");
  item.className = "item";
  const heading = document.createElement("strong");
  heading.textContent = name;
  const category = document.createElement("span");
  category.className = "category";
  category.textContent = byId("category").value;
  item.append(heading, " ", category);
  items.prepend(item);
  event.currentTarget.reset();
  search.value = "";
  selectFilter(filters[0]);
  byId("total").textContent = items.children.length;
  editor.close();
  byId("status").textContent = "‘" + name + "’ 자료를 추가했습니다.";
});
filterItems();

const scene = new URLSearchParams(location.search).get("scene");
if (scene === "empty") {
  search.value = "검색 예시";
  while (items.textContent.includes(search.value)) search.value += "·";
  filterItems();
} else if (scene === "create" || scene === "error") {
  byId("open-form").click();
  if (scene === "error") byId("add").requestSubmit();
}
