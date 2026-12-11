/* browse.js - index.html: category chips, search, price filter, sort */
let items = [], category = "All", shown = 24;   // show 24 cards, then 48 more on each "Load more"
const grid = document.getElementById("grid"), search = document.getElementById("search"),
      maxPrice = document.getElementById("maxPrice"), sort = document.getElementById("sort"),
      chips = document.getElementById("chips"), more = document.getElementById("more");

function render(){
  const q = search.value.toLowerCase(), max = Number(maxPrice.value);
  let list = items.filter(i =>
    (category === "All" || i.category === category) &&
    (!max || i.price <= max) &&
    (i.title.toLowerCase().includes(q) || i.desc.toLowerCase().includes(q)));
  if(sort.value === "low") list.sort((a,b) => a.price - b.price);
  if(sort.value === "high") list.sort((a,b) => b.price - a.price);
  grid.innerHTML = "";
  if(!list.length) grid.innerHTML = '<p class="empty">😕 No items found. Try another search.</p>';
  list.slice(0, shown).forEach(i => grid.appendChild(makeCard(i, reload)));
  document.getElementById("count").textContent = list.length;
  if(more) more.style.display = list.length > shown ? "inline-block" : "none";
}
async function reload(){ items = await loadItems(); render(); }   // re-read after like / delete
function buildChips(){
  chips.innerHTML = "";
  ["All", ...new Set(items.map(i => i.category))].forEach(c => {
    const b = document.createElement("button");
    b.className = "chip" + (c === category ? " on" : ""); b.textContent = c;
    b.addEventListener("click", () => { category = c; shown = 24; buildChips(); render(); });
    chips.appendChild(b);
  });
}
loadItems().then(d => { items = d; buildChips(); render(); })
  .catch(err => { console.error(err);
    grid.innerHTML = '<p class="empty">Could not load items (' + err.message + '). Open the site through GitHub Pages or a local server, and check that data/items.json exists.</p>'; });
[search, maxPrice, sort].forEach(el => el.addEventListener("input", () => { shown = 24; render(); }));
if(more) more.addEventListener("click", () => { shown += 48; render(); });
