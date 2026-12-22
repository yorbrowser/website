"use strict";
const root = document.documentElement, $ = (s, on = document) => on.querySelector(s), $$ = (s, on = document) => [...on.querySelectorAll(s)];

/* Spaces: the colour of the whole site, kept in this browser only. */
let mine = root.dataset.space;
const wear = (space) => { if (root.dataset.space !== space) root.dataset.space = space; $$(".dock button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.to === space)); };
wear(mine);
$$(".dock button").forEach((b) => b.addEventListener("click", () => { mine = b.dataset.to; held = null; try { localStorage.setItem("space", mine); } catch {} wear(mine); }));

/* The download that suits this computer. */
const ua = navigator.userAgent, os = /Windows/.test(ua) ? "windows" : /Android|iPhone|iPad|Macintosh|CrOS/.test(ua) ? "" : /Linux|X11/.test(ua) ? "linux" : "";
if (os) { $$("[data-get]").forEach((a) => { a.href = a.dataset[os]; $("span", a).textContent = a.dataset[`${os}Text`]; }); $$(`[data-os="${os}"]`).forEach((e) => e.classList.add("mine")); }

/* On a small screen, the links are in a panel that slides out. */
const menu = $("#menu"), side = $(".side");
const slide = (open) => { root.classList.toggle("open", open); menu.setAttribute("aria-expanded", open); if (open) $("a", side).focus(); else menu.focus(); };
menu.addEventListener("click", () => slide(!root.classList.contains("open")));
$(".veil").addEventListener("click", () => slide(false));

/* The top bar: a light patch glides under the link pointed at, and only one menu is open at a time. */
const nav = $(".top nav"), glide = $(".glide", nav), menus = $$("details", nav);
const under = (e) => { if (!e) return glide.style.setProperty("--o", 0); const r = e.getBoundingClientRect(); glide.style.cssText = `--w:${r.width}px;--x:${r.left - nav.getBoundingClientRect().left}px;--o:1`; };
const rest = () => under(menus.find((m) => m.open)?.firstElementChild ?? $(":scope > [aria-current]", nav) ?? menus.find((m) => $("[aria-current]", m))?.firstElementChild);
$$(":scope > a, summary", nav).forEach((e) => e.addEventListener("pointerenter", () => under(e)));
nav.addEventListener("pointerleave", rest); document.fonts.ready.then(rest);
let bye;
menus.forEach((m) => {
  m.addEventListener("toggle", () => { if (m.open) menus.forEach((o) => { if (o !== m) o.open = false; }); rest(); });
  m.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") { clearTimeout(bye); m.open = true; } });
  m.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") bye = setTimeout(() => { m.open = false; }, 220); });
  // The mouse has already opened it: a click must not close it.
  $("summary", m).addEventListener("click", (e) => { if (e.detail && matchMedia("(hover: hover)").matches) e.preventDefault(); });
  m.addEventListener("keydown", (e) => { if (e.key === "Escape") { m.open = false; $("summary", m).focus(); } });
});
addEventListener("click", (e) => menus.forEach((m) => { if (m.open && !m.contains(e.target)) m.open = false; }));

/* The command bar: Ctrl K, or a click on what offers it. */
const bar = $("dialog.k"), field = $("input", bar), rows = $$(".res", bar);
let at = 0;
const pick = (n) => { const seen = rows.filter((r) => !r.parentNode.hidden); at = Math.max(0, Math.min(n, seen.length - 1)); rows.forEach((r) => r.classList.toggle("sel", r === seen[at])); seen[at]?.scrollIntoView({ block: "nearest" }); return seen[at]; };
const plain = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const sift = () => { const q = plain(field.value.trim()); rows.forEach((r) => { r.parentNode.hidden = !q.split(/\s+/).every((w) => plain(r.dataset.find).includes(w)); }); pick(0); };
const ask = () => { if (bar.open) return; root.classList.remove("open"); field.value = ""; sift(); bar.showModal(); };
$$("[data-ask]").forEach((b) => b.addEventListener("click", ask));
field.addEventListener("input", sift);
bar.addEventListener("click", (e) => { if (e.target === bar) bar.close(); });
bar.addEventListener("keydown", (e) => { if (e.key === "ArrowDown") { pick(at + 1); e.preventDefault(); } else if (e.key === "ArrowUp") { pick(at - 1); e.preventDefault(); } else if (e.key === "Enter") { pick(at)?.click(); e.preventDefault(); } });
addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); ask(); } else if (e.key === "Escape" && root.classList.contains("open")) slide(false); });

/* What moves with the scroll. Without it, or with less motion asked for, the page is simply still and whole. */
let held = null;
if (root.classList.contains("anim")) {
  const clamp = (x) => Math.max(0, Math.min(1, x)), ease = (x) => 1 - (1 - x) ** 3;
  const set = (e, name, v) => { v = v.toFixed(4); if (e[name] !== v) { e[name] = v; e.style.setProperty(name, v); } };
  const TOP = $(".top").offsetHeight;
  /** How far a tall scene has gone by while its inside is pinned: 0 to 1. */
  const through = (e) => { const r = e.getBoundingClientRect(); return clamp((TOP - r.top) / (r.height - innerHeight + TOP + 8)); };
  const live = [];
  const each = (s, fn) => $$(s).forEach((e) => live.push([e, fn]));
  each(".hero", (e) => { const y = TOP - e.getBoundingClientRect().top; set(e, "--p", clamp(y / (innerHeight * .9))); set(e, "--up", ease(clamp(y / (innerHeight * .55)))); });
  each(".end", (e) => { const r = e.getBoundingClientRect(); set($(".bigy", e), "--p", 1 - ease(clamp((innerHeight - r.top) / Math.min(r.height, innerHeight)))); });
  each(".spaces", (e) => {
    const p = through(e), r = e.getBoundingClientRect(), shots = $$(".shot", e), items = $$("li", e), n = shots.length, now = Math.min(n - 1, Math.floor(p * n * .999 + .12));
    shots.forEach((s, i) => set(s, "--in", i ? ease(clamp((p * n - i + .32) / .44)) : 1));
    items.forEach((li, i) => li.classList.toggle("on", i === now));
    const inside = r.top < innerHeight * .25 && r.bottom > innerHeight * .75, wanted = inside ? shots[now].dataset.space : null;
    if (wanted !== held) { held = wanted; wear(held ?? mine); }
  });
  each(".cmd", (e) => {
    const p = clamp(through(e) * 1.25), text = e.dataset.type, n = Math.round(clamp(p / .7) * text.length), q = $(".typed", e), said = text.slice(0, n);
    if (q.textContent !== said) { q.textContent = said; const rows = $$(".res", e); let first = true; rows.forEach((r) => { const hit = plain(r.dataset.find).includes(plain(said)); r.hidden = !hit; r.classList.toggle("sel", hit && first); if (hit) first = false; }); }
  });
  each(".split", (e) => { const p = ease(clamp(through(e) * 1.5)); set(e, "--p", p); set(e, "--late", clamp(p * 3)); });
  each(".tidy", (e) => { const p = through(e), gone = $$(".row[data-go]", e); let n = 0; gone.forEach((r, i) => { const g = ease(clamp((p * (gone.length + 1.5) - i) / 1)); set(r, "--g", g); if (g > .5) n++; }); const c = $(".count", e); if (c.textContent !== `${n}`) c.textContent = n; });
  let due = false;
  const near = new Set(), eye = new IntersectionObserver((all) => { all.forEach((x) => (x.isIntersecting ? near.add(x.target) : near.delete(x.target))); draw(); }, { rootMargin: "50% 0px" });
  const read = $(".read");
  const run = () => { due = false; read.style.setProperty("--read", clamp(scrollY / (root.scrollHeight - innerHeight || 1)).toFixed(4)); for (const [e, fn] of live) if (near.has(e)) fn(e); if (held && ![...near].some((e) => e.matches(".spaces"))) { held = null; wear(mine); } };
  const draw = () => { if (!due) { due = true; requestAnimationFrame(run); } };
  live.forEach(([e]) => eye.observe(e));
  addEventListener("scroll", draw, { passive: true }); addEventListener("resize", draw);
}

/* What is downloaded and where people go next, for our own count of visits (Umami, no cookies). */
addEventListener("click", (e) => {
  const a = e.target.closest?.("a[href^='http']"); if (!a || !window.umami) return;
  const file = a.href.match(/releases\/download\/.*\/([^/]+)$/)?.[1], kinds = { exe: "Windows", deb: "deb", rpm: "rpm", AppImage: "AppImage" };
  if (file) umami.track("download", { file: kinds[file.split(".").pop()] ?? (file.includes(".pkg.") ? "Arch" : file.includes("SHA256") ? "checksums" : "folder") });
  else if (a.hostname !== location.hostname) umami.track("leave", { to: a.hostname });
});
