(function () {
  var reduceMotion =
    window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isMobile = window.matchMedia && matchMedia("(max-width: 760px)").matches;
  var header = document.querySelector(".hdr");
  var isUk = document.documentElement.lang === "uk";

  var HEADER_HIDE_AFTER = 140;
  var SCROLL_THRESHOLD = 6;

  // Mobile: hide the header when scrolling down, show it when scrolling up
  function autoHideHeader() {
    var lastY = window.scrollY;
    var ticking = false;

    function update() {
      var y = window.scrollY;
      if (y > lastY + SCROLL_THRESHOLD && y > HEADER_HIDE_AFTER)
        header.classList.add("hid");
      else if (y < lastY - SCROLL_THRESHOLD || y < HEADER_HIDE_AFTER)
        header.classList.remove("hid");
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

  // "Say hi" menu with Telegram and email
  function setupContactMenu() {
    var menu = document.createElement("div");
    menu.className = "hipop";
    menu.setAttribute("role", "menu");
    menu.innerHTML =
      '<a role="menuitem" href="https://t.me/kalvaaani" target="_blank" rel="noopener">Telegram<span>@kalvaaani</span></a>' +
      '<a role="menuitem" href="mailto:sophieekhasanova@gmail.com">' +
      (isUk ? "Пошта" : "Email") +
      "<span>Gmail</span></a>";
    document.body.appendChild(menu);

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

    document.querySelectorAll(".hcta").forEach(function (btn) {
      btn.setAttribute("aria-haspopup", "menu");
      btn.setAttribute("aria-expanded", "false");
    });

    // capture, so it runs before the anchor handler
    document.addEventListener(
      "click",
      function (e) {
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
      },
      true,
    );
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

  // Anchor links: smooth scroll, offset by the sticky header (scroll-padding-top in CSS)
  function setupAnchorLinks() {
    document.addEventListener("click", function (e) {
      var link = e.target.closest && e.target.closest('a[href^="#"]');
      if (!link) return;
      var id = link.getAttribute("href").slice(1);
      var target = document.getElementById(id);
      if (!target) return;
      e.preventDefault();
      if (id === "top")
        window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
      else
        target.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
      history.replaceState(null, "", "#" + id);
    });
  }

  // Language switch: animate the pill, then open the same page in the other language
  function setupLanguageSwitch(link) {
    link.addEventListener("click", function (e) {
      if (reduceMotion || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      link.classList.add("go");
      document.documentElement.classList.add("leaving");
      setTimeout(function () {
        location.href = link.href + location.hash;
      }, 400);
    });

    // reset when the page comes back from the back/forward cache
    window.addEventListener("pageshow", function () {
      link.classList.remove("go");
      document.documentElement.classList.remove("leaving");
    });
  }

  // Creative packs: a bottom sheet with every ad of the pack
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
          if (!sheet.classList.contains("is-open")) sheet.close();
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

  // Hero: cards can be dragged around inside the first screen;
  // a short click still opens them
  function setupDesk(desk) {
    var cards = Array.prototype.slice.call(desk.querySelectorAll(".card"));
    var text = desk.parentElement.querySelector(".hero-text");
    var EDGE = 16; // room for the tilt and shadow
    var GAP = 20; // space kept around the headline

    function stack(card) {
      cards.splice(cards.indexOf(card), 1);
      cards.push(card);
      cards.forEach(function (c, i) {
        c.style.zIndex = 10 + i;
      });
    }

    function bounds(card) {
      return {
        maxX: desk.clientWidth - card.offsetWidth - EDGE,
        maxY: desk.clientHeight - card.offsetHeight - EDGE,
      };
    }

    function place(card, x, y) {
      card.style.left = (x / desk.clientWidth) * 100 + "%";
      card.style.top = (y / desk.clientHeight) * 100 + "%";
    }

    // if a card was dropped on the headline, slide it to the nearest free side
    function moveOffText(card) {
      var d = desk.getBoundingClientRect();
      var t = text.getBoundingClientRect();
      var box = {
        left: t.left - d.left - GAP,
        right: t.right - d.left + GAP,
        top: t.top - d.top - GAP,
        bottom: t.bottom - d.top + GAP,
      };
      var x = card.offsetLeft;
      var y = card.offsetTop;
      var w = card.offsetWidth;
      var h = card.offsetHeight;
      var hit = x < box.right && x + w > box.left && y < box.bottom && y + h > box.top;
      if (!hit) return;

      var b = bounds(card);
      var options = [
        { x: box.left - w, y: y },
        { x: box.right, y: y },
        { x: x, y: box.top - h },
        { x: x, y: box.bottom },
      ].filter(function (o) {
        return o.x >= EDGE && o.x <= b.maxX && o.y >= EDGE && o.y <= b.maxY;
      });
      if (!options.length) return;

      options.sort(function (p, q) {
        return Math.hypot(p.x - x, p.y - y) - Math.hypot(q.x - x, q.y - y);
      });
      card.classList.add("is-settling");
      place(card, options[0].x, options[0].y);
      setTimeout(function () {
        card.classList.remove("is-settling");
      }, 400);
    }

    cards.forEach(function (card) {
      card.addEventListener("pointerdown", function (e) {
        if (e.button !== 0) return;
        delete card.dataset.dragged;
        var startX = e.clientX;
        var startY = e.clientY;
        var left = card.offsetLeft;
        var top = card.offsetTop;
        var moved = false;

        function move(ev) {
          var dx = ev.clientX - startX;
          var dy = ev.clientY - startY;
          if (!moved && Math.hypot(dx, dy) < 6) return;
          if (!moved) {
            moved = true;
            card.classList.add("is-dragging");
            stack(card);
          }
          var b = bounds(card);
          place(card, clamp(left + dx, EDGE, b.maxX), clamp(top + dy, EDGE, b.maxY));
        }

        function end() {
          card.removeEventListener("pointermove", move);
          card.removeEventListener("pointerup", end);
          card.removeEventListener("pointercancel", end);
          card.classList.remove("is-dragging");
          if (!moved) return;
          card.dataset.dragged = "1";
          moveOffText(card);
        }

        card.setPointerCapture(e.pointerId);
        card.addEventListener("pointermove", move);
        card.addEventListener("pointerup", end);
        card.addEventListener("pointercancel", end);
      });

      card.addEventListener("dragstart", function (e) {
        e.preventDefault();
      });

      // after a drag, swallow the click so the card doesn't open
      card.addEventListener(
        "click",
        function (e) {
          if (!card.dataset.dragged) return;
          delete card.dataset.dragged;
          e.preventDefault();
          e.stopImmediatePropagation();
        },
        true,
      );
    });

    // layouts differ per screen size, so put cards back when it changes
    ["(max-width: 1100px)", "(max-width: 760px)"].forEach(function (query) {
      window.matchMedia(query).addEventListener("change", function () {
        cards.forEach(function (card) {
          card.style.left = "";
          card.style.top = "";
          card.style.zIndex = "";
        });
      });
    });
  }

  function clamp(value, min, max) {
    return Math.min(Math.max(value, min), max);
  }

  function setupCreativePacks() {
    document.querySelectorAll(".sheet").forEach(function (sheet) {
      if (sheet.showModal) setupSheet(sheet);
    });
    document.querySelectorAll("[data-open]").forEach(function (btn) {
      var sheet = document.getElementById(btn.dataset.open);
      btn.addEventListener("click", function () {
        if (sheet && sheet.openAt) sheet.openAt(Number(btn.dataset.index) || 0);
        else if (sheet)
          window.open(
            sheet.querySelector(".sheet-link").href,
            "_blank",
            "noopener",
          );
      });
    });
  }

  // Contact: copy email button
  function setupCopyButton(btn) {
    var label = btn.textContent;
    btn.addEventListener("click", function () {
      try {
        navigator.clipboard.writeText(btn.dataset.copy);
      } catch (err) {}
      btn.textContent = btn.dataset.copied;
      setTimeout(function () {
        btn.textContent = label;
      }, 1600);
    });
  }

  function trackClicks() {
    document.addEventListener("click", function (e) {
      var el = e.target.closest('a[href^="http"], a[href^="mailto:"], [data-open], [data-copy]');
      if (!el || !window.goatcounter || !goatcounter.count) return;

      var name;
      if (el.dataset.open) name = el.dataset.open;
      else if (el.dataset.copy) name = "copy-email";
      else if (el.protocol === "mailto:") name = "email";
      else name = el.hostname.replace("www.", "") + el.pathname.replace(/\/$/, "");

      goatcounter.count({
        path: name,
        title: el.textContent.trim().slice(0, 60) || name,
        event: true,
      });
    });
  }

  if (isMobile && header) autoHideHeader();
  setupContactMenu();
  setupAnchorLinks();
  trackClicks();

  var desk = document.querySelector(".desk");
  if (desk) setupDesk(desk);
  setupCreativePacks();

  var langLink = document.querySelector(".lang");
  if (langLink) setupLanguageSwitch(langLink);

  var copyButton = document.querySelector("[data-copy]");
  if (copyButton) setupCopyButton(copyButton);
})();
