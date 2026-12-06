(() => {
  const desk = document.querySelector(".research-desk");
  const menu = document.querySelector("#research-menu");
  const reader = document.querySelector("#research-reader");
  const home = document.querySelector(".community-home");
  const records = document.querySelector("#investigations");
  const back = document.querySelector(".back");
  const menuToggle = document.querySelector(".menu-toggle");
  const compact = window.matchMedia("(max-width: 640px)");
  const destinations = [...menu.querySelectorAll("[data-report]"), ...records.querySelectorAll("[data-report]")];
  const links = new Map(destinations.map(link => [link.dataset.report, link]));
  const investigations = links.get("investigations");
  const homeLink = links.get("home");
  records.hidden = true;
  let selected;

  function openMenu(open) {
    desk.classList.toggle("menu-open", open);
    menuToggle.setAttribute("aria-expanded", String(open));
    menuToggle.textContent = open ? "닫기" : "메뉴";
  }

  function showPage(reopen = false) {
    const next = links.get(location.hash.slice(1)) || homeLink;
    if (!reopen && next === selected) return;
    menu.querySelector("[aria-current]")?.removeAttribute("aria-current");
    const previous = selected;
    const returning = document.activeElement === back;
    selected = next;
    const isHome = next === homeLink;
    const isList = next === investigations;
    const isRequest = records.contains(next);
    const opensReader = !isHome && !isList;
    home.hidden = !isHome;
    records.hidden = !isList;
    reader.hidden = !opensReader;
    back.hidden = !isRequest;
    openMenu(false);
    (isRequest ? investigations : next).setAttribute("aria-current", isRequest ? "location" : "page");
    if (opensReader) {
      reader.title = next.querySelector(".topic-title").textContent;
      reader.contentWindow.location.replace(next.href);
    } else if (previous && previous !== investigations && previous !== homeLink) {
      reader.contentWindow.location.replace("about:blank");
    }
    if (compact.matches && previous) (isRequest ? back : menuToggle).focus();
    else if (isList && returning) investigations.focus();
  }

  desk.addEventListener("click", event => {
    const link = event.target.closest("[data-report]");
    if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const route = link === homeLink ? "" : link.dataset.report;
    if (location.hash.slice(1) === route) showPage(true);
    else location.hash = route;
  });
  back.addEventListener("click", () => { location.hash = "investigations"; });
  menuToggle.addEventListener("click", () => {
    openMenu(!desk.classList.contains("menu-open"));
  });
  const filters = home.querySelector(".community-filters");
  if (filters) {
    const buttons = [...filters.querySelectorAll("button")];
    const groups = [...home.querySelectorAll("[data-community-day]")];
    const empty = home.querySelector("[data-community-empty]");
    filters.hidden = false;
    for (const button of buttons) {
      button.addEventListener("click", () => {
        const source = button.dataset.communityFilter;
        for (const option of buttons) option.setAttribute("aria-pressed", String(option === button));
        home.classList.toggle("community-filtered", source !== "all");
        for (const group of groups) {
          const posts = [...group.querySelectorAll("[data-community]")];
          for (const post of posts) post.hidden = source !== "all" && post.dataset.community !== source;
          group.hidden = posts.every(post => post.hidden);
        }
        empty.hidden = groups.some(group => !group.hidden);
      });
    }
  }
  compact.addEventListener("change", () => openMenu(false));
  window.addEventListener("hashchange", () => showPage());
  desk.classList.add("interactive");
  showPage();
})();
