document.documentElement.classList.add("js");

const header = document.getElementById("siteHeader");
const menuToggle = document.querySelector(".menu-toggle");
const navPanel = document.getElementById("siteNav");
const timeValue = document.getElementById("timeValue");

const onScroll = () => {
  if (!header) return;
  header.classList.toggle("is-scrolled", window.scrollY > 12);
};

window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

if (header && menuToggle && navPanel) {
  const setMenu = (open) => {
    header.classList.toggle("menu-open", open);
    menuToggle.setAttribute("aria-expanded", String(open));
  };

  menuToggle.addEventListener("click", () => {
    setMenu(!header.classList.contains("menu-open"));
  });

  document.addEventListener("pointerdown", (event) => {
    if (!header.classList.contains("menu-open")) return;
    if (!header.contains(event.target)) setMenu(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && header.classList.contains("menu-open")) {
      setMenu(false);
      menuToggle.focus();
    }
  });

  navPanel.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setMenu(false));
  });
}

const alphabetButtons = Array.from(document.querySelectorAll("[data-alphabet]"));
const originalText = new WeakMap();
let currentAlphabet = "latin";

const alphabetSkipSelector = [
  "[lang='ar']",
  "[dir='rtl']",
  ".arabic",
  ".arabic-mini",
  ".alphabet-switch",
  ".brand",
  ".user-chip",
  "script",
  "style",
  "noscript",
  "textarea",
  "input",
  "select",
  "option",
  "code",
  "pre",
].join(",");

const normalizeApostrophes = (text) =>
  text.replace(/[\u2019\u2018\u02bb\u02bc`]/g, "'");

const toNewLatin = (text) => {
  let value = normalizeApostrophes(text);
  value = value.replace(/o'/g, "\u00f6").replace(/O'/g, "\u00d6");
  value = value.replace(/g'/g, "\u011f").replace(/G'/g, "\u011e");
  value = value.replace(/sh/g, "\u015f").replace(/Sh/g, "\u015e").replace(/SH/g, "\u015e");
  value = value.replace(/ch/g, "\u00e7").replace(/Ch/g, "\u00c7").replace(/CH/g, "\u00c7");
  return value;
};

const toCyrillic = (text) => {
  let value = normalizeApostrophes(text);
  value = value.replace(/(^|[\s\-.,;:!?()\u00ab\u00bb\u2014])'/g, "$1");
  value = value.replace(/'(?=$|[\s\-.,;:!?()\u00ab\u00bb\u2014])/g, "");
  const pairs = [
    [/sh/g, "\u0448"], [/Sh/g, "\u0428"], [/SH/g, "\u0428"],
    [/ch/g, "\u0447"], [/Ch/g, "\u0427"], [/CH/g, "\u0427"],
    [/o'/g, "\u045e"], [/O'/g, "\u040e"],
    [/g'/g, "\u0493"], [/G'/g, "\u0492"],
    [/\u015f/g, "\u0448"], [/\u015e/g, "\u0428"],
    [/\u00e7/g, "\u0447"], [/\u00c7/g, "\u0427"],
    [/\u00f6/g, "\u045e"], [/\u00d6/g, "\u040e"],
    [/\u011f/g, "\u0493"], [/\u011e/g, "\u0492"],
    [/yo/g, "\u0451"], [/Yo/g, "\u0401"], [/YO/g, "\u0401"],
    [/yu/g, "\u044e"], [/Yu/g, "\u042e"], [/YU/g, "\u042e"],
    [/ya/g, "\u044f"], [/Ya/g, "\u042f"], [/YA/g, "\u042f"],
    [/ye/g, "\u0435"], [/Ye/g, "\u0415"], [/YE/g, "\u0415"],
    [/ts/g, "\u0446"], [/Ts/g, "\u0426"], [/TS/g, "\u0426"],
    [/a/g, "\u0430"], [/A/g, "\u0410"],
    [/b/g, "\u0431"], [/B/g, "\u0411"],
    [/d/g, "\u0434"], [/D/g, "\u0414"],
    [/e/g, "\u0435"], [/E/g, "\u0415"],
    [/f/g, "\u0444"], [/F/g, "\u0424"],
    [/g/g, "\u0433"], [/G/g, "\u0413"],
    [/h/g, "\u04b3"], [/H/g, "\u04b2"],
    [/i/g, "\u0438"], [/I/g, "\u0418"],
    [/j/g, "\u0436"], [/J/g, "\u0416"],
    [/k/g, "\u043a"], [/K/g, "\u041a"],
    [/l/g, "\u043b"], [/L/g, "\u041b"],
    [/m/g, "\u043c"], [/M/g, "\u041c"],
    [/n/g, "\u043d"], [/N/g, "\u041d"],
    [/o/g, "\u043e"], [/O/g, "\u041e"],
    [/p/g, "\u043f"], [/P/g, "\u041f"],
    [/q/g, "\u049b"], [/Q/g, "\u049a"],
    [/r/g, "\u0440"], [/R/g, "\u0420"],
    [/s/g, "\u0441"], [/S/g, "\u0421"],
    [/t/g, "\u0442"], [/T/g, "\u0422"],
    [/u/g, "\u0443"], [/U/g, "\u0423"],
    [/v/g, "\u0432"], [/V/g, "\u0412"],
    [/w/g, "\u0432"], [/W/g, "\u0412"],
    [/x/g, "\u0445"], [/X/g, "\u0425"],
    [/y/g, "\u0439"], [/Y/g, "\u0419"],
    [/z/g, "\u0437"], [/Z/g, "\u0417"],
    [/c/g, "\u043a"], [/C/g, "\u041a"],
  ];
  pairs.forEach(([pattern, replacement]) => {
    value = value.replace(pattern, replacement);
  });
  value = value.replace(/'/g, "\u044a");
  return value;
};

const skipAlphabet = (node) => {
  const parent = node.parentElement;
  return !parent || Boolean(parent.closest(alphabetSkipSelector));
};

const applyAlphabet = (mode, persist = true) => {
  currentAlphabet = mode === "cyrillic" ? "cyrillic" : "latin";
  document.documentElement.dataset.alphabet = currentAlphabet;
  document.documentElement.lang = currentAlphabet === "cyrillic" ? "uz-Cyrl" : "uz";
  alphabetButtons.forEach((button) => {
    const active = button.dataset.alphabet === currentAlphabet;
    button.classList.toggle("is-active", active);
    button.setAttribute("aria-pressed", String(active));
  });
  if (persist) {
    try {
      localStorage.setItem("nur-alphabet", currentAlphabet);
    } catch (error) {}
  }
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      if (skipAlphabet(node)) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach((node) => {
    let original = originalText.get(node);
    if (original === undefined) {
      original = node.nodeValue;
      originalText.set(node, original);
    }
    node.nodeValue = currentAlphabet === "cyrillic" ? toCyrillic(original) : toNewLatin(original);
  });
};

alphabetButtons.forEach((button) => {
  button.addEventListener("click", () => applyAlphabet(button.dataset.alphabet));
});

let savedAlphabet = "latin";
try {
  savedAlphabet = localStorage.getItem("nur-alphabet") || "latin";
} catch (error) {
  savedAlphabet = "latin";
}
applyAlphabet(savedAlphabet, false);

if (timeValue) {
  const months = [
    "yanvar", "fevral", "mart", "aprel", "may", "iyun",
    "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr",
  ];

  const updateClock = () => {
    const now = new Date();
    const timeParts = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Asia/Tashkent",
      hour: "2-digit",
      minute: "2-digit",
      hour12: false,
    }).formatToParts(now);
    const dateParts = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Asia/Tashkent",
      day: "2-digit",
      month: "numeric",
      year: "numeric",
    }).formatToParts(now);
    const pick = (parts, type) => (parts.find((part) => part.type === type) || {}).value || "";
    const hour = pick(timeParts, "hour");
    const minute = pick(timeParts, "minute");
    const day = pick(dateParts, "day");
    const month = Number(pick(dateParts, "month"));
    const year = pick(dateParts, "year");
    timeValue.textContent = `${hour}:${minute} \u2022 ${day} ${months[month - 1] || ""} ${year}`;
    applyAlphabet(currentAlphabet, false);
  };

  updateClock();
  window.setInterval(updateClock, 30000);
}

const revealItems = document.querySelectorAll(".reveal");

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
  );

  revealItems.forEach((item, index) => {
    item.style.transitionDelay = `${Math.min(index % 6, 5) * 70}ms`;
    observer.observe(item);
  });
} else {
  revealItems.forEach((item) => item.classList.add("is-visible"));
}

const progress = document.getElementById("scrollProgress");

if (progress) {
  const updateProgress = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    progress.style.width = `${max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0}%`;
  };
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);
  updateProgress();
}

document.querySelectorAll(".card").forEach((card) => {
  card.addEventListener("pointermove", (event) => {
    const rect = card.getBoundingClientRect();
    card.style.setProperty("--mx", `${event.clientX - rect.left}px`);
    card.style.setProperty("--my", `${event.clientY - rect.top}px`);
  });
  card.addEventListener("pointerleave", () => {
    card.style.removeProperty("--mx");
    card.style.removeProperty("--my");
  });
});