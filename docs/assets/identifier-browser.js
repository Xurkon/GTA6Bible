(() => {
  const root = document.getElementById("identifier-browser");
  if (!root) return;
  const get = id => document.getElementById("ib-" + id);
  const base = "https://raw.githubusercontent.com/Xurkon/JaviMap/research/progress-identifier-reference/docs-reference/";
  const index = "progress-identifier-reference.md";
  const plain = value => {
    const parsed = new DOMParser().parseFromString(value.replace(/<br\s*\/?>/gi, "\n"), "text/html");
    return parsed.body.textContent || "";
  };
  let categories = [], records = [], request = 0;
  const fetchText = async path => {
    const response = await fetch(base + path);
    if (!response.ok) throw new Error("HTTP " + response.status);
    return response.text();
  };
  const option = (select, label, value) => {
    const el = document.createElement("option");
    el.textContent = label;
    el.value = value;
    select.append(el);
  };
  const copyKey = async (button, key) => {
    try {
      if (!navigator.clipboard) throw new Error("Clipboard unavailable");
      await navigator.clipboard.writeText(key);
      button.textContent = "Copied";
    } catch {
      const input = document.createElement("textarea");
      input.value = key;
      input.style.position = "fixed";
      input.style.opacity = "0";
      document.body.append(input);
      input.select();
      const copied = document.execCommand("copy");
      input.remove();
      button.textContent = copied ? "Copied" : "Copy failed";
      button.focus();
    }
    setTimeout(() => { button.textContent = key; }, 1500);
  };
  const renderMetadata = (cell, value) => {
    const pattern = /\b0x[0-9a-f]{1,16}\b/gi;
    let last = 0;
    for (const match of value.matchAll(pattern)) {
      cell.append(document.createTextNode(value.slice(last, match.index)));
      const button = document.createElement("button");
      button.type = "button";
      button.className = "ib-copy";
      button.textContent = match[0];
      button.title = "Copy " + match[0];
      button.setAttribute("aria-label", "Copy " + match[0]);
      button.addEventListener("click", () => copyKey(button, match[0]));
      cell.append(button);
      last = match.index + match[0].length;
    }
    cell.append(document.createTextNode(value.slice(last)));
  };
  const render = () => {
    const term = get("filter").value.trim().toLocaleLowerCase();
    const filtered = records.filter(row => row.some(cell => cell.toLocaleLowerCase().includes(term)));
    const fragment = document.createDocumentFragment();
    for (const row of filtered) {
      const tr = document.createElement("tr");
      for (const [index, cell] of row.entries()) {
        const td = document.createElement("td");
        if (index === 3) renderMetadata(td, cell);
        else td.textContent = cell;
        tr.append(td);
      }
      fragment.append(tr);
    }
    get("rows").replaceChildren(fragment);
    get("status").textContent = filtered.length + " of " + records.length + " records on this page";
  };
  const loadPage = async () => {
    const id = ++request;
    const category = categories[Number(get("category").value)];
    const path = category.pages[Number(get("page").value)];
    get("status").textContent = "Loading page…";
    get("rows").replaceChildren();
    get("frame").scrollTop = 0;
    try {
      const text = await fetchText(path);
      if (id !== request) return;
      records = text.split(/\r?\n/).filter(line => line.startsWith("| ") && !line.startsWith("| Item / region") && !line.startsWith("| ---"))
        .map(line => line.slice(2, -2).split(" | ").map(plain)).filter(row => row.length === 5);
      get("frame").hidden = false;
      render();
    } catch (error) {
      if (id === request) get("status").textContent = "Could not load page. Select the page again to retry.";
    }
  };
  const chooseCategory = () => {
    const category = categories[Number(get("category").value)];
    get("page").replaceChildren();
    category.pages.forEach((_, i) => option(get("page"), String(i + 1), String(i)));
    get("filter").value = "";
    loadPage();
  };
  get("load").addEventListener("click", async () => {
    get("load").disabled = true;
    get("status").textContent = "Loading category index…";
    try {
      const text = await fetchText(index);
      const section = text.split("## Category index")[1].split("## Sources and licensing")[0];
      categories = section.split(/\r?\n/).filter(line => /^\| /.test(line) && !/^\| (Category|---)/.test(line))
        .map(line => {
          const cells = line.slice(2, -2).split(" | ");
          const pages = [...cells[2].matchAll(/\]\((progress-identifier-reference\/[a-z0-9-]+\.md)\)/g)].map(match => match[1]);
          return {name: plain(cells[0]), pages};
        }).filter(category => category.pages.length);
      if (!categories.length) throw new Error("Empty index");
      get("category").replaceChildren();
      categories.forEach((category, i) => option(get("category"), category.name, String(i)));
      get("controls").hidden = false;
      get("load").hidden = true;
      chooseCategory();
    } catch (error) {
      get("status").textContent = "Could not load the catalog. Try again or open the GitHub reference.";
      get("load").disabled = false;
    }
  });
  get("category").addEventListener("change", chooseCategory);
  get("page").addEventListener("change", loadPage);
  get("filter").addEventListener("input", render);
})();
