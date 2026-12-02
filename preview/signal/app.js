const byId = (id) => document.getElementById(id);
const items = byId("items");
const search = byId("search");
const title = byId("title");

function filterItems() {
  const query = search.value.trim().toLocaleLowerCase();
  let count = 0;
  for (const item of items.children) {
    item.hidden = !item.textContent.toLocaleLowerCase().includes(query);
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
  filterItems();
  byId("status").textContent = "‘" + name + "’ 자료를 추가했습니다.";
  title.focus();
});
filterItems();
