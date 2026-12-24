(function () {
  var reduceMotion =
    window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isMobile = window.matchMedia && matchMedia("(max-width:760px)").matches;
  var hasIO = "IntersectionObserver" in window;
  var header = document.querySelector(".hdr");
  var isUk = document.documentElement.lang === "uk";

  var HEADER_HIDE_AFTER = 140;
  var SCROLL_THRESHOLD = 6;
  var REVEAL_STAGGER = 70;

  // pause mockups off screen
  function pauseOffscreenMockups() {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          entry.target.classList.toggle("off", !entry.isIntersecting);
        });
      },
      { rootMargin: "80px 0px" },
    );

    document.querySelectorAll(".mk").forEach(function (mk) {
      observer.observe(mk);
    });
  }

  function revealOnScroll() {
    document.documentElement.classList.add("js-io");

    var observer = new IntersectionObserver(
      function (entries) {
        var n = 0;
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.style.transitionDelay = n++ * REVEAL_STAGGER + "ms";
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -6% 0px" },
    );

    document.querySelectorAll(".rv,.rv2").forEach(function (el) {
      observer.observe(el);
    });
  }

  function autoHideHeader() {
    var lastY = window.scrollY;
    var ticking = false;

    function update() {
      var y = window.scrollY;
      var goingDown = y > lastY + SCROLL_THRESHOLD;
      var goingUp = y < lastY - SCROLL_THRESHOLD;

      if (goingDown && y > HEADER_HIDE_AFTER) header.classList.add("hid");
      else if (goingUp || y < HEADER_HIDE_AFTER) header.classList.remove("hid");

      lastY = y;
      ticking = false;
    }

    window.addEventListener(
      "scroll",
      function () {
        if (ticking) return;
        ticking = true;
        requestAnimationFrame(update);
      },
      { passive: true },
    );
  }

  function setupContactMenu() {
    var menu = createContactMenu();
    var openButton = null;

    function open(btn) {
      var rect = btn.getBoundingClientRect();
      menu.style.top = rect.bottom + 8 + "px";
      menu.style.right = Math.max(12, window.innerWidth - rect.right) + "px";
      menu.classList.add("open");
      btn.setAttribute("aria-expanded", "true");
      openButton = btn;
    }

    function close() {
      menu.classList.remove("open");
      if (openButton) openButton.setAttribute("aria-expanded", "false");
      openButton = null;
    }

    function onClick(e) {
      var btn = e.target.closest && e.target.closest(".hcta");
      if (btn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        if (openButton === btn) close();
        else open(btn);
        return;
      }
      if (openButton && !menu.contains(e.target)) close();
      else if (menu.contains(e.target)) setTimeout(close, 50);
    }

    document.querySelectorAll(".hcta").forEach(function (btn) {
      btn.setAttribute("aria-haspopup", "menu");
      btn.setAttribute("aria-expanded", "false");
    });

    // capture, so it runs before the anchor handler
    document.addEventListener("click", onClick, true);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close();
    });
    window.addEventListener(
      "scroll",
      function () {
        if (openButton) close();
      },
      { passive: true },
    );
  }

  function createContactMenu() {
    var menu = document.createElement("div");
    menu.className = "hipop";
    menu.setAttribute("role", "menu");
    menu.innerHTML =
      '<a role="menuitem" href="https://t.me/kalvaaani" target="_blank" rel="noopener">Telegram<span>@kalvaaani</span></a>' +
      '<a role="menuitem" href="mailto:sophieekhasanova@gmail.com">' +
      (isUk ? "Пошта" : "Email") +
      "<span>Gmail</span></a>";
    document.body.appendChild(menu);
    return menu;
  }

  function setupAnchorLinks() {
    document.addEventListener("click", function (e) {
      var link = e.target.closest && e.target.closest('a[href^="#"]');
      if (!link) return;

      var id = link.getAttribute("href").slice(1);
      var target = document.getElementById(id);
      if (!target) return;

      e.preventDefault();
      window.scrollTo({
        top: scrollTargetY(id, target),
        behavior: reduceMotion ? "auto" : "smooth",
      });
      history.replaceState(null, "", "#" + id);
    });
  }

  function scrollTargetY(id, target) {
    if (id === "top") return 0;
    var top = target.getBoundingClientRect().top;
    var headerHeight = header ? header.getBoundingClientRect().height : 0;
    var offset = isMobile && top > 0 ? 16 : headerHeight + 24;
    return top + window.scrollY - offset;
  }

  function setupModeToggle(hero) {
    var buttons = hero.querySelectorAll(".seg");

    function setMode(mode) {
      hero.className = mode === "design" ? "is-design" : "is-build";
      buttons.forEach(function (btn) {
        btn.setAttribute("aria-pressed", btn.dataset.set === mode);
      });
    }

    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        setMode(btn.dataset.set);
      });
    });
    setMode("design");
  }

  function setupCopyButton(btn) {
    btn.addEventListener("click", function () {
      try {
        navigator.clipboard.writeText(btn.dataset.copy);
      } catch (err) {}
      btn.textContent = isUk ? "Скопійовано" : "Copied";
      setTimeout(function () {
        btn.textContent = isUk ? "Копіювати" : "Copy";
      }, 1600);
    });
  }

  function setupLanguageSwitch(link) {
    link.addEventListener("click", function (e) {
      if (reduceMotion || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      link.classList.add("go");
      document.documentElement.classList.add("leaving");
      setTimeout(function () {
        location.href = link.href + location.hash;
      }, 450);
    });

    // reset when the page comes back from the back/forward cache
    window.addEventListener("pageshow", function () {
      link.classList.remove("go");
      document.documentElement.classList.remove("leaving");
    });
  }

  function setupSheet(sheet) {
    var track = sheet.querySelector(".sheet-track");
    var slides = sheet.querySelectorAll(".sheet-slide");
    var count = sheet.querySelector(".sheet-count");

    function step() {
      return slides.length > 1
        ? slides[1].offsetLeft - slides[0].offsetLeft
        : track.clientWidth;
    }
    function current() {
      return Math.max(
        0,
        Math.min(slides.length - 1, Math.round(track.scrollLeft / step())),
      );
    }
    function goTo(i, smooth) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      track.scrollTo({
        left: i * step(),
        behavior: smooth && !reduceMotion ? "smooth" : "auto",
      });
    }
    function close() {
      sheet.classList.remove("is-open");
      document.documentElement.classList.remove("sheet-lock");
      setTimeout(
        function () {
          sheet.close();
        },
        reduceMotion ? 0 : 450,
      );
    }

    sheet.openAt = function (i) {
      document.documentElement.classList.add("sheet-lock");
      if (!sheet.open) sheet.showModal();
      goTo(i, false);
      requestAnimationFrame(function () {
        sheet.classList.add("is-open");
      });
    };

    track.addEventListener(
      "scroll",
      function () {
        count.textContent = current() + 1 + " / " + slides.length;
      },
      { passive: true },
    );
    sheet.querySelector(".sheet-prev").addEventListener("click", function () {
      goTo(current() - 1, true);
    });
    sheet.querySelector(".sheet-next").addEventListener("click", function () {
      goTo(current() + 1, true);
    });
    sheet.querySelector(".sheet-close").addEventListener("click", close);
    sheet.addEventListener("cancel", function (e) {
      e.preventDefault();
      close();
    });
    sheet.addEventListener("click", function (e) {
      if (e.target === sheet) close();
    });
    sheet.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") goTo(current() + 1, true);
      if (e.key === "ArrowLeft") goTo(current() - 1, true);
    });
  }

  function setupCreativePacks() {
    document.querySelectorAll(".sheet").forEach(function (sheet) {
      if (sheet.showModal) setupSheet(sheet);
    });
    document.querySelectorAll("[data-open]").forEach(function (btn) {
      var sheet = document.getElementById(btn.dataset.open);
      btn.addEventListener("click", function () {
        if (sheet && sheet.openAt) sheet.openAt(Number(btn.dataset.index) || 0);
        else
          window.open(
            sheet.querySelector(".pack-link").href,
            "_blank",
            "noopener",
          );
      });
    });
  }

  if (hasIO) pauseOffscreenMockups();
  if (isMobile && hasIO && !reduceMotion) revealOnScroll();
  if (isMobile && header) autoHideHeader();
  setupContactMenu();
  setupAnchorLinks();
  setupCreativePacks();

  var hero = document.querySelector("[data-mode]");
  if (hero) setupModeToggle(hero);

  var langLink = document.querySelector(".lang");
  if (langLink) setupLanguageSwitch(langLink);

  var copyButton = document.querySelector("[data-copy]");
  if (copyButton) setupCopyButton(copyButton);
})();
