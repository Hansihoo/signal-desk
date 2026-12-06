document.querySelectorAll("[data-catalog-search]").forEach(input => {
  const panel = input.closest(".catalog-panel");
  const groups = [...panel.querySelectorAll("[data-catalog-group]")].map(group => ({
    group,
    items: [...group.querySelectorAll("[data-catalog-item]")].map(item => ({
      item,
      text: item.textContent.normalize("NFKC").toLowerCase(),
    })),
  }));
  const empty = panel.querySelector("[data-catalog-empty]");
  input.addEventListener("input", () => {
    const terms = input.value.normalize("NFKC").toLowerCase().trim().split(/\s+/);
    for (const {group, items} of groups) {
      for (const {item, text} of items) item.hidden = !terms.every(term => text.includes(term));
      group.hidden = items.every(({item}) => item.hidden);
    }
    empty.hidden = groups.some(({group}) => !group.hidden);
  });
});
